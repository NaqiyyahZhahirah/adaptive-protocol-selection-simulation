import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from skfuzzy.control.controlsystem import _interp_universe_fast

RTT_MAX = 358.8             # P99 CAIDA
LOSS_MAX = 30.0             # batas atas Tabel 3.3
V_MAKS = 62.71291666666673  # P99 rata-rata 24 jam data uji

rtt = ctrl.Antecedent(np.linspace(0, RTT_MAX, 3589), "rtt_ms")
packet_loss = ctrl.Antecedent(np.linspace(0, LOSS_MAX, 301), "packet_loss_pct")
pm25 = ctrl.Antecedent(np.linspace(0, V_MAKS, 1001), "pm25_24h")
reliability = ctrl.Consequent(np.arange(0, 101, 1), "reliability_need")

# Tabel 3.4
rtt["low"] = fuzz.trimf(rtt.universe, [0, 0, 129.3])
rtt["medium"] = fuzz.trimf(rtt.universe, [58.4, 129.3, 218.6])
rtt["high"] = fuzz.trimf(rtt.universe, [129.3, RTT_MAX, RTT_MAX])

packet_loss["low"] = fuzz.trimf(packet_loss.universe, [0, 0, 10])
packet_loss["medium"] = fuzz.trimf(packet_loss.universe, [5, 12.5, 20])
packet_loss["high"] = fuzz.trimf(packet_loss.universe, [15, 30, 30])

pm25["normal"] = fuzz.trimf(pm25.universe, [0, 0, 30])
pm25["warning"] = fuzz.trimf(pm25.universe, [15, 32.5, 50])
pm25["critical"] = fuzz.trimf(pm25.universe, [35, V_MAKS, V_MAKS])

reliability["low"] = fuzz.trimf(reliability.universe, [0, 0, 50])
reliability["medium"] = fuzz.trimf(reliability.universe, [25, 50, 75])
reliability["high"] = fuzz.trimf(reliability.universe, [50, 100, 100])

# Tabel 3.5: baris = packet loss (low, medium, high), kolom = delay (low, medium, high)
LV = ["low", "medium", "high"]
RULE_TABLE = {
    "normal":   [["low", "low", "medium"],
                 ["low", "medium", "medium"],
                 ["medium", "medium", "high"]],
    "warning":  [["low", "medium", "medium"],
                 ["medium", "medium", "high"],
                 ["medium", "high", "high"]],
    "critical": [["medium", "high", "high"],
                 ["high", "high", "high"],
                 ["high", "high", "high"]],
}

rules = [
    ctrl.Rule(pm25[p] & packet_loss[LV[i]] & rtt[LV[j]], reliability[RULE_TABLE[p][i][j]])
    for p in RULE_TABLE for i in range(3) for j in range(3)
]
assert len(rules) == 27

decision_ctrl = ctrl.ControlSystem(rules)
_sim = ctrl.ControlSystemSimulation(decision_ctrl)

# Precomputed arrays from the exact scikit-fuzzy universes and membership functions
# so inference produces identical output without per-call ControlSystem overhead.
_RTT_U = rtt.universe
_RTT_LOW = rtt["low"].mf
_RTT_MED = rtt["medium"].mf
_RTT_HIGH = rtt["high"].mf

_LOSS_U = packet_loss.universe
_LOSS_LOW = packet_loss["low"].mf
_LOSS_MED = packet_loss["medium"].mf
_LOSS_HIGH = packet_loss["high"].mf

_PM25_U = pm25.universe
_PM25_NORM = pm25["normal"].mf
_PM25_WARN = pm25["warning"].mf
_PM25_CRIT = pm25["critical"].mf

_REL_U = reliability.universe
_REL_LOW = reliability["low"].mf
_REL_MED = reliability["medium"].mf
_REL_HIGH = reliability["high"].mf

_PM_KEYS = ["normal", "warning", "critical"]
_RULE_IDX = {out_lv: [] for out_lv in LV}
for _pi, _p_key in enumerate(_PM_KEYS):
    for _li in range(3):
        for _rj in range(3):
            _RULE_IDX[RULE_TABLE[_p_key][_li][_rj]].append((_pi, _li, _rj))
_RULE_LOW = tuple(_RULE_IDX["low"])
_RULE_MED = tuple(_RULE_IDX["medium"])
_RULE_HIGH = tuple(_RULE_IDX["high"])


