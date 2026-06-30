from scapy.all import sniff

from collector.feature_extractor import (
    update_request,
    get_features
)

from services.attack_service import (
    attack_service
)

from defense.response_engine import (
    respond
)

from database.attack_logger import (
    log_attack,
    log_error
)

from database.statistics import (
    increment_attack,
    update_threat
)


def packet_handler(packet):

    try:

        if not packet.haslayer("IP"):
            return

        src_ip = packet["IP"].src

        update_request(src_ip)

        features = get_features(src_ip)

        result = attack_service.evaluate(
            ip=src_ip,
            features=features
        )

        action = respond(
            src_ip,
            result["risk"]
        )

        log_attack(
            src_ip,
            result["risk"],
            action
        )

        # increment_attack() and update_threat()
        # are already called inside attack_service.evaluate()

        print(
            f"[ATTACK] "
            f"IP={src_ip} "
            f"RISK={result['risk']} "
            f"LEVEL={result['level']} "
            f"ACTION={action}"
        )

    except Exception as e:

        log_error(str(e))

        print(
            f"[ERROR] {e}"
        )


def start_capture():

    try:

        print("Packet Capture Started")

        sniff(
            prn=packet_handler,
            store=False
        )

    except PermissionError:

        print(
            "[WARNING] Root permission required"
        )

    except Exception as e:

        print(
            f"[ERROR] Packet Capture: {e}"
        )