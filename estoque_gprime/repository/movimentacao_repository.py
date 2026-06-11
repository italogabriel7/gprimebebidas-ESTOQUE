# Repositório responsável pela persistência das movimentações em JSON
import json
import os
from models.movimentacao import Movimentacao

CAMINHO_ARQUIVO = os.path.join(os.path.dirname(__file__), "..", "data", "movimentacoes.json")


def carregar() -> list:
    # Lê o arquivo JSON e retorna lista de objetos Movimentacao
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    return [Movimentacao.from_dict(m) for m in dados]


def salvar(movimentacoes: list) -> None:
    # Grava a lista de movimentações no arquivo JSON
    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump([m.to_dict() for m in movimentacoes], arquivo, ensure_ascii=False, indent=2)


def proximo_id(movimentacoes: list) -> int:
    # Retorna o próximo ID sequencial disponível
    if not movimentacoes:
        return 1
    return max(m.id for m in movimentacoes) + 1
