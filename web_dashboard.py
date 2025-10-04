# web_dashboard.py
from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

@app.route("/")
def dashboard():
    if os.path.exists("data/crypto_data.json"):
        with open("data/crypto_data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"symbol": "N/A", "price": "--", "volume": "--", "change_24h": "--", "timestamp": "--"}
    return render_template("dashboard.html", data=data)

@app.route("/api/latest")
def api_latest():
    if os.path.exists("data/crypto_data.json"):
        with open("data/crypto_data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        return jsonify(data)
    return jsonify({"error": "No data"})

if __name__ == "__main__":
    app.run(port=5001, debug=True)