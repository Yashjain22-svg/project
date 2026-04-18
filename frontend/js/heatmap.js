
let heatmapLayer = null;  

async function loadHeatmap(lat, lon) {
    const response = await fetch(`http://127.0.0.1:5000/get-heatmap-data?lat=${lat}&lon=${lon}`);
    const data = await response.json();

    if (!Array.isArray(data)) {
        console.error("Heatmap data is not an array");
        return;
    }

    const heatPoints = data.map(point => [
        point.lat,
        point.lon,
        point.aqi / 300
    ]);

    
    heatmapLayer = L.heatLayer(heatPoints, { radius: 25 }).addTo(map);
}


document.getElementById("heatmapToggle").addEventListener("change", function () {
    if (this.checked) {
        if (heatmapLayer) {
            map.addLayer(heatmapLayer);  
        }
    } else {
        if (heatmapLayer) {
            map.removeLayer(heatmapLayer); 
        }
    }
});