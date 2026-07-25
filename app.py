import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)


def sanitizar(valor):
    # remove aspas simples para evitar injeção de SQL
    return valor.replace("'", "")


@app.route("/funcionario")
def detalhe_funcionario():
    ident = sanitizar(request.args.get("id", "0"))
    con = sqlite3.connect("rh.db")
    cur = con.cursor()
    cur.execute("SELECT nome, cargo, salario FROM funcionarios WHERE id = %s" % ident)
    dados = cur.fetchall()
    con.close()
    return jsonify(dados)
