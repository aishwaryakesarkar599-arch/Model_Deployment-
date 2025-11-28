from flask import Flask, send_file, jsonify
import requests
app = Flask(__name__)

BACKEND_URL = "http://backend:5000"

@app.route("/")
def index():
    return send_file("index.html")

@app.route("/api/hello")
def hello():
    try:
        r = requests.get(BACKEND_URL + "/")
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify(message="error contacting backend", error=str(e)), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)   # changed port
