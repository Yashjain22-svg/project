from services.aqi_service import get_aqi_by_coordinates

def generate_city_grid(center_lat, center_lon, step=0.02, grid_size=3):
    """
    Generates a square grid of coordinates around a city center.
    step ~ 0.02 ≈ ~2 km (approx)
    grid_size=3 → 7x7 grid (49 points)
    """
    points = []

    for i in range(-grid_size, grid_size + 1):
        for j in range(-grid_size, grid_size + 1):
            lat = center_lat + (i * step)
            lon = center_lon + (j * step)

            result = get_aqi_by_coordinates(lat, lon)

            if "aqi" in result:
                points.append({
                    "lat": lat,
                    "lon": lon,
                    "aqi": result["aqi"]
                })

    return points