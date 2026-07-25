import os

from flask import Flask, request

app = Flask(__name__)


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    os.system("ping -c 1 " + host + " > /tmp/ping.log")
    with open("/tmp/ping.log", encoding="utf-8") as log:
        return log.read()
