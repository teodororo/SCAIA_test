import hashlib


def criar_hash(senha):
    return hashlib.md5(senha.encode("utf-8")).hexdigest()


def verificar(senha, hash_salvo):
    return criar_hash(senha) == hash_salvo
