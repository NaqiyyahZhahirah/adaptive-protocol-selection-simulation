"""Uji kecil sebelum full run setelah 3 perbaikan minimal:
1. MQTT QoS 0 pada loss 30% (PDR & drain)
2. MQTT QoS 2 pada loss 0% (latency)
3. Adaptive vs CoAP CON pada loss 0% (latency, protocol mix, estimator)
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
        p = subprocess.Popen([mosq, "-c", str(C.BROKER_CONF)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        return p


def report(label, rows, summ):
    lats = sorted(float(r["latency_ms"]) for r in rows if r["latency_ms"] != "")
    pdr = 100.0 * summ["n_recv"] / summ["n_sent"]
    med = statistics.median(lats) if lats else float("nan")
    mean = statistics.mean(lats) if lats else float("nan")
    p95 = lats[int(0.95 * len(lats))] if lats else float("nan")
    print(f"  {label:28s} | PDR={pdr:6.2f}% ({summ['n_recv']}/{summ['n_sent']}) | dur={summ['duration_s']:5.1f}s | lat med={med:7.2f} mean={mean:7.2f} p95={p95:7.2f} ms | wire_tcp={summ['wire_tcp']}B wire_udp={summ['wire_udp']}B")
    if rows and rows[0]["scenario"] == "adaptive":
        protos = {}
        rtts = [float(r["estimator_rtt_ms"]) for r in rows if r["estimator_rtt_ms"] != ""]
        losses = [float(r["estimator_packet_loss_pct"]) for r in rows if r["estimator_packet_loss_pct"] != ""]
        for r in rows:
            protos[r["protocol"]] = protos.get(r["protocol"], 0) + 1
        print(f"    protocol mix: {protos}")
        if rtts:
            print(f"    estimator rtt_ms  : min={min(rtts):.2f} med={statistics.median(rtts):.2f} max={max(rtts):.2f} ms")
        if losses:
            print(f"    estimator loss_pct: min={min(losses):.2f} med={statistics.median(losses):.2f} max={max(losses):.2f} %")


async def main():
    messages = build_messages()  # 600 pesan (120 per node)
    orig_low = C.LOSS_PCT["low"]
    orig_high = C.LOSS_PCT["high"]
    try:
        print("=== 1. QoS 0 pada loss 30% (dlow_lhigh, 600 pesan, seed=1) ===")
        C.LOSS_PCT["high"] = (30.0, 30.0)
        rows, summ = await run_one("mqtt_qos0", "dlow_lhigh", 1, messages, "test-qos0-l30")
        report("mqtt_qos0 (loss=30%)", rows, summ)
        await asyncio.sleep(0.3)

        print("\n=== 2. QoS 2 pada loss 0% (dlow_llow, 600 pesan, seed=1) ===")
        C.LOSS_PCT["low"] = (0.0, 0.0)
        rows, summ = await run_one("mqtt_qos2", "dlow_llow", 1, messages, "test-qos2-l0")
        report("mqtt_qos2 (loss=0%)", rows, summ)
        await asyncio.sleep(0.3)

        print("\n=== 3. Adaptive vs CoAP CON pada loss 0% (dlow_llow, 600 pesan, seed=1) ===")
        for sc in ("coap_con", "adaptive"):
            rows, summ = await run_one(sc, "dlow_llow", 1, messages, f"test-{sc}-l0")
            report(f"{sc} (loss=0%)", rows, summ)
            await asyncio.sleep(0.3)
    finally:
        C.LOSS_PCT["low"] = orig_low
        C.LOSS_PCT["high"] = orig_high


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(main())
    finally:
        if broker:
            broker.terminate()
