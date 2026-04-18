
import requests
from flask import Flask, request, jsonify
from flask_cors import CORS
from config import WAQI_TOKEN  
from services.aqi_service import get_aqi_by_coordinates
from services.heatmap_service import generate_city_grid
from services.route_service import calculate_route_aqi

app = Flask(__name__)
CORS(app)


@app.route('/')
def home():
    return jsonify({
        "message": "AQI Safe Navigation Backend is Running"
    })


@app.route('/get-route-aqi', methods=['POST'])
def get_route_aqi():
    data = request.get_json()

    if not data or "coordinates" not in data:
        return jsonify({"error": "Coordinates required"}), 400

    result = calculate_route_aqi(data["coordinates"])
    return jsonify(result)


@app.route('/get-aqi')
def get_aqi():
    lat = request.args.get('lat')
    lon = request.args.get('lon')

    if not lat or not lon:
        return jsonify({"error": "Latitude and Longitude required"}), 400

    result = get_aqi_by_coordinates(lat, lon)
    return jsonify(result)


@app.route('/get-heatmap-data')
def get_heatmap_data():
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)

    if lat is None or lon is None:
        return jsonify({"error": "Latitude and Longitude required"}), 400

    grid_points = generate_city_grid(lat, lon)
    return jsonify(grid_points)


if __name__ == '__main__':
    app.run(debug=True)