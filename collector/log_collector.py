import re

FAILED_PATTERN = r"Failed password"

def parse_log(file_path):

    failed_count = {}

    with open(file_path, "r") as file:

        for line in file:

            if re.search(
                FAILED_PATTERN,
                line
            ):

                ip = line.split()[-4]

                failed_count[ip] = (
                    failed_count.get(ip, 0) + 1
                )

    return failed_count