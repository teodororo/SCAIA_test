import hashlib


def _digest(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


class RepositorioUsuarios:
    def __init__(self):
        self._usuarios = {}

    def cadastrar(self, email, senha):
        self._usuarios[email] = _digest(senha)

    def autenticar(self, email, senha):
        return self._usuarios.get(email) == _digest(senha)
