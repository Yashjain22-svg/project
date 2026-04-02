from urllib import response

import requests
from flask import request, jsonify
from services.heatmap_service import generate_city_grid
from services.route_service import calculate_route_aqi
from flask import Flask, jsonify, request
from flask_cors import CORS
from services.aqi_service import get_aqi_by_coordinates
from flask import request

WAQI_TOKEN = "1b4dc1779880f94812c3ffc77870ba107e733c06"


app = Flask(__name__)
CORS(app)

@app.route("/route-aqi", methods=["POST"])
def route_aqi():

    data = request.json
    route_points = data["route"]

    sampled_points = route_points[::10]

    aqi_values = []

    for point in sampled_points:

        lon = point[0]
        lat = point[1]

        url = f"https://api.waqi.info/feed/geo:{lat};{lon}/?token={WAQI_TOKEN}"
    response = requests.get(url).json()

    if response["status"] == "ok":
        aqi_values.append(response["data"]["aqi"])
    else:
        aqi_values.append(100)

    if len(aqi_values) == 0:
        return jsonify({"average_aqi": None})

    avg_aqi = sum(aqi_values) / len(aqi_values)

    return jsonify({
        "average_aqi": round(avg_aqi, 2),
        "samples": len(aqi_values)
    })

@app.route('/')
def home():
    return jsonify({
        "message": "AQI Safe Navigation Backend is Running "
    })

@app.route('/get-aqi')
def get_aqi():
    lat = request.args.get('lat')
    lon = request.args.get('lon')

    if not lat or not lon:
        return jsonify({"error": "Latitude and Longitude required"}), 400

    result = get_aqi_by_coordinates(lat, lon)
    return jsonify(result)

@app.route('/get-route-aqi', methods=['POST'])
def get_route_aqi():
    data = request.get_json()

    if not data or "coordinates" not in data:
        return jsonify({"error": "Coordinates required"}), 400

    result = calculate_route_aqi(data["coordinates"])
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
