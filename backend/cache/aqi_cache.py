
import time

# Structure: { "lat,lon": { "aqi": 85, "timestamp": 1234567890 } }
_cache = {}

CACHE_EXPIRY_SECONDS = 300  # 5 minutes

def get_cached_aqi(lat, lon):
    key = f"{round(float(lat), 3)},{round(float(lon), 3)}"
    
    if key in _cache:
        age = time.time() - _cache[key]["timestamp"]
        if age < CACHE_EXPIRY_SECONDS:
            return _cache[key]["aqi"] 
    
    return None  # cache miss

def set_cached_aqi(lat, lon, aqi):
    key = f"{round(float(lat), 3)},{round(float(lon), 3)}"
    _cache[key] = {
        "aqi": aqi,
        "timestamp": time.time()
    }