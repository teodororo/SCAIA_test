import os

from flask import Flask, abort, request, send_file

app = Flask(__name__)
BASE_ANEXOS = os.path.realpath("/srv/anexos")


@app.route("/anexo")
def baixar_anexo():
    nome = os.path.basename(request.args.get("nome", ""))
    caminho = os.path.realpath(os.path.join(BASE_ANEXOS, nome))
    if os.path.commonpath([caminho, BASE_ANEXOS]) != BASE_ANEXOS:
        abort(404)
    if not os.path.isfile(caminho):
        abort(404)
    return send_file(caminho)
