from collector.packet_collector import start_capture

class CyberDefenseSystem:

    def start(self):

        print("=" * 50)
        print("Adaptive Cyber Defense Started")
        print("=" * 50)

        try:
            start_capture()

        except Exception as e:
            print(
                f"[WARNING] Packet Capture Disabled: {e}"
            )

if __name__ == "__main__":

    system = CyberDefenseSystem()

    system.start()