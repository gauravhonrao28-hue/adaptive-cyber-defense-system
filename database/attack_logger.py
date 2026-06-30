import logging
from datetime import datetime
from database.db import SessionLocal
from database.models import Attack, BlockedIP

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

def save_attack_to_db(ip, attack_type, risk_score):
    db = SessionLocal()
    try:
        db_attack = Attack(
            ip_address=ip,
            attack_type=attack_type,
            risk_score=risk_score,
            created_at=datetime.utcnow()
        )
        db.add(db_attack)
        db.commit()
    except Exception as e:
        logger.error(f"DB Error save_attack: {e}")
    finally:
        db.close()

def save_block_to_db(ip):
    db = SessionLocal()
    try:
        # Check if already blocked to avoid duplicates
        exists = db.query(BlockedIP).filter(BlockedIP.ip_address == ip).first()
        if not exists:
            db_block = BlockedIP(
                ip_address=ip,
                blocked_at=datetime.utcnow()
            )
            db.add(db_block)
            db.commit()
    except Exception as e:
        logger.error(f"DB Error save_block: {e}")
    finally:
        db.close()