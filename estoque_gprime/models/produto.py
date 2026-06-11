# Modelo de dados do Produto


class Produto:
    def __init__(self, id: int, nome: str, categoria: str, preco_custo: float,
                 preco_venda: float, quantidade_estoque: int, estoque_minimo: int):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.preco_custo = preco_custo
        self.preco_venda = preco_venda
        self.quantidade_estoque = quantidade_estoque
        self.estoque_minimo = estoque_minimo

    def em_alerta(self) -> bool:
        # Retorna True quando o estoque está no limite mínimo ou abaixo
        return self.quantidade_estoque <= self.estoque_minimo

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "categoria": self.categoria,
            "preco_custo": self.preco_custo,
            "preco_venda": self.preco_venda,
            "quantidade_estoque": self.quantidade_estoque,
            "estoque_minimo": self.estoque_minimo,
        }

    @classmethod
    def from_dict(cls, dados: dict) -> "Produto":
        return cls(
            id=dados["id"],
            nome=dados["nome"],
            categoria=dados["categoria"],
            preco_custo=dados["preco_custo"],
            preco_venda=dados["preco_venda"],
            quantidade_estoque=dados["quantidade_estoque"],
            estoque_minimo=dados["estoque_minimo"],
        )
