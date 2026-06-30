import unittest

from defense.risk_engine import risk_engine


class TestRiskEngine(unittest.TestCase):

    def test_low_risk(self):

        score = risk_engine.calculate(
            requests=50,
            failed_logins=10,
            anomaly=1,
            reputation=0
        )

        self.assertLess(score, 50)

    def test_medium_risk(self):

        score = risk_engine.calculate(
            requests=50,
            failed_logins=10,
            anomaly=1,
            reputation=0
        )

        self.assertEqual(score, 40)

    def test_high_risk(self):

        score = risk_engine.calculate(
            requests=100,
            failed_logins=20,
            anomaly=-1,
            reputation=20
        )

        self.assertGreaterEqual(score, 70)

    def test_risk_never_above_100(self):

        score = risk_engine.calculate(
            requests=1000,
            failed_logins=100,
            anomaly=-1,
            reputation=100
        )

        self.assertEqual(score, 100)

    def test_low_level(self):

        level = risk_engine.get_level(20)

        self.assertEqual(level, "LOW")

    def test_medium_level(self):

        level = risk_engine.get_level(55)

        self.assertEqual(level, "MEDIUM")

    def test_high_level(self):

        level = risk_engine.get_level(75)

        self.assertEqual(level, "HIGH")

    def test_critical_level(self):

        level = risk_engine.get_level(95)

        self.assertEqual(level, "CRITICAL")


if __name__ == "__main__":
    unittest.main()