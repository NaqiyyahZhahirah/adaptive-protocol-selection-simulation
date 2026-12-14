"""Diagnostik khusus Nagle / TCP_NODELAY pada MQTT QoS 1 & QoS 2 (loss = 0% vs dlow_llow 0-5%).
Menguji di subclass/wrapper lokal tanpa mengubah simulation/*.py.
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
from simulation import network_injector as NI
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
        p = subprocess.Popen([mosq, "-c", str(C.BROKER_CONF)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        return p


async def run_nodelay_comparison():
    messages = build_messages()
    orig_pipe = NI._tcp_pipe
    orig_low = C.LOSS_PCT["low"]

    async def tcp_pipe_nodelay(reader, writer, inj):
        sock = writer.get_extra_info("socket")
        if sock is not None:
            try:
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError:
                pass
        await orig_pipe(reader, writer, inj)

    try:
        print("=== A. QoS 1 & QoS 2 pada loss=0% TANPA TCP_NODELAY vs DENGAN TCP_NODELAY (injector) ===")
        C.LOSS_PCT["low"] = (0.0, 0.0)
        for label, patch in [("default (Nagle ON)", False), ("TCP_NODELAY=1 di pipe", True)]:
            NI._tcp_pipe = tcp_pipe_nodelay if patch else orig_pipe
            for sc in ("mqtt_qos1", "mqtt_qos2"):
                rows, summ = await run_one(sc, "dlow_llow", 1, messages, f"diag-nd-{sc}-{int(patch)}")
                lats = [float(r["latency_ms"]) for r in rows if r["latency_ms"] != ""]
                s = sorted(lats)
                print(f"  {label:24s} | {sc} | dur={summ['duration_s']:4.1f}s | med={statistics.median(lats):6.2f} mean={statistics.mean(lats):6.2f} p95={s[int(0.95*len(s))]:6.2f} ms")
                await asyncio.sleep(0.3)

        print("\n=== B. QoS 2 pada dlow_llow (loss 0-5%, seed=1..3) DENGAN TCP_NODELAY=1 di pipe ===")
        C.LOSS_PCT["low"] = orig_low
        NI._tcp_pipe = tcp_pipe_nodelay
        for seed in (1, 2, 3):
            rows, summ = await run_one("mqtt_qos2", "dlow_llow", seed, messages, f"diag-nd-llow-s{seed}")
            lats = [float(r["latency_ms"]) for r in rows if r["latency_ms"] != ""]
            s = sorted(lats)
            print(f"  TCP_NODELAY=1 | dlow_llow seed={seed} | dur={summ['duration_s']:4.1f}s | med={statistics.median(lats):6.2f} mean={statistics.mean(lats):6.2f} p95={s[int(0.95*len(s))]:6.2f} ms")
            await asyncio.sleep(0.3)
    finally:
        NI._tcp_pipe = orig_pipe
        C.LOSS_PCT["low"] = orig_low


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(run_nodelay_comparison())
    finally:
        if broker:
            broker.terminate()
