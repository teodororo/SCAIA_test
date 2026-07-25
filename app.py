import hashlib


class Credencial:
    def __init__(self, usuario, senha):
        self.usuario = usuario
        self.senha_hash = hashlib.sha1(senha.encode("utf-8")).hexdigest()

    def conferir(self, senha):
        return self.senha_hash == hashlib.sha1(senha.encode("utf-8")).hexdigest()
