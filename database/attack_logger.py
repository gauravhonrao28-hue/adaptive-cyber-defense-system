import logging

logger = logging.getLogger(
    "cyber-defense"
)

logging.basicConfig(

    filename="logs/attacks.log",

    level=logging.INFO,

    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    )

)

def log_attack(

    ip,

    risk,

    action

):

    logger.info(

        f"IP={ip} "
        f"RISK={risk} "
        f"ACTION={action}"

    )

def log_error(message):

    logger.error(message)