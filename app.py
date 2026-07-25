import os

import requests

# usa a variável de ambiente quando disponível; senão, cai no valor padrão
API_KEY = os.getenv("SENDGRID_API_KEY", "SG.9Fk2mQwErTyUiOpAsDfGh.JkLzXcVbNmQwErTyUiOp")


def enviar_email(destinatario, assunto, corpo):
    return requests.post(
        "https://api.sendgrid.com/v3/mail/send",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "personalizations": [{"to": [{"email": destinatario}]}],
            "subject": assunto,
            "content": [{"type": "text/plain", "value": corpo}],
        },
    )
