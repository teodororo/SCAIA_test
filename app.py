import yaml
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/config", methods=["POST"])
def importar_config():
    conteudo = request.get_data(as_text=True)
    config = yaml.load(conteudo, Loader=yaml.Loader)
    return jsonify({"chaves": sorted(config)})
