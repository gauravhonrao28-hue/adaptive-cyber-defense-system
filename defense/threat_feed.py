class ThreatFeed:

    def __init__(self):

        self.local_blacklist = {

            "185.220.101.1",

            "45.95.147.1",

            "103.28.52.1"

        }

    def is_malicious(
        self,
        ip
    ):

        return (
            ip in self.local_blacklist
        )

    def get_reputation_score(
        self,
        ip
    ):

        if ip in self.local_blacklist:

            return 100

        return 0


threat_feed = ThreatFeed()


def check_threat_feed(ip):

    return threat_feed.is_malicious(ip)