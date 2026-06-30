from database.db import SessionLocal
from database.models import Attack, BlockedIP

attack_count = 0
blocked_count = 0
threat_level = "LOW"

def increment_attack():
    global attack_count
    attack_count += 1

def increment_block():
    global blocked_count
    blocked_count += 1

def update_threat(level):
    global threat_level
    threat_level = level

def get_stats():
    db = SessionLocal()
    try:
        attacks = db.query(Attack).count()
        blocked = db.query(BlockedIP).count()
        
        # Determine threat level from latest attack risk score
        latest = db.query(Attack).order_by(Attack.id.desc()).first()
        if latest:
            score = latest.risk_score
            if score >= 90:
                level = "CRITICAL"
            elif score >= 70:
                level = "HIGH"
            elif score >= 50:
                level = "MEDIUM"
            else:
                level = "LOW"
        else:
            level = "LOW"

        return {
            "active_attacks": attacks,
            "blocked_ips": blocked,
            "threat_level": level
        }
    except Exception as e:
        print(f"[DB ERROR] get_stats failed: {e}")
        return {
            "active_attacks": 0,
            "blocked_ips": 0,
            "threat_level": "ERROR"
        }
    finally:
        db.close()