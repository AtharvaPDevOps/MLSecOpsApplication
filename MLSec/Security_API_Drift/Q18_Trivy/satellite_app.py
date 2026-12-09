
from flask import Flask, jsonify

app = Flask(__name__)

satellite_data = [
    {"id": 101, "voltage": 12.5, "temperature": 40},
    {"id": 102, "voltage": 10.2, "temperature": 65},
    {"id": 103, "voltage": 12.1, "temperature": 43},
    {"id": 104, "voltage": 9.8, "temperature": 70}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Satellite Monitoring Application Running"
    })

@app.route("/satellite")
def monitor():

    results = []

    for satellite in satellite_data:

        status = (
            "Anomaly"
            if satellite["voltage"] < 11
            or satellite["temperature"] > 60
            else "Normal"
        )

        results.append({
            **satellite,
            "status": status
        })

    return jsonify(results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
