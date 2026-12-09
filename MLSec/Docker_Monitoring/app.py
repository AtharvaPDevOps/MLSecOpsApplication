
from flask import Flask, jsonify

app = Flask(__name__)

# Small sample weather dataset
weather_data = [
    {"city": "Mumbai", "temperature": 38, "humidity": 45},
    {"city": "Pune", "temperature": 42, "humidity": 35},
    {"city": "Nashik", "temperature": 36, "humidity": 50}
]

# Small sample satellite telemetry dataset
satellite_data = [
    {"satellite_id": "SAT-101", "voltage": 12.5, "temperature": 40},
    {"satellite_id": "SAT-102", "voltage": 10.2, "temperature": 65},
    {"satellite_id": "SAT-103", "voltage": 12.1, "temperature": 43}
]


@app.route("/")
def home():
    return jsonify({
        "application": "Weather and Satellite Monitoring System",
        "message": "Docker container is running",
        "endpoints": ["/heatwave", "/satellite"]
    })


@app.route("/heatwave")
def heatwave():
    results = []

    for record in weather_data:
        status = "Heatwave" if record["temperature"] >= 40 else "Normal"

        results.append({
            **record,
            "status": status
        })

    return jsonify({
        "application": "Heat Wave Monitoring",
        "results": results
    })


@app.route("/satellite")
def satellite():
    results = []

    for record in satellite_data:
        status = (
            "Anomaly"
            if record["voltage"] < 11 or record["temperature"] > 60
            else "Normal"
        )

        results.append({
            **record,
            "status": status
        })

    return jsonify({
        "application": "Satellite Monitoring",
        "results": results
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)