def _centroid_numpy(x: np.ndarray, mfx: np.ndarray) -> float:
    """Vectorized NumPy implementation identical to skfuzzy.defuzzify.centroid."""
    x1 = x[:-1].astype(np.float64)
    dx = np.diff(x).astype(np.float64)
    y1 = mfx[:-1]
    y2 = mfx[1:]

    nonzero = ~((y1 == 0.0) & (y2 == 0.0) | (dx == 0.0))
    if not np.any(nonzero):
        return 0.0

    x1_n = x1[nonzero]
    dx_n = dx[nonzero]
    y1_n = y1[nonzero]
    y2_n = y2[nonzero]

    denom = y1_n + y2_n
    area = 0.5 * dx_n * denom
    moment = np.where(
        y1_n == y2_n,
        0.5 * (2.0 * x1_n + dx_n),
        np.where(
            y1_n == 0.0,
            (2.0 / 3.0) * dx_n + x1_n,
            np.where(
                y2_n == 0.0,
                (1.0 / 3.0) * dx_n + x1_n,
                (2.0 / 3.0) * dx_n * (y2_n + 0.5 * y1_n) / denom + x1_n,
            ),
        ),
    )
    sum_area = float(np.sum(area))
    sum_moment_area = float(np.sum(moment * area))
    return sum_moment_area / max(sum_area, float(np.finfo(float).eps))


def compute_reliability_skfuzzy(rtt_ms, packet_loss_pct, pm25_24h):
    """Reference scikit-fuzzy implementation (kept for equivalence verification)."""
    _sim.input["rtt_ms"] = float(np.clip(rtt_ms, 0, RTT_MAX))
    _sim.input["packet_loss_pct"] = float(np.clip(packet_loss_pct, 0, LOSS_MAX))
    _sim.input["pm25_24h"] = float(np.clip(pm25_24h, 0, V_MAKS))
    _sim.compute()
    return float(_sim.output["reliability_need"])


def compute_reliability(rtt_ms, packet_loss_pct, pm25_24h):
    """Fast NumPy Mamdani inference mathematically identical to scikit-fuzzy."""
    r = float(np.clip(rtt_ms, 0, RTT_MAX))
    l = float(np.clip(packet_loss_pct, 0, LOSS_MAX))
    p = float(np.clip(pm25_24h, 0, V_MAKS))

    mu_r = (
        float(np.interp(r, _RTT_U, _RTT_LOW)),
        float(np.interp(r, _RTT_U, _RTT_MED)),
        float(np.interp(r, _RTT_U, _RTT_HIGH)),
    )
    mu_l = (
        float(np.interp(l, _LOSS_U, _LOSS_LOW)),
        float(np.interp(l, _LOSS_U, _LOSS_MED)),
        float(np.interp(l, _LOSS_U, _LOSS_HIGH)),
    )
    mu_p = (
        float(np.interp(p, _PM25_U, _PM25_NORM)),
        float(np.interp(p, _PM25_U, _PM25_WARN)),
        float(np.interp(p, _PM25_U, _PM25_CRIT)),
    )

    act_low = 0.0
    for pi, li, rj in _RULE_LOW:
        v = min(mu_p[pi], mu_l[li], mu_r[rj])
        if v > act_low:
            act_low = v

    act_med = 0.0
    for pi, li, rj in _RULE_MED:
        v = min(mu_p[pi], mu_l[li], mu_r[rj])
        if v > act_med:
            act_med = v

    act_high = 0.0
    for pi, li, rj in _RULE_HIGH:
        v = min(mu_p[pi], mu_l[li], mu_r[rj])
        if v > act_high:
            act_high = v

    new_vals = []
    new_vals.extend(_interp_universe_fast(_REL_U, _REL_LOW, act_low).tolist())
    new_vals.extend(_interp_universe_fast(_REL_U, _REL_MED, act_med).tolist())
    new_vals.extend(_interp_universe_fast(_REL_U, _REL_HIGH, act_high).tolist())
    new_u = np.union1d(_REL_U, new_vals)

    agg = np.fmax(
        np.minimum(act_low, np.interp(new_u, _REL_U, _REL_LOW)),
        np.fmax(
            np.minimum(act_med, np.interp(new_u, _REL_U, _REL_MED)),
            np.minimum(act_high, np.interp(new_u, _REL_U, _REL_HIGH)),
        ),
    )
    return _centroid_numpy(new_u, agg)


def map_to_protocol(score, threshold=50.0):
    """Map reliability need: CoAP CON at/below threshold, otherwise MQTT QoS 1."""
    threshold = float(threshold)
    if not 0.0 <= threshold <= 100.0:
        raise ValueError("threshold harus berada pada rentang 0 sampai 100")
    if round(score, 1) > threshold:
        return {"protocol": "MQTT", "qos": 1}
    return {"protocol": "CoAP", "mode": "CON"}
