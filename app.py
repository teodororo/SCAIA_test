import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)

FORMATOS = {"png", "jpg", "webp"}


@app.route("/converter")
def converter():
    identificador = request.args.get("id", "")
    formato = request.args.get("formato", "")
    if not identificador.isalnum() or formato not in FORMATOS:
        return jsonify({"erro": "parâmetros inválidos"}), 400
    origem = f"/srv/entrada/{identificador}.png"
    destino = f"/srv/saida/{identificador}.{formato}"
    subprocess.run(["convert", origem, destino], check=True)
    return jsonify({"destino": destino})
