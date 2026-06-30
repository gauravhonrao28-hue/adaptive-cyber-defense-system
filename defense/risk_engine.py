class RiskEngine:

    def calculate(

        self,

        requests,

        failed_logins,

        anomaly,

        reputation

    ):

        score = 0

        score += min(requests, 100) * 0.2

        score += min(failed_logins, 20) * 3

        score += reputation

        if anomaly == -1:

            score += 40

        score = min(int(score), 100)

        return score

    def get_level(self, score):

        if score >= 90:
            return "CRITICAL"

        elif score >= 70:
            return "HIGH"

        elif score >= 50:
            return "MEDIUM"

        return "LOW"

risk_engine = RiskEngine()