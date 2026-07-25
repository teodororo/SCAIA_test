import base64
import pickle

from flask import Flask, jsonify, request

app = Flask(__name__)

CAMPOS_PERMITIDOS = {"usuario", "perfil", "expira_em"}


def validar(objeto):
    # só aceita dicionários com os campos esperados
    if not isinstance(objeto, dict):
        raise ValueError("formato inválido")
    if not set(objeto).issubset(CAMPOS_PERMITIDOS):
        raise ValueError("campo não permitido")
    return objeto


@app.route("/sessao", methods=["POST"])
def carregar_sessao():
    bruto = base64.b64decode(request.form["estado"])
    return jsonify(validar(pickle.loads(bruto)))
