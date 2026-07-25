import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/produtos")
def listar_produtos():
    ordem = request.args.get("ordem", "nome")
    limite = request.args.get("limite", "20")
    con = sqlite3.connect("loja.db")
    cur = con.cursor()
    cur.execute(f"SELECT id, nome, preco FROM produtos ORDER BY {ordem} LIMIT {limite}")
    dados = cur.fetchall()
    con.close()
    return jsonify(dados)
