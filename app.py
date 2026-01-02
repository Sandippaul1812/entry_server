from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = "data.json"

# Create data file if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

@app.route("/")
def home():
    return "Wedding QR Cloud Server Running"

@app.route("/add_guest", methods=["POST"])
def add_guest():
    data = request.json

    with open(DATA_FILE, "r") as f:
        guests = json.load(f)

    guests.append(data)

    with open(DATA_FILE, "w") as f:
        json.dump(guests, f, indent=2)

    return jsonify({"status": "success", "message": "Guest saved"})

@app.route("/guests", methods=["GET"])
def get_guests():
    with open(DATA_FILE, "r") as f:
        guests = json.load(f)

    return jsonify(guests)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)