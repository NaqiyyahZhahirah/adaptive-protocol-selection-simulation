"""Diagnostik lanjutan:
1. Investigasi penyebab latensi MQTT QoS 2 (TCP_NODELAY vs _tcp_pipe HoL queue pada loss 0% vs dlow_llow).
2. Mengukur perilaku estimator RTT, estimator packet loss, dan score/protocol pada AdaptiveController.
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
from simulation.adaptive_scheme import AdaptiveController
from simulation.collector import Collector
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
            raise RuntimeError(f"Broker tidak aktif di port {C.BROKER_PORT}.")
        p = subprocess.Popen([mosq, "-c", str(C.BROKER_CONF)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        return p


class InstrumentedAdaptive(AdaptiveController):
    """Subclass read-only untuk merekam snapshot estimator tanpa mengubah adaptive_scheme.py."""

    def __init__(self, mqtt_sender, coap_sender, logs):
        super().__init__(mqtt_sender, coap_sender)
        self.logs = logs

    async def send(self, msg):
        t0 = time.perf_counter()
        rec = await super().send(msg)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        self.logs.append({
            "msg_id": msg["msg_id"],
            "category": msg["category"],
            "pm25_24h": round(msg["pm25_24h"], 2),
            "rtt_est": round(self.rtt_ms, 2) if self.rtt_ms is not None else None,
            "loss_est": round(self.loss_pct, 2) if self.loss_pct is not None else None,
            "score": rec["score"],
            "protocol": rec["protocol"],
            "acked": rec["acked"],
            "send_dt_ms": round(dt_ms, 2),
        })
        return rec


async def test_adaptive_estimator(messages, cond_name: str, seed: int = 1):
    """Jalankan adaptive menggunakan komponen identik dengan run_one, sambil mencatat estimator."""
    from simulation.coap_scheme import CoapSender
    from simulation.collector import start_coap_server
    from simulation.run_experiment import ConditionDriver

    nodes = C.NODES
    n_msgs = sum(len(messages[n]) for n in nodes)
    injectors = [Injector(slug(n), seed) for n in nodes]
    servers = [InjectorServer(inj, C.TCP_PORT_BASE + i, C.UDP_PORT_BASE + i)
               for i, inj in enumerate(injectors)]
    collector, coap_srv, mq, co, ctl = Collector(), None, [], [], []
    logs = []
    try:
        for s in servers:
            await s.start()
        coap_srv = await start_coap_server(collector, C.COAP_SERVER_PORT)
        await collector.start_mqtt()
        for i, n in enumerate(nodes):
            m = MqttSender(slug(n), C.TCP_PORT_BASE + i, f"est-{cond_name}-{i}")
            await m.start()
            mq.append(m)
            c = CoapSender(C.UDP_PORT_BASE + i)
            await c.start()
            co.append(c)
        ctl = [InstrumentedAdaptive(mq[i], co[i], logs) for i in range(len(nodes))]
        driver = ConditionDriver(injectors, cond_name, seed, n_msgs)
        collector.recv.clear()
        for inj in injectors:
            inj.reset_counters()

        sent_at, tasks = {}, []

        async def send_one(i, m):
            sent_at[m["msg_id"]] = time.perf_counter()
            return await ctl[i].send(m)

        async def node_loop(i):
            for m in messages[nodes[i]]:
                driver.tick()
                tasks.append(asyncio.create_task(send_one(i, m)))
                await asyncio.sleep(C.SEND_INTERVAL)

        await asyncio.gather(*(node_loop(i) for i in range(len(nodes))))
        _, pending = await asyncio.wait(tasks, timeout=C.DRAIN_TIMEOUT)
        for p in pending:
            p.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.sleep(0.5)

        lats = [round((collector.recv[mid][0] - sent_at[mid]) * 1000, 2)
                for mid in sent_at if mid in collector.recv]
        rtts = [x["rtt_est"] for x in logs if x["rtt_est"] is not None]
        losses = [x["loss_est"] for x in logs if x["loss_est"] is not None]
        protos = {}
        for x in logs:
            protos[x["protocol"]] = protos.get(x["protocol"], 0) + 1
        s_lat = sorted(lats)
        p95 = s_lat[int(0.95 * len(s_lat))] if s_lat else float("nan")
        print(f"  adaptive {cond_name:12s} | PDR={100*len(lats)/len(sent_at):.2f}% | e2e lat med={statistics.median(lats):.2f} mean={statistics.mean(lats):.2f} p95={p95:.2f} ms")
        print(f"    protocol mix: {protos}")
        print(f"    estimator rtt_ms  : min={min(rtts):.2f} med={statistics.median(rtts):.2f} max={max(rtts):.2f} ms (injeksi max RTT={C.RTT_MS[cond_name.split('_')[0][1:]][1]})")
        print(f"    estimator loss_pct: min={min(losses):.2f} med={statistics.median(losses):.2f} max={max(losses):.2f} % (injeksi p_loss={[round(100*i.p_loss,2) for i in injectors]})")
    finally:
        for s in mq:
            await s.stop()
        for s in co:
            await s.stop()
        collector.stop()
        if coap_srv:
            await coap_srv.shutdown()
        for s in servers:
            await s.stop()


async def main():
    messages = build_messages()
    print("=== 1. UJI MQTT QoS 2 PADA dlow_llow NORMAL (0-5% loss) PER SEED ===")
    for seed in (1, 2, 3):
        rows, summ = await run_one("mqtt_qos2", "dlow_llow", seed, messages, f"diag-qos2-s{seed}")
        lats = [float(r["latency_ms"]) for r in rows if r["latency_ms"] != ""]
        s = sorted(lats)
        print(f"  mqtt_qos2 dlow_llow seed={seed} | dur={summ['duration_s']:4.1f}s | lat med={statistics.median(lats):7.2f} mean={statistics.mean(lats):7.2f} p95={s[int(0.95*len(s))]:7.2f} ms")
        await asyncio.sleep(0.3)

    print("\n=== 2. UJI ADAPTIVE & ESTIMATOR SAAT INI (dlow_llow & dhigh_lhigh, seed=1) ===")
    await test_adaptive_estimator(messages, "dlow_llow", seed=1)
    await asyncio.sleep(0.3)
    await test_adaptive_estimator(messages, "dhigh_lhigh", seed=1)


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(main())
    finally:
        if broker:
            broker.terminate()
