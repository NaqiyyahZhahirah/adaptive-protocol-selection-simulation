import asyncio
import os
import socket
import subprocess
import time

import numpy as np
from dotenv import load_dotenv

from simulation import config as C
from simulation.coap_scheme import CoapSender
from simulation.node_simulator import build_messages
from simulation.run_experiment import broker_alive, run_one


def ensure_broker():
    load_dotenv()
    if broker_alive():
        return None
    path = os.getenv("MOSQUITTO_PATH")
    if not path:
        raise RuntimeError("Mosquitto tidak aktif dan MOSQUITTO_PATH tidak ada.")
    proc = subprocess.Popen(
        [path, "-c", str(C.BROKER_CONF)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(1.5)
    if not broker_alive():
        proc.terminate()
        raise RuntimeError("Mosquitto gagal aktif.")
    return proc


def percentile(values, q):
    return float(np.percentile(values, q)) if len(values) else 0.0


async def main():
    waits = []
    acquire_calls = 0
    original = CoapSender._acquire

    async def measured_acquire(self):
        nonlocal acquire_calls
        acquire_calls += 1
        pool_full = len(self.free) == 0 and len(self.all) >= self.max_ctx
        started = time.perf_counter() if pool_full else None
        ctx = await original(self)
        if pool_full:
            waits.append(time.perf_counter() - started)
        return ctx

    CoapSender._acquire = measured_acquire
    try:
        messages = build_messages()
        await run_one(
            "coap_con", "dhigh_lhigh", 1, messages,
            "diag-coap-pool-dhigh-lhigh",
        )
    finally:
        CoapSender._acquire = original

    waits_ms = np.asarray(waits, dtype=float) * 1000.0
    print(f"acquire_calls={acquire_calls}")
    print(f"pool_wait_calls={len(waits_ms)}")
    print(
        "pool_wait_ms "
        f"median={percentile(waits_ms, 50):.3f} "
        f"p95={percentile(waits_ms, 95):.3f} "
        f"max={percentile(waits_ms, 100):.3f}"
    )


if __name__ == "__main__":
    broker = ensure_broker()
    try:
        asyncio.run(main())
    finally:
        if broker:
            broker.terminate()
