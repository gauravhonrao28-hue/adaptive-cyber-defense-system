ip_scores = {}

def increase_score(ip):

    ip_scores[ip] = (
        ip_scores.get(ip, 0) + 10
    )

def get_score(ip):

    return ip_scores.get(ip, 0)