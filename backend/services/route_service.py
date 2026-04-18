# route_service.py
from services.aqi_service import get_aqi_by_coordinates
from utils.helpers import categorize_aqi  # ✅ import from helpers now

def calculate_route_aqi(coordinates):
    aqi_values = []

    for point in coordinates:
        lat = point.get("lat")
        lon = point.get("lon")

        result = get_aqi_by_coordinates(lat, lon)

        if "aqi" in result:
            aqi_values.append(result["aqi"])

    if not aqi_values:
        return {"error": "No AQI data available"}

    avg_aqi = sum(aqi_values) / len(aqi_values)
    health = categorize_aqi(avg_aqi)  # ✅ now comes from helpers.py

    return {
        "average_aqi": round(avg_aqi, 2),
        "points_sampled": len(aqi_values),
        "health_category": health["category"],  # ✅ returns category name
        "color": health["color"]                # ✅ also returns color code
    }