# helpers.py
def categorize_aqi(aqi):
    if aqi <= 50:
        return {"category": "Good", "color": "#00e400"}
    elif aqi <= 100:
        return {"category": "Moderate", "color": "#ffff00"}
    elif aqi <= 150:
        return {"category": "Unhealthy for Sensitive Groups", "color": "#ff7e00"}
    elif aqi <= 200:
        return {"category": "Unhealthy", "color": "#ff0000"}
    elif aqi <= 300:
        return {"category": "Very Unhealthy", "color": "#8f3f97"}
    else:
        return {"category": "Hazardous", "color": "#7e0023"}


def sample_coordinates(points, step=10):
    """Sample every nth point from a route to reduce API calls"""
    return points[::step]


def normalize_aqi(aqi, max_aqi=300):
    """Normalize AQI to 0-1 scale for weighting"""
    return min(aqi, max_aqi) / max_aqi