import asyncio
from collections import deque

from fuzzy_engine.decision_engine import compute_reliability, map_to_protocol
from simulation import config as C

def _priority_protocol(category: str) -> dict | None:
    """Return the fixed protocol override for normal data, if applicable."""
    if category == "normal":
        return {"protocol": "CoAP", "mode": "CON"}
    return None


class AdaptiveController:
    """Satu instance per node. Estimasi jaringan dari ACK, diperbarui tiap
    WINDOW pesan; PM2.5 24 jam dievaluasi pada tiap pesan."""

    def __init__(self, mqtt_sender, coap_sender):
        self.mqtt, self.coap = mqtt_sender, coap_sender
        self.window = deque(maxlen=C.WINDOW)     # (delay_ms|None, first_try_failed, n_arah)
        self.n_sent = 0
        self.rtt_ms = self.loss_pct = None
        self.watchers = []
        self.ack_success_total = 0
        self.ack_timeout_total = 0
        self.ack_late_total = 0
        self.ack_failure_total = 0
        self.refresh_id = 0
        self.last_refresh = {}
        self._window_meta = deque(maxlen=C.WINDOW)

    def _refresh(self):
        obs = list(self.window)
        if not obs:
            return
        f = sum(1 for _, bad, _ in obs if bad) / len(obs)
        mean_dir = sum(n for _, _, n in obs) / len(obs)
        # Kegagalan percobaan pertama per pertukaran -> loss per arah (Tabel 3.3).
        self.loss_pct = 100.0 * (1.0 - (1.0 - f) ** (1.0 / mean_dir))
        rtts = [r for r, bad, _ in obs if not bad and r is not None]
        self.rtt_ms = sum(rtts) / len(rtts) if rtts else None
        self.refresh_id += 1
        self.last_refresh = {
            "refresh_id": self.refresh_id,
            "window_size": len(obs),
            "window_ack_count": sum(1 for _, bad, _ in obs if not bad),
            "window_timeout_count": sum(
                item["first_attempt_timeout"] for item in self._window_meta
            ),
            "window_failed_count": sum(
                item["final_delivery_failure"] for item in self._window_meta
            ),
        }

    def decide(self, pm25_24h, category: str = ""):
        """Hitung skor reliabilitas fuzzy dan tentukan protokol.

        Urutan keputusan:
        1. Priority override: kategori normal selalu menggunakan CoAP CON.
        2. Semua kategori selain normal diputuskan oleh fuzzy engine berdasarkan
           estimasi RTT, loss, dan nilai PM2.5.

        Mengembalikan (score, protocol_dict). Skor normal override adalah 0.0;
        selain itu, skor berasal dari fuzzy engine [0,100].
        """
        # --- 1. Priority override ---
        override = _priority_protocol(category)
        if override is not None:
            return 0.0, override

        # --- 2. Fuzzy decision for every other category ---
        if self.loss_pct is None:
            init_rtt = self.rtt_ms if self.rtt_ms is not None else 20.0
            score = compute_reliability(init_rtt, 0.0, pm25_24h)
        else:
            rtt = self.rtt_ms if self.rtt_ms is not None else C.RTT_MS["high"][1]
            score = compute_reliability(rtt, self.loss_pct, pm25_24h)
        return score, map_to_protocol(score)

    async def _wait_for_refresh_window(self):
        """Metode no-op untuk kompatibilitas ke belakang.
        Pipeline transmisi bersifat non-blocking: pembaruan window berjalan
        asinkron di _watch tanpa menahan transmisi pesan baru di memori."""
        pass

    async def _watch(self, inner, proto, qos):
        n_dir = 4 if (proto == "mqtt" and qos == 2) else 2
        done, _ = await asyncio.wait({inner}, timeout=C.FIRST_TRY_S[proto])
        first_attempt_timeout = not done
        if first_attempt_timeout:
            self.ack_timeout_total += 1

        final_wait = C.MQTT_ACK_WAIT if proto == "mqtt" else C.COAP_WAIT["CON"]
        try:
            await asyncio.wait_for(asyncio.shield(inner), final_wait)
        except asyncio.TimeoutError:
            # Sender-level timeout is the final boundary; shield prevents the
            # controller from cancelling protocol-managed retransmissions.
            if not inner.done():
                rec = {
                    "acked": False,
                    "t_send": None,
                    "t_ack": None,
                    "protocol": f"{proto}_qos{qos}" if proto == "mqtt"
                    else f"{proto}_con",
                }
            else:
                rec = inner.result()
            final_failure = True
        except asyncio.CancelledError:
            raise
        except Exception:
            final_failure = True
            rec = {
                "acked": False,
                "t_send": None,
                "t_ack": None,
                "protocol": f"{proto}_qos{qos}" if proto == "mqtt"
                else f"{proto}_con",
            }
        else:
            rec = inner.result()
            final_failure = not rec.get("acked", False)

        # Evaluasi untuk sliding window estimator (self.window):
        # Jika gagal pada percobaan pertama (timeout FIRST_TRY_S) atau gagal final:
        # dicatat sebagai kegagalan paket (loss = True) dan RTT = None agar
        # penalti retransmisi TCP (1.0s) tidak mengotori estimasi RTT propagasi link.
        if first_attempt_timeout or final_failure:
            self.window.append((None, True, n_dir))
        else:
            rtt = (rec["t_ack"] - rec["t_send"]) * 1000.0 / (n_dir / 2)
            self.window.append((rtt, False, n_dir))
        # Segera perbarui estimasi sliding window secara asinkron setiap ada sampel ACK baru
        self._refresh()

        if final_failure:
            self.ack_failure_total += 1
            self._window_meta.append({
                "first_attempt_timeout": first_attempt_timeout,
                "final_delivery_failure": True,
            })
            rec["ack_status"] = "failed"
            rec["final_ack_received"] = False
            rec["final_delivery_failure"] = True
            rec["final_ack_delay_ms"] = ""
        else:
            self._window_meta.append({
                "first_attempt_timeout": first_attempt_timeout,
                "final_delivery_failure": False,
            })
            self.ack_success_total += 1
            rec["ack_status"] = "late" if first_attempt_timeout else "on_time"
            rec["final_ack_received"] = True
            rec["final_delivery_failure"] = False
            rec["final_ack_delay_ms"] = round(
                (rec["t_ack"] - rec["t_send"]) * 1000.0, 3
            )
            if first_attempt_timeout:
                self.ack_late_total += 1
        rec["first_attempt_timeout"] = first_attempt_timeout
        return rec

    async def send(self, msg):
        self.n_sent += 1
        rtt_input = self.rtt_ms if self.rtt_ms is not None else (
            20.0 if self.loss_pct is None else C.RTT_MS["high"][1]
        )
        # Teruskan category dari pesan agar priority override aktif.
        score, dec = self.decide(msg["pm25_24h"], msg.get("category", ""))
        if dec["protocol"] == "MQTT":
            proto, qos = "mqtt", dec["qos"]
            inner = asyncio.ensure_future(self.mqtt.send(msg, qos))
        else:
            proto, qos = "coap", 0
            inner = asyncio.ensure_future(self.coap.send(msg, dec["mode"]))
        watcher = asyncio.create_task(self._watch(inner, proto, qos))
        self.watchers.append(watcher)
        rec = await watcher
        diagnostics = {
            "estimator_refresh_id": self.refresh_id,
            "estimator_rtt_ms": round(self.rtt_ms, 3) if self.rtt_ms is not None else "",
            "estimator_delivery_failure_pct": round(self.loss_pct, 3)
                if self.loss_pct is not None else "",
            "estimator_packet_loss_pct": round(self.loss_pct, 3)
                if self.loss_pct is not None else "",
            "estimator_window_size": self.last_refresh.get("window_size", 0),
            "window_ack_count": self.last_refresh.get("window_ack_count", 0),
            "window_timeout_count": self.last_refresh.get("window_timeout_count", 0),
            "window_failed_count": self.last_refresh.get("window_failed_count", 0),
            "ack_success_total": self.ack_success_total,
            "ack_timeout_total": self.ack_timeout_total,
            "ack_late_total": self.ack_late_total,
            "ack_failure_total": self.ack_failure_total,
        }
        rec.update(diagnostics)
        rec["score"] = round(score, 1)
        return rec
