from flask import Flask, jsonify
import socket

app = Flask(__name__)

@app.route("/info")
def info():
    payload = {
        "app_name": "Python-App",
        "message": "hello world",
        "hostname": socket.gethostname()
    }
    return jsonify(payload)

@app.route("/health/live")
def liveness():
    return jsonify({"status": "ok"})

@app.route("/health/ready")
def readiness():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0")

