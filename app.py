from flask import Flask, jsonify, request
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base

app = Flask(__name__)
Base = declarative_base()
engine = create_engine("sqlite:///loja.db")


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True)
    nome = Column(String)
    categoria = Column(String)


@app.route("/catalogo")
def catalogo():
    categoria = request.args.get("categoria", "geral")
    with Session(engine) as sessao:
        itens = sessao.query(Produto).filter(Produto.categoria == categoria).all()
        return jsonify([{"id": item.id, "nome": item.nome} for item in itens])
