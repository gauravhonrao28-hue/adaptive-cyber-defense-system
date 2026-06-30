from utils.geoip import GeoIPTracker

location = GeoIPTracker.get_location("8.8.8.8")

print(location)