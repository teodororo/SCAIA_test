import shutil

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/arquivar")
def arquivar():
    identificador = request.args.get("id", "")
    if not identificador.isalnum():
        return jsonify({"erro": "identificador inválido"}), 400
    pacote = shutil.make_archive(
        base_name=f"/srv/pacotes/{identificador}",
        format="gztar",
        root_dir=f"/srv/dados/{identificador}",
    )
    return jsonify({"pacote": pacote})
