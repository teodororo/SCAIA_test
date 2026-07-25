import base64
import pickle

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/sessao/restaurar", methods=["POST"])
def restaurar_sessao():
    estado = base64.b64decode(request.form["estado"])
    sessao = pickle.loads(estado)
    return jsonify({"usuario": sessao.get("usuario")})
