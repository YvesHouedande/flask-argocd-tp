import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "dev")


@app.route("/")
def index():
    return jsonify(
        message="Bonjour depuis Flask v2 !",
        version=VERSION,
        pod=socket.gethostname(),
    )


@app.route("/healthz")
def healthz():
    return "ok"