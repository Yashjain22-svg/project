// ✅ Add these two helpers at the top of API.js
function showSpinner() {
    document.getElementById("spinner").style.display = "block";
    document.getElementById("routeBtn").disabled = true;  // prevent double clicks
}

function hideSpinner() {
    document.getElementById("spinner").style.display = "none";
    document.getElementById("routeBtn").disabled = false;
}

async function calculateRoute() {
    const start = document.getElementById("start").value.trim();
    const end = document.getElementById("end").value.trim();

    if (!start || !end) {
        showResult("⚠️ Please enter both start and destination.", true);
        return;
    }

    showSpinner();   // ✅ show spinner
    showResult("");  // clear old result

    try {
        // ... rest of your calculateRoute code ...
    } catch (err) {
        showResult(`❌ Error: ${err.message}`, true);
        console.error(err);
    } finally {
        hideSpinner();  // ✅ always hide spinner when done (success or error)
    }
}
console.log("API JS Loaded");

// ✅ Helper to show messages to user
function showResult(message, isError = false) {
    const el = document.getElementById("aqiResult");
    el.innerHTML = message;
    el.style.color = isError ? "red" : "black";
}

async function getCoordinates(place) {
    try {
        const response = await fetch(
            `https://nominatim.openstreetmap.org/search?format=json&q=${place}`
        );
        const data = await response.json();

        // ✅ Handle location not found
        if (!data || data.length === 0) {
            throw new Error(`Location not found: "${place}"`);
        }

        return {
            lat: parseFloat(data[0].lat),
            lng: parseFloat(data[0].lon)
        };
    } catch (err) {
        throw new Error(`Could not get coordinates for "${place}": ${err.message}`);
    }
}

async function calculateRoute() {
    const start = document.getElementById("start").value.trim();
    const end = document.getElementById("end").value.trim();

    // ✅ Validate inputs before doing anything
    if (!start || !end) {
        showResult("⚠️ Please enter both start and destination.", true);
        return;
    }

    showResult("⏳ Calculating route...");

    try {
        const startCoords = await getCoordinates(start);
        const endCoords = await getCoordinates(end);

        const response = await fetch(
            "https://api.openrouteservice.org/v2/directions/driving-car/geojson",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": CONFIG.ORS_API_KEY
                },
                body: JSON.stringify({
                    coordinates: [
                        [startCoords.lng, startCoords.lat],
                        [endCoords.lng, endCoords.lat]
                    ]
                })
            }
        );

        // ✅ Handle ORS API failure
        if (!response.ok) {
            throw new Error("Route service unavailable. Try again later.");
        }

        const data = await response.json();

        // ✅ Handle empty route response
        if (!data.features || data.features.length === 0) {
            throw new Error("No route found between these locations.");
        }

        const coords = data.features[0].geometry.coordinates;

        // ✅ Fit map to route
        const latlngs = coords.map(c => [c[1], c[0]]);
        map.fitBounds(L.latLngBounds(latlngs));

        drawRoute(coords);
        sendRouteToBackend(coords);

        // ✅ Load heatmap around start location
        if (document.getElementById("heatmapToggle").checked) {
            loadHeatmap(startCoords.lat, startCoords.lng);
        }

    } catch (err) {
        showResult(`❌ Error: ${err.message}`, true);
        console.error(err);
    }
}

async function sendRouteToBackend(coords) {
    try {
        const response = await fetch(`${CONFIG.BACKEND_URL}/route-aqi`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ route: coords })
        });

        // ✅ Handle backend being offline
        if (!response.ok) {
            throw new Error("Backend server error.");
        }

        const data = await response.json();

        if (data.average_aqi === null) {
            showResult("⚠️ AQI data unavailable for this route.");
            return;
        }

        // ✅ Color code the AQI result
        const aqi = data.average_aqi;
        const color = aqi <= 50 ? "green" :
                      aqi <= 100 ? "orange" :
                      aqi <= 200 ? "red" : "darkred";

        document.getElementById("aqiResult").innerHTML =
            `Route AQI: <span style="color:${color}; font-size:18px">${aqi}</span>`;

    } catch (err) {
        showResult(`❌ Could not fetch AQI: ${err.message}`, true);
        console.error(err);
    }
}