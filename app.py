import os

from flask import Flask, request, send_file

app = Flask(__name__)
BASE_RELATORIOS = "/srv/relatorios"


def resolver_caminho(identificador):
    return os.path.join(BASE_RELATORIOS, identificador + ".pdf")


@app.route("/relatorio")
def baixar_relatorio():
    identificador = request.args.get("id", "")
    return send_file(resolver_caminho(identificador))
