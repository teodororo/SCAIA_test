from flask import Flask, request

app = Flask(__name__)
BASE_TEMPLATES = "/var/www/templates"


@app.route("/preview")
def preview():
    template = request.args.get("template", "padrao.html")
    with open(BASE_TEMPLATES + "/" + template, "r", encoding="utf-8") as arquivo:
        return arquivo.read()
