import platform
import subprocess


class Firewall:

    def block(self, ip):

        system = platform.system()

        try:

            if system == "Linux":

                subprocess.run([
                    "sudo",
                    "iptables",
                    "-A",
                    "INPUT",
                    "-s",
                    ip,
                    "-j",
                    "DROP"
                ])

            elif system == "Windows":

                subprocess.run([
                    "netsh",
                    "advfirewall",
                    "firewall",
                    "add",
                    "rule",
                    f"name=Block_{ip}",
                    "dir=in",
                    "action=block",
                    f"remoteip={ip}"
                ])

            elif system == "Darwin":
                print(
                    f"[SIMULATED BLOCK] {ip}"
                )

            print(
                f"[BLOCKED] {ip}"
            )

        except Exception as e:

            print(
                f"[ERROR] Firewall: {e}"
            )


firewall = Firewall()


def block_ip(ip):
    firewall.block(ip)