console.log("API JS Loaded")
const ORS_API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImE0YzlmMmRiNjQzZjQ3YWI5OWQ2YmUzMjIxNDk1ZTc0IiwiaCI6Im11cm11cjY0In0=";

async function getCoordinates(place) {

    const response = await fetch(
        `https://nominatim.openstreetmap.org/search?format=json&q=${place}`
    );

    const data = await response.json();

    return {
        lat: parseFloat(data[0].lat),
        lng: parseFloat(data[0].lon)
    };
}

async function calculateRoute() {

    const start = document.getElementById("start").value;
    const end = document.getElementById("end").value;

    const startCoords = await getCoordinates(start);
    const endCoords = await getCoordinates(end);

    const response = await fetch(
        "https://api.openrouteservice.org/v2/directions/driving-car/geojson",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": ORS_API_KEY
            },
            body: JSON.stringify({
                coordinates: [
                    [startCoords.lng, startCoords.lat],
                    [endCoords.lng, endCoords.lat]
                ]
            })
        }
    );

    const data = await response.json();

    const coords = data.features[0].geometry.coordinates;

    drawRoute(coords);
    sendRouteToBackend(coords);  
}
async function sendRouteToBackend(coords) {

    const response = await fetch("http://127.0.0.1:5000/route-aqi", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            route: coords
        })

    });

    const data = await response.json();

    document.getElementById("aqiResult").innerHTML =
    "Route AQI : " + data.average_aqi;

}