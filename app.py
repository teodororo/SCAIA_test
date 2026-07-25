import os

from flask import Flask, request, send_file

app = Flask(__name__)
BASE_UPLOAD = "/srv/uploads"


def limpar(nome):
    # remove sequências de subida de diretório
    return nome.replace("../", "")


@app.route("/anexo")
def baixar_anexo():
    nome = limpar(request.args.get("nome", ""))
    return send_file(os.path.join(BASE_UPLOAD, nome))
