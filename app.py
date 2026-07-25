import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)


def montar_filtro(campo, valor):
    return "SELECT id, titulo FROM chamados WHERE " + campo + " = '" + valor + "'"


@app.route("/chamados")
def listar_chamados():
    consulta = montar_filtro("status", request.args.get("status", "aberto"))
    con = sqlite3.connect("suporte.db")
    cur = con.cursor()
    cur.execute(consulta)
    dados = cur.fetchall()
    con.close()
    return jsonify(dados)
