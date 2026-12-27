from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/info")
def info():
    payload = {
        "app_name": "Python-App",
        "message": "hello world"
    }
    return jsonify(payload)

if __name__ == "__main__":
    app.run(host="0.0.0.0")

