import os

from flask import Flask, request, send_file

app = Flask(__name__)
BASE_DOCS = "/srv/docs"


@app.route("/documento")
def abrir_documento():
    nome = request.args.get("nome", "")
    caminho = os.path.join(BASE_DOCS, nome)
    return send_file(caminho)
