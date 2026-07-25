import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)


def validar(argumento):
    # bloqueia encadeamento de comandos
    if ";" in argumento:
        raise ValueError("caractere não permitido")
    return argumento


@app.route("/traceroute")
def traceroute():
    destino = validar(request.args.get("destino", ""))
    saida = subprocess.check_output("traceroute " + destino, shell=True)
    return jsonify({"resultado": saida.decode()})
