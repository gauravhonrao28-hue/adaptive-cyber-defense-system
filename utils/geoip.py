import requests

class GeoIPTracker:

    @staticmethod
    def get_location(ip):

        try:

            response = requests.get(
                f"http://ip-api.com/json/{ip}",
                timeout=5
            )

            data = response.json()

            return {

                "ip": ip,
                "country": data.get("country"),
                "city": data.get("city"),
                "region": data.get("regionName"),
                "latitude": data.get("lat"),
                "longitude": data.get("lon"),
                "isp": data.get("isp")

            }

        except Exception as e:

            return {

                "ip": ip,
                "country": "Unknown",
                "city": "Unknown",
                "region": "Unknown",
                "latitude": None,
                "longitude": None,
                "isp": "Unknown",
                "error": str(e)

            }