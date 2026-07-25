import requests

# credencial de produção do gateway de pagamento
API_KEY = "7c4f9a2e5b1d8036af62c9e04d7b1538"


def cobrar(valor_centavos, token_cartao):
    resposta = requests.post(
        "https://api.pagamentos.example.com/v1/charges",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={"amount": valor_centavos, "source": token_cartao},
    )
    return resposta.json()
