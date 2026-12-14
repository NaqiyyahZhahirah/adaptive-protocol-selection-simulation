"""Diagnostik waktu eksekusi fuzzy inference & event-loop lag (read-only terhadap kode utama)."""

import asyncio
import statistics
import time

import numpy as np

from fuzzy_engine.decision_engine import compute_reliability, map_to_protocol


def bench_fuzzy(n_calls: int = 600):
    rng = np.random.default_rng(42)
    rtts = rng.uniform(0, 358.8, n_calls)
    losses = rng.uniform(0, 30.0, n_calls)
    pm25s = rng.uniform(5.0, 62.7, n_calls)

    # Warm-up 5 calls
    for i in range(5):
        compute_reliability(float(rtts[i]), float(losses[i]), float(pm25s[i]))

    times_ms = []
    for i in range(n_calls):
        t0 = time.perf_counter()
        compute_reliability(float(rtts[i]), float(losses[i]), float(pm25s[i]))
        times_ms.append((time.perf_counter() - t0) * 1000.0)

    times_sorted = sorted(times_ms)
    p95 = times_sorted[int(0.95 * len(times_sorted))]
    print("=== 1. BENCHMARK compute_reliability() (single-thread sync) ===")
    print(f"  calls : {n_calls}")
    print(f"  min   : {min(times_ms):.3f} ms")
    print(f"  median: {statistics.median(times_ms):.3f} ms")
    print(f"  mean  : {statistics.mean(times_ms):.3f} ms")
    print(f"  p95   : {p95:.3f} ms")
    print(f"  max   : {max(times_ms):.3f} ms")
    print(f"  total : {sum(times_ms):.1f} ms")
    return times_ms


async def measure_loop_lag(with_fuzzy: bool, duration_s: float = 3.0, n_nodes: int = 5):
    """Simulasikan 5 node mengirim tiap 0.1s + heartbeat 5ms untuk ukur event-loop lag."""
    lags_ms = []
    stop = False

    async def ticker():
        interval = 0.005
        expected = time.perf_counter() + interval
        while not stop:
            await asyncio.sleep(interval)
            now = time.perf_counter()
            lag = max(0.0, (now - expected) * 1000.0)
            lags_ms.append(lag)
            expected = now + interval

    async def node_sim(nid: int):
        rng = np.random.default_rng(100 + nid)
        n_steps = int(duration_s / 0.1)
        for _ in range(n_steps):
            if with_fuzzy:
                compute_reliability(
                    float(rng.uniform(10, 300)),
                    float(rng.uniform(0, 25)),
                    float(rng.uniform(5, 60)),
                )
            await asyncio.sleep(0.1)

    t_tick = asyncio.create_task(ticker())
    await asyncio.gather(*(node_sim(i) for i in range(n_nodes)))
    stop = True
    await t_tick

    s = sorted(lags_ms)
    p95 = s[int(0.95 * len(s))]
    p99 = s[int(0.99 * len(s))]
    over_20 = sum(1 for x in lags_ms if x > 20.0)
    print(f"=== 2. EVENT-LOOP LAG (with_fuzzy={with_fuzzy}, 5 nodes @ 0.1s, {duration_s}s) ===")
    print(f"  ticks : {len(lags_ms)}")
    print(f"  median: {statistics.median(lags_ms):.3f} ms")
    print(f"  mean  : {statistics.mean(lags_ms):.3f} ms")
    print(f"  p95   : {p95:.3f} ms")
    print(f"  p99   : {p99:.3f} ms")
    print(f"  max   : {max(lags_ms):.3f} ms")
    print(f"  lag > 20ms : {over_20} ({100*over_20/len(lags_ms):.1f}%)")


def check_fuzzy_surface():
    """Periksa keputusan fuzzy pada dlow_llow (rtt=20ms, loss=0-5%) untuk tiap kategori PM2.5."""
    print("=== 3. SAMPEL SKOR FUZZY PADA LOSS RENDAH (RTT=20ms) ===")
    for loss in (0.0, 2.5, 5.0):
        for label, pm in [("normal(10)", 10.0), ("warn_low(20)", 20.0), ("warn_mid(32.5)", 32.5), ("critical(45)", 45.0)]:
            sc = compute_reliability(20.0, loss, pm)
            dec = map_to_protocol(sc)
            print(f"  loss={loss:4.1f}%, {label:14s} -> score={sc:5.2f} -> {dec['protocol']}")


if __name__ == "__main__":
    bench_fuzzy(600)
    print()
    asyncio.run(measure_loop_lag(with_fuzzy=False, duration_s=3.0))
    print()
    asyncio.run(measure_loop_lag(with_fuzzy=True, duration_s=3.0))
    print()
    check_fuzzy_surface()
