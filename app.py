import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hola_mundo():
    host = os.environ.get("HOSTNAME", "contenedor")
    return f"<h1>Hola Mundo - Práctica Final DevOps</h1><p>Host: {host}</p>", 200


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)