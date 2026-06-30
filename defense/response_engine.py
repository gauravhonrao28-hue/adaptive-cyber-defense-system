from defense.firewall import block_ip

def respond(

    ip,

    risk_score

):

    if risk_score >= 70:

        block_ip(ip)

        return "BLOCKED"

    elif risk_score >= 50:

        return "RATE_LIMIT"

    else:

        return "MONITOR"