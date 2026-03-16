from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os

app = Flask(__name__, static_folder="frontend")
CORS(app)

POLICY_SERVICE_URL = "http://policy-service-svc:5002/create-policy"

# Serve index.html at root
@app.route("/")
def index():
    return app.send_static_file("index.html")

# Serve other static files (CSS/JS)
@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(app.static_folder, path)

# API endpoint
@app.route("/create-policy", methods=["POST", "OPTIONS"])
def create_policy():
    if request.method == "OPTIONS":
        return "", 200
    data = request.json
    try:
        resp = requests.post(POLICY_SERVICE_URL, json=data, timeout=5)
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({"error": "Policy service unavailable", "details": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)