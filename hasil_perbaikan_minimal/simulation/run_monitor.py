import asyncio
import os
import time
from contextlib import suppress

import psutil


class RunMonitor:
    """Low-frequency process and event-loop monitoring for one run."""

    def __init__(self, run_id, scenario, condition, seed, interval_s=1.0):
        self.run_id = run_id
        self.scenario = scenario
        self.condition = condition
        self.seed = seed
        self.interval_s = interval_s
        self._process = psutil.Process(os.getpid())
        self._loop = None
        self._task = None
        self._started = None
        self._cpu = []
        self._rss_mb = []
        self._lag_ms = []

    def start(self):
        self._loop = asyncio.get_running_loop()
        self._started = time.perf_counter()
        self._process.cpu_percent(None)
        self._task = self._loop.create_task(self._sample())

    async def _sample(self):
        expected = self._loop.time() + self.interval_s
        while True:
            await asyncio.sleep(self.interval_s)
            now = self._loop.time()
            self._lag_ms.append(max(0.0, now - expected) * 1000.0)
            self._cpu.append(self._process.cpu_percent(None))
            self._rss_mb.append(self._process.memory_info().rss / (1024.0 ** 2))
            expected = now + self.interval_s

    def is_running(self):
        return self._task is not None and not self._task.done()

    async def stop(self):
        if self._task is not None:
            self._task.cancel()
            with suppress(asyncio.CancelledError):
                await self._task
            self._task = None

        cpu_avg = sum(self._cpu) / len(self._cpu) if self._cpu else 0.0
        rss_avg = sum(self._rss_mb) / len(self._rss_mb) if self._rss_mb else 0.0
        lag_avg = sum(self._lag_ms) / len(self._lag_ms) if self._lag_ms else 0.0
        return {
            "run_id": self.run_id,
            "scenario": self.scenario,
            "condition": self.condition,
            "seed": self.seed,
            "cpu_percent_avg": round(cpu_avg, 3),
            "cpu_percent_max": round(max(self._cpu), 3) if self._cpu else 0.0,
            "rss_mb_avg": round(rss_avg, 3),
            "rss_mb_max": round(max(self._rss_mb), 3) if self._rss_mb else 0.0,
            "event_loop_lag_ms_avg": round(lag_avg, 3),
            "event_loop_lag_ms_max": round(max(self._lag_ms), 3)
                if self._lag_ms else 0.0,
            "sample_count": len(self._lag_ms),
            "monitor_duration_s": round(time.perf_counter() - self._started, 3),
        }
