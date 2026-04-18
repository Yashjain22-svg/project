// map.js
let map;

function initMap() {
    map = L.map('map').setView([20.5937, 78.9629], 5); 
    
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);
}

initMap();

function drawRoute(coords) {
    const latlngs = coords.map(c => [c[1], c[0]]);

    L.polyline(latlngs, {
        color: "blue",
        weight: 5
    }).addTo(map);
}