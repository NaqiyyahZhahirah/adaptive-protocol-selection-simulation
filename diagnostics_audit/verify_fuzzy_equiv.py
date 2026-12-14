"""Buktikan inferensi NumPy di fuzzy_engine/decision_engine.py 100% identik dengan scikit-fuzzy dan ukur kecepatannya."""

import statistics
import time

import numpy as np

from fuzzy_engine.decision_engine import (
    LOSS_MAX,
    RTT_MAX,
    V_MAKS,
    compute_reliability,
    compute_reliability_skfuzzy,
    map_to_protocol,
)


def main():
    rng = np.random.default_rng(12345)
    # 2000 titik acak + titik batas penting
    n_rand = 2000
    pts = list(zip(
        rng.uniform(-10, RTT_MAX + 20, n_rand),
        rng.uniform(-2, LOSS_MAX + 5, n_rand),
        rng.uniform(-5, V_MAKS + 10, n_rand),
    ))
    # Tambahkan titik batas & sudut
    for r in (0.0, 58.4, 129.3, 218.6, RTT_MAX):
        for l in (0.0, 5.0, 10.0, 12.5, 15.0, 20.0, LOSS_MAX):
            for p in (0.0, 15.0, 30.0, 32.5, 35.0, 37.5, 50.0, V_MAKS):
                pts.append((r, l, p))

    max_diff = 0.0
    mismatches = 0
    for r, l, p in pts:
        s_np = compute_reliability(float(r), float(l), float(p))
        s_sk = compute_reliability_skfuzzy(float(r), float(l), float(p))
        diff = abs(s_np - s_sk)
        if diff > max_diff:
            max_diff = diff
        if map_to_protocol(s_np) != map_to_protocol(s_sk):
            mismatches += 1
            print(f"MISMATCH at ({r}, {l}, {p}): np={s_np}, sk={s_sk}")

    print(f"Total titik diuji     : {len(pts)}")
    print(f"Max |score_np - sk|   : {max_diff:.3e}")
    print(f"Beda keputusan protokol: {mismatches} / {len(pts)}")

    # Benchmark 5000 panggilan NumPy
    t_np = []
    for r, l, p in pts[:600]:
        t0 = time.perf_counter()
        compute_reliability(float(r), float(l), float(p))
        t_np.append((time.perf_counter() - t0) * 1000.0)
    print(f"Waktu NumPy (600 calls): median={statistics.median(t_np):.4f} ms, mean={statistics.mean(t_np):.4f} ms, max={max(t_np):.4f} ms, total={sum(t_np):.2f} ms")


if __name__ == "__main__":
    main()
