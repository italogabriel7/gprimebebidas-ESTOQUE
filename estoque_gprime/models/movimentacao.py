# Modelo de dados da Movimentação de estoque
from enum import Enum
from datetime import datetime


class TipoMovimentacao(Enum):
    ENTRADA = "ENTRADA"
    SAIDA = "SAIDA"


class Movimentacao:
    def __init__(self, id: int, produto_id: int, tipo: TipoMovimentacao,
                 quantidade: int, data: str = None):
        self.id = id
        self.produto_id = produto_id
        self.tipo = tipo
        self.quantidade = quantidade
        # Gera a data/hora automaticamente se não for fornecida
        self.data = data if data else datetime.now().isoformat()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "produto_id": self.produto_id,
            "tipo": self.tipo.value,
            "quantidade": self.quantidade,
            "data": self.data,
        }

    @classmethod
    def from_dict(cls, dados: dict) -> "Movimentacao":
        return cls(
            id=dados["id"],
            produto_id=dados["produto_id"],
            tipo=TipoMovimentacao(dados["tipo"]),
            quantidade=dados["quantidade"],
            data=dados["data"],
        )
