"""Uji kecil sebelum full run:
1. QoS 0 loss 30% (PDR)
2. QoS 2 loss 0%
3. Adaptive vs CoAP CON loss 0%
"""

import asyncio
import os
import socket
import statistics
import subprocess
import sys
import time

from dotenv import load_dotenv

from simulation import config as C
from simulation.node_simulator import build_messages
from simulation.run_experiment import run_one

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


def ensure_broker():
    load_dotenv()
    try:
        socket.create_connection((C.HOST, C.BROKER_PORT), timeout=1).close()
        return None
    except OSError:
        mosq = os.getenv("MOSQUITTO_PATH")
        if not mosq:
            raise RuntimeError(f"Broker tidak aktif di port {C.BROKER_PORT}.")
        proc = subprocess.Popen(
            [mosq, "-c", str(C.BROKER_CONF)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)
        return proc


def report(label, rows, summary):
    latencies = sorted(
        float(row["latency_ms"]) for row in rows if row["latency_ms"] != ""
    )
    pdr = 100.0 * summary["n_recv"] / summary["n_sent"]
    median = statistics.median(latencies) if latencies else float("nan")
    mean = statistics.mean(latencies) if latencies else float("nan")
    p95 = latencies[int(0.95 * len(latencies))] if latencies else float("nan")
    print(
        f"  {label:28s} | PDR={pdr:6.2f}% "
        f"({summary['n_recv']}/{summary['n_sent']}) | "
        f"dur={summary['duration_s']:5.1f}s | "
        f"lat med={median:7.2f} mean={mean:7.2f} p95={p95:7.2f} ms"
    )
    if rows and rows[0]["scenario"] == "adaptive":
        protocols = {}
        for row in rows:
            protocols[row["protocol"]] = protocols.get(row["protocol"], 0) + 1
        print(f"    protocol mix: {protocols}")


async def main():
    messages = build_messages()
    original_low = C.LOSS_PCT["low"]
    original_high = C.LOSS_PCT["high"]
    try:
        print("=== 1. QoS 0 pada loss 30% (600 pesan, seed=1) ===")
        C.LOSS_PCT["high"] = (30.0, 30.0)
        rows, summary = await run_one(
            "mqtt_qos0", "dlow_lhigh", 1, messages, "test-qos0-l30"
        )
        report("mqtt_qos0 (loss=30%)", rows, summary)

        print("\n=== 2. QoS 2 pada loss 0% (600 pesan, seed=1) ===")
        C.LOSS_PCT["low"] = (0.0, 0.0)
        rows, summary = await run_one(
            "mqtt_qos2", "dlow_llow", 1, messages, "test-qos2-l0"
        )
        report("mqtt_qos2 (loss=0%)", rows, summary)

        print("\n=== 3. Adaptive vs CoAP CON pada loss 0% ===")
        for scenario in ("coap_con", "adaptive"):
            rows, summary = await run_one(
                scenario, "dlow_llow", 1, messages, f"test-{scenario}-l0"
            )
            report(f"{scenario} (loss=0%)", rows, summary)
    finally:
        C.LOSS_PCT["low"] = original_low
        C.LOSS_PCT["high"] = original_high


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(main())
    finally:
        if broker:
            broker.terminate()
