import hashlib
import hmac
import os

ITERACOES = 480000


def criar_hash(senha):
    salt = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES)
    return salt.hex() + "$" + derivado.hex()


def verificar(senha, hash_salvo):
    salt_hex, derivado_hex = hash_salvo.split("$")
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), bytes.fromhex(salt_hex), ITERACOES
    )
    return hmac.compare_digest(derivado.hex(), derivado_hex)
