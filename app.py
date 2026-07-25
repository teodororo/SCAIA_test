import json

from flask import Flask, jsonify, request

app = Flask(__name__)

CAMPOS_PERMITIDOS = {"usuario", "perfil"}
TAMANHO_MAXIMO = 16 * 1024


@app.route("/sessao", methods=["POST"])
def carregar_sessao():
    corpo = request.get_data(as_text=True)
    if len(corpo) > TAMANHO_MAXIMO:
        return jsonify({"erro": "corpo grande demais"}), 413
    try:
        dados = json.loads(corpo)
    except (ValueError, RecursionError):
        return jsonify({"erro": "json inválido"}), 400
    if not isinstance(dados, dict) or not CAMPOS_PERMITIDOS.issuperset(dados):
        return jsonify({"erro": "campos inválidos"}), 400
    return jsonify(dados)
