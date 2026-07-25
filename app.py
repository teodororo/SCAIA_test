import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/pedidos")
def listar_pedidos():
    cliente = request.args.get("cliente", "")
    con = sqlite3.connect("loja.db")
    cur = con.cursor()
    cur.execute(
        "SELECT id, total, status FROM pedidos WHERE cliente = ? ORDER BY id DESC",
        (cliente,),
    )
    dados = cur.fetchall()
    con.close()
    return jsonify(dados)
