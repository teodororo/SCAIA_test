import subprocess

from flask import Flask, jsonify, request

app = Flask(__name__)


def montar_comando(arquivo):
    return "gzip -c " + arquivo + " > /tmp/saida.gz"


@app.route("/compactar")
def compactar():
    comando = montar_comando(request.args.get("arquivo", ""))
    subprocess.run(comando, shell=True, check=True)
    return jsonify({"status": "ok"})
