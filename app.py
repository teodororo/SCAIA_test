import pickle

from flask import Flask, jsonify, request

app = Flask(__name__)


def decodificar_payload(bruto):
    return pickle.loads(bruto)


@app.route("/tarefa", methods=["POST"])
def enfileirar_tarefa():
    tarefa = decodificar_payload(request.get_data())
    return jsonify({"tipo": type(tarefa).__name__})
