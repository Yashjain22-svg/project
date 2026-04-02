import requests
from config import WAQI_API_TOKEN, WAQI_BASE_URL

def get_aqi_by_coordinates(lat, lon):
    url = f"{WAQI_BASE_URL}{lat};{lon}/?token={WAQI_API_TOKEN}"
    
    response = requests.get(url)
    data = response.json()

    if data["status"] == "ok":
        return {
        "aqi": data["data"]["aqi"],
        "station": data["data"]["city"]["name"],
        "latitude": lat,
        "longitude": lon
            }   
    else:
        return {
            "error": "Unable to fetch AQI data"
        }