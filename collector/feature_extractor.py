from collections import defaultdict
from threading import Lock

request_counter = defaultdict(int)

failed_login_counter = defaultdict(int)

lock = Lock()

def update_request(ip):

    with lock:

        request_counter[ip] += 1

def update_failed_login(ip):

    with lock:

        failed_login_counter[ip] += 1

def get_features(ip):

    with lock:

        requests = request_counter[ip]

        failed = failed_login_counter[ip]

    return [

        requests,

        failed

    ]

def reset_ip(ip):

    with lock:

        request_counter[ip] = 0

        failed_login_counter[ip] = 0