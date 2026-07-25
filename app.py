import yaml
from flask import Flask, jsonify, request

app = Flask(__name__)

TAMANHO_MAXIMO = 64 * 1024


@app.route("/config", methods=["POST"])
def importar_config():
    conteudo = request.get_data(as_text=True)
    if len(conteudo) > TAMANHO_MAXIMO:
        return jsonify({"erro": "configuração grande demais"}), 413
    try:
        config = yaml.safe_load(conteudo)
    except yaml.YAMLError:
        return jsonify({"erro": "yaml inválido"}), 400
    if not isinstance(config, dict):
        return jsonify({"erro": "esperado um mapeamento"}), 400
    return jsonify({"chaves": sorted(map(str, config))})
