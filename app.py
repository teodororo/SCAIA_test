import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/usuarios")
def buscar_usuario():
    email = request.args.get("email", "")
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    cur.execute("SELECT id, nome FROM usuarios WHERE email = '" + email + "'")
    linhas = cur.fetchall()
    con.close()
    return jsonify(linhas)
