from services.aqi_service import get_aqi_by_coordinates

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

    return {
        "average_aqi": round(avg_aqi, 2),
        "points_sampled": len(aqi_values),
        "health_category": categorize_aqi(avg_aqi)
    }


def categorize_aqi(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 200:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 300:
        return "Unhealthy"
    else:
        return "Hazardous"