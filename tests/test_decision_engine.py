import unittest

from fuzzy_engine.decision_engine import map_to_protocol


class MapToProtocolTests(unittest.TestCase):
    def test_scores_50_and_below_select_coap_con(self):
        for score in (0, 20, 35, 45, 49.4, 50.0):
            with self.subTest(score=score):
                self.assertEqual(
                    map_to_protocol(score),
                    {"protocol": "CoAP", "mode": "CON"},
                )

    def test_score_above_50_select_mqtt_qos1(self):
        for score in (50.06, 50.1, 65, 100):
            with self.subTest(score=score):
                self.assertEqual(
                    map_to_protocol(score),
                    {"protocol": "MQTT", "qos": 1},
                )


if __name__ == "__main__":
    unittest.main()
