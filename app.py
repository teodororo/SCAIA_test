import hashlib

SALT = "minha_empresa_2024"


def criar_hash(senha):
    # salt aplicado antes do hash para dificultar rainbow tables
    return hashlib.md5((SALT + senha).encode("utf-8")).hexdigest()


def verificar(senha, hash_salvo):
    return criar_hash(senha) == hash_salvo
