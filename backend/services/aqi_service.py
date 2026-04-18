# aqi_service.py
import requests
from config import WAQI_API_TOKEN, WAQI_BASE_URL
from cache.aqi_cache import get_cached_aqi, set_cached_aqi  # ✅ import cache

def get_aqi_by_coordinates(lat, lon):

    # ✅ Check cache first
    cached = get_cached_aqi(lat, lon)
    if cached is not None:
        return {
            "aqi": cached,
            "station": "cached",
            "latitude": lat,
            "longitude": lon
        }

    # Cache miss — fetch from API
    url = f"{WAQI_BASE_URL}{lat};{lon}/?token={WAQI_API_TOKEN}"
    response = requests.get(url)
    data = response.json()

    if data["status"] == "ok":
        aqi = data["data"]["aqi"]
        set_cached_aqi(lat, lon, aqi)  # ✅ save to cache
        return {
            "aqi": aqi,
            "station": data["data"]["city"]["name"],
            "latitude": lat,
            "longitude": lon
        }
    else:
        return {"error": "Unable to fetch AQI data"}