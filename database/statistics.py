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

    return {

        "active_attacks": attack_count,

        "blocked_ips": blocked_count,

        "threat_level": threat_level

    }