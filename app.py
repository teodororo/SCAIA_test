import os

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["STRIPE_API_KEY"]


def listar_cobrancas(limite=10):
    resposta = requests.get(
        "https://api.pagamentos.example.com/v1/charges",
        headers={"Authorization": f"Bearer {API_KEY}"},
        params={"limit": limite},
        timeout=10,
    )
    resposta.raise_for_status()
    return resposta.json()
