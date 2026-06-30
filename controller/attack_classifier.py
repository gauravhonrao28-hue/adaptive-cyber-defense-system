class AttackClassifier:

    def classify(
        self,
        requests,
        failed_logins
    ):

        if failed_logins > 15:
            return "BRUTE_FORCE"

        if requests > 500:
            return "DDOS"

        if requests > 100:
            return "PORT_SCAN"

        return "NORMAL"


attack_classifier = AttackClassifier()