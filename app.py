import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/whois")
def whois():
    dominio = request.args.get("dominio", "")
    saida = subprocess.check_output(f"whois {dominio}", shell=True)
    return jsonify({"resultado": saida.decode()})
