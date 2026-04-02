let map;

function initMap() {

    map = L.map('map').setView([27.1767, 78.0081], 12);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {

        attribution: '&copy; OpenStreetMap contributors'

    }).addTo(map);

}

initMap();

setTimeout(() => {
    if (typeof loadHeatmap === "function") {
        loadHeatmap(27.1767, 78.0081);
    } else {
        console.error("loadHeatmap not found");
    }
}, 1000);;

function drawRoute(coords) {

    const latlngs = coords.map(c => [c[1], c[0]]);

    L.polyline(latlngs, {
        color: "blue",
        weight: 5
    }).addTo(map);

}