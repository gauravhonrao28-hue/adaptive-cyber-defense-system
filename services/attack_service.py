from ml.detector import detector

from defense.risk_engine import risk_engine

from defense.ip_reputation import get_score

from defense.blacklist import is_blacklisted

from defense.threat_feed import check_threat_feed

from controller.attack_classifier import attack_classifier

from database.statistics import (
    increment_attack,
    increment_block,
    update_threat
)

from database.attack_logger import (
    save_attack_to_db,
    save_block_to_db
)


class AttackService:

    def evaluate(
        self,
        ip,
        features
    ):

        if is_blacklisted(ip):

            increment_attack()

            increment_block()

            update_threat(
                "CRITICAL"
            )

            # Save to Database
            save_attack_to_db(ip, "BLACKLISTED", 100)
            save_block_to_db(ip)

            return {

                "ip": ip,

                "risk": 100,

                "level": "CRITICAL",

                "action": "BLOCKED",

                "attack_type": "BLACKLISTED"

            }

        attack_type = attack_classifier.classify(
                features[0],
                features[1]
            )
        

        anomaly = detector.predict(
            features
        )

        reputation = get_score(
            ip
        )

        threat_match = (
            check_threat_feed(
                ip
            )
        )

        if threat_match:

            reputation += 50

        risk = risk_engine.calculate(

            requests=features[0],

            failed_logins=features[1],

            anomaly=anomaly,

            reputation=reputation

        )

        level = (
            risk_engine.get_level(
                risk
            )
        )

        increment_attack()

        update_threat(
            level
        )

        # Save to Database
        save_attack_to_db(ip, attack_type, risk)

        if level == "CRITICAL" or risk >= 70:

            increment_block()
            save_block_to_db(ip)

        return {

            "ip": ip,

            "attack_type":
            attack_type,

            "risk":
            risk,

            "level":
            level,

            "anomaly":
            anomaly,

            "threat_feed":
            threat_match

        }


attack_service = AttackService()