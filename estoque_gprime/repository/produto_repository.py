# Repositório responsável pela persistência dos produtos em JSON
import json
import os
from models.produto import Produto

CAMINHO_ARQUIVO = os.path.join(os.path.dirname(__file__), "..", "data", "produtos.json")


def carregar() -> list:
    # Lê o arquivo JSON e retorna lista de objetos Produto
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    return [Produto.from_dict(p) for p in dados]


def salvar(produtos: list) -> None:
    # Grava a lista de produtos no arquivo JSON
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump([p.to_dict() for p in produtos], arquivo, ensure_ascii=False, indent=2)


def proximo_id(produtos: list) -> int:
    # Retorna o próximo ID sequencial disponível
    if not produtos:
        return 1
    return max(p.id for p in produtos) + 1
