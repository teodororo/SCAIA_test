from flask import Flask, abort, request, send_file

app = Flask(__name__)

ARQUIVOS_PERMITIDOS = {
    "manual": "/srv/publicos/manual.pdf",
    "termos": "/srv/publicos/termos.pdf",
    "privacidade": "/srv/publicos/privacidade.pdf",
}


@app.route("/publico")
def baixar_publico():
    chave = request.args.get("doc", "")
    caminho = ARQUIVOS_PERMITIDOS.get(chave)
    if caminho is None:
        abort(404)
    return send_file(caminho)
