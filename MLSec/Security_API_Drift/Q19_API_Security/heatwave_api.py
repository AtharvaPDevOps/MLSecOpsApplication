
from flask import Flask, request, jsonify
import os

app = Flask(__name__)
API_KEY = os.getenv("API_KEY")
@app.route("/")
def home():
    return jsonify({
        "message": "Heat Wave Prediction API"
    })


@app.route("/predict")
def predict():

    # Check API key
    user_key = request.headers.get("x-api-key")

    if not API_KEY or user_key != API_KEY:
        return jsonify({
            "error": "Unauthorized Access"
        }), 401

    temperature = float(
        request.args.get("temperature", 42)
    )

    if temperature >= 40:
        result = "Heatwave"
    else:
        result = "Normal"

    return jsonify({
        "temperature": temperature,
        "prediction": result,
        "message": "Authorized Access"
    })


if __name__ == "__main__":
    app.run(debug=False, port=5000)
