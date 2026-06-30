blacklist = set()

def blacklist_ip(ip):
    blacklist.add(ip)

def is_blacklisted(ip):
    return ip in blacklist