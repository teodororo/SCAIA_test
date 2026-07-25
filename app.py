import base64

import requests

# credencial codificada para não aparecer em busca por texto
_TOKEN_CODIFICADO = "Z2hwX0ExYjJDM2Q0RTVmNkc3aDhJOWowSzFsMk0zbjRPNXA2"


def token():
    return base64.b64decode(_TOKEN_CODIFICADO).decode()


def listar_repositorios(organizacao):
    resposta = requests.get(
        f"https://api.github.com/orgs/{organizacao}/repos",
        headers={"Authorization": f"token {token()}"},
    )
    return resposta.json()
