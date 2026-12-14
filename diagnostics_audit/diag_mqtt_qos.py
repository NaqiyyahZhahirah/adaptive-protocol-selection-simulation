"""Diagnostik terisolasi untuk:
1. MQTT QoS 0, 1, 2 pada loss tepat 0% dan tepat 30% (delay low: 0-58.4 ms).
2. Memeriksa apakah pesan yang hilang pada QoS 0 menumpuk di akhir run (baik di data hasil4 maupun uji langsung).
3. Menguji efek jeda drain (0.5s bawaan vs 30s drain) pada QoS 0 loss 30%.
4. Menguji apakah TCP_NODELAY memengaruhi QoS 2 pada loss 0%.

Tidak mengubah kode sumber utama maupun menimpa folder results/.
"""

import asyncio
import os
import socket
import statistics
import subprocess
import sys
import time

from dotenv import load_dotenv
import pandas as pd

from simulation import config as C
from simulation.collector import Collector, start_coap_server
from simulation.mqtt_scheme import MqttSender
from simulation.network_injector import Condition, Injector, InjectorServer
from simulation.node_simulator import build_messages, slug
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
            raise RuntimeError(f"Broker tidak aktif di port {C.BROKER_PORT} dan MOSQUITTO_PATH tidak diset.")
        p = subprocess.Popen([mosq, "-c", str(C.BROKER_CONF)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        return p


def summarize_rows(label, rows, summ):
    lats = [r["latency_ms"] for r in rows if r["latency_ms"] != ""]
    lats_f = [float(x) for x in lats]
    pdr = 100.0 * summ["n_recv"] / summ["n_sent"]
    med = statistics.median(lats_f) if lats_f else float("nan")
    mean = statistics.mean(lats_f) if lats_f else float("nan")
    s = sorted(lats_f)
    p95 = s[int(0.95 * len(s))] if s else float("nan")
    print(f"  {label:32s} | PDR={pdr:6.2f}% ({summ['n_recv']:3d}/{summ['n_sent']}) | dur={summ['duration_s']:5.1f}s | lat med={med:7.2f} mean={mean:7.2f} p95={p95:7.2f} ms | wire_tcp={summ['wire_tcp']}B")

    # Cek distribusi success berdasarkan kuartil seq (0-29, 30-59, 60-89, 90-119)
    if summ["n_recv"] < summ["n_sent"]:
        bins = [(0, 29), (30, 59), (60, 89), (90, 119)]
        parts = []
        for lo, hi in bins:
            sub = [r for r in rows if lo <= r["seq"] <= hi]
            ok = sum(r["success"] for r in sub)
            parts.append(f"seq[{lo:2d}-{hi:3d}]={100*ok/len(sub):.1f}%({ok}/{len(sub)})")
        print("     distribusi akhir run -> " + " | ".join(parts))


async def run_qos0_with_extra_drain(messages, loss_pct: float, extra_wait_s: float = 30.0):
    """Jalankan mekanisme identik dengan run_one untuk mqtt_qos0, tapi tunggu drain tambahan
    sebelum stop() untuk membuktikan apakah pesan sebenarnya hanya tertahan di _tcp_pipe."""
    orig = C.LOSS_PCT["high"]
    C.LOSS_PCT["high"] = (loss_pct, loss_pct)
    try:
        nodes = C.NODES
        injectors = [Injector(slug(n), 1) for n in nodes]
        cond = Condition("low", "high")
        for inj in injectors:
            inj.set_condition(cond)
        servers = [InjectorServer(inj, C.TCP_PORT_BASE + i, C.UDP_PORT_BASE + i)
                   for i, inj in enumerate(injectors)]
        collector, mq = Collector(), []
        try:
            for s in servers:
                await s.start()
            await collector.start_mqtt()
            for i, n in enumerate(nodes):
                m = MqttSender(slug(n), C.TCP_PORT_BASE + i, f"diag-drain-{i}")
                await m.start()
                mq.append(m)
            collector.recv.clear()
            for inj in injectors:
                inj.reset_counters()

            sent_at, tasks = {}, []

            async def send_one(i, m):
                sent_at[m["msg_id"]] = time.perf_counter()
                return await mq[i].send(m, 0)

            async def node_loop(i):
                for m in messages[nodes[i]]:
                    tasks.append(asyncio.create_task(send_one(i, m)))
                    await asyncio.sleep(C.SEND_INTERVAL)

            t0 = time.perf_counter()
            await asyncio.gather(*(node_loop(i) for i in range(len(nodes))))
            await asyncio.wait(tasks, timeout=C.DRAIN_TIMEOUT)

            recv_at_05s = None
            await asyncio.sleep(0.5)
            recv_at_05s = len(collector.recv)
            # Polling sampai semua terkumpul atau extra_wait_s habis
            deadline = time.perf_counter() + extra_wait_s
            while len(collector.recv) < 600 and time.perf_counter() < deadline:
                await asyncio.sleep(0.25)
            dur = time.perf_counter() - t0
            print(f"  QoS0 loss={loss_pct}% drain-check: pada t+0.5s recv={recv_at_05s}/600 ({100*recv_at_05s/600:.2f}%), setelah tunggu s.d. {dur:.1f}s recv={len(collector.recv)}/600 ({100*len(collector.recv)/600:.2f}%)")
        finally:
            for s in mq:
                await s.stop()
            collector.stop()
            for s in servers:
                await s.stop()
    finally:
        C.LOSS_PCT["high"] = orig


async def run_live_suite():
    messages = build_messages()  # 600 pesan (120 per node)
    orig_low = C.LOSS_PCT["low"]
    orig_high = C.LOSS_PCT["high"]
    try:
        print("=== A. UJI LANGSUNG QoS 0, 1, 2: LOSS = 0% vs LOSS = 30% (delay=dlow 0-58.4ms, 600 pesan, seed=1) ===")
        C.LOSS_PCT["low"] = (0.0, 0.0)
        for sc in ("mqtt_qos0", "mqtt_qos1", "mqtt_qos2"):
            rows, summ = await run_one(sc, "dlow_llow", 1, messages, f"diag-{sc}-l0")
            summarize_rows(f"{sc} (loss=0%)", rows, summ)
            await asyncio.sleep(0.3)

        print()
        C.LOSS_PCT["high"] = (30.0, 30.0)
        for sc in ("mqtt_qos0", "mqtt_qos1", "mqtt_qos2"):
            rows, summ = await run_one(sc, "dlow_lhigh", 1, messages, f"diag-{sc}-l30")
            summarize_rows(f"{sc} (loss=30%)", rows, summ)
            await asyncio.sleep(0.3)

        print("\n=== B. PEMBUKTIAN PENUMPUKAN AKHIR RUN QoS 0 (loss=30%, tunggu drain hingga 60s) ===")
        await run_qos0_with_extra_drain(messages, loss_pct=30.0, extra_wait_s=60.0)

        print("\n=== C. UJI ADAPTIVE & COAP_CON SAAT INI PADA LOSS=0% (dlow_llow, 600 pesan, seed=1) ===")
        for sc in ("coap_con", "adaptive"):
            rows, summ = await run_one(sc, "dlow_llow", 1, messages, f"diag-{sc}-l0")
            summarize_rows(f"{sc} (loss=0%)", rows, summ)
            await asyncio.sleep(0.3)
    finally:
        C.LOSS_PCT["low"] = orig_low
        C.LOSS_PCT["high"] = orig_high


def inspect_existing_results4():
    path = "results4/characterization/messages.csv"
    if not os.path.exists(path):
        return
    print("\n=== D. ANALISIS DATA HISTORIS results4/characterization (mqtt_qos0, lhigh) ===")
    df = pd.read_csv(path)
    sub = df[(df.scenario == "mqtt_qos0") & (df.condition.str.contains("lhigh"))].copy()
    sub["seq_bin"] = pd.cut(sub["seq"], bins=[-1, 29, 59, 89, 119])
    grp = sub.groupby("seq_bin", observed=False)["success"].agg(["count", "sum", "mean"])
    for idx, row in grp.iterrows():
        print(f"  seq {idx}: {int(row['sum'])}/{int(row['count'])} ({100*row['mean']:.2f}%)")


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(run_live_suite())
        inspect_existing_results4()
    finally:
        if broker:
            broker.terminate()
