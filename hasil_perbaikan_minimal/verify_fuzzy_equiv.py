"""Buktikan inferensi NumPy identik dengan scikit-fuzzy."""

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
    points = list(zip(
        rng.uniform(-10, RTT_MAX + 20, 2000),
        rng.uniform(-2, LOSS_MAX + 5, 2000),
        rng.uniform(-5, V_MAKS + 10, 2000),
    ))
    for r in (0.0, 58.4, 129.3, 218.6, RTT_MAX):
        for l in (0.0, 5.0, 10.0, 12.5, 15.0, 20.0, LOSS_MAX):
            for p in (0.0, 15.0, 30.0, 32.5, 35.0, 37.5, 50.0, V_MAKS):
                points.append((r, l, p))

    max_diff = 0.0
    mismatches = 0
    for r, l, p in points:
        np_score = compute_reliability(float(r), float(l), float(p))
        sk_score = compute_reliability_skfuzzy(float(r), float(l), float(p))
        max_diff = max(max_diff, abs(np_score - sk_score))
        mismatches += map_to_protocol(np_score) != map_to_protocol(sk_score)

    durations = []
    for r, l, p in points[:600]:
        started = time.perf_counter()
        compute_reliability(float(r), float(l), float(p))
        durations.append((time.perf_counter() - started) * 1000.0)

    print(f"Total titik diuji     : {len(points)}")
    print(f"Max |score_np - sk|   : {max_diff:.3e}")
    print(f"Beda keputusan protokol: {mismatches} / {len(points)}")
    print(
        "Waktu NumPy (600 calls): "
        f"median={statistics.median(durations):.4f} ms, "
        f"mean={statistics.mean(durations):.4f} ms, "
        f"max={max(durations):.4f} ms, "
        f"total={sum(durations):.2f} ms"
    )


if __name__ == "__main__":
    main()
