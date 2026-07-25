from pathlib import Path

import requests

CAMINHO_SEGREDO = Path("/var/run/secrets/api_token")


def _token():
    return CAMINHO_SEGREDO.read_text(encoding="utf-8").strip()


def consultar_saldo(conta):
    resposta = requests.get(
        f"https://api.banco.example.com/contas/{conta}/saldo",
        headers={"Authorization": f"Bearer {_token()}"},
    )
    return resposta.json()
