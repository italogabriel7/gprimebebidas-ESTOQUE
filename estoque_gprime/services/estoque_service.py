# Serviço de negócio que orquestra as operações de estoque
from models.produto import Produto
from models.movimentacao import Movimentacao, TipoMovimentacao
from utils.validadores import (
    validar_texto_obrigatorio,
    validar_numero_positivo,
    validar_numero_nao_negativo,
)


class EstoqueService:
    def __init__(self, produto_repo, movimentacao_repo):
        # Recebe os módulos de repositório por injeção de dependência
        self.produto_repo = produto_repo
        self.movimentacao_repo = movimentacao_repo

    def cadastrar_produto(self, nome: str, categoria: str, preco_custo: float,
                          preco_venda: float, quantidade_inicial: int,
                          estoque_minimo: int) -> Produto:
        # Valida todos os campos antes de criar o produto (RN01, RN02)
        validar_texto_obrigatorio(nome, "nome")
        validar_texto_obrigatorio(categoria, "categoria")
        validar_numero_positivo(preco_custo, "preço de custo")
        validar_numero_positivo(preco_venda, "preço de venda")
        validar_numero_nao_negativo(quantidade_inicial, "quantidade inicial")
        validar_numero_nao_negativo(estoque_minimo, "estoque mínimo")

        produtos = self.produto_repo.carregar()
        novo_id = self.produto_repo.proximo_id(produtos)

        produto = Produto(
            id=novo_id,
            nome=nome.strip(),
            categoria=categoria.strip(),
            preco_custo=float(preco_custo),
            preco_venda=float(preco_venda),
            quantidade_estoque=int(quantidade_inicial),
            estoque_minimo=int(estoque_minimo),
        )
        produtos.append(produto)
        self.produto_repo.salvar(produtos)
        return produto

    def listar_produtos(self) -> list:
        return self.produto_repo.carregar()

    def buscar_produto_por_id(self, id: int):
        # Retorna o produto com o ID informado ou None se não encontrado
        produtos = self.produto_repo.carregar()
        for produto in produtos:
            if produto.id == id:
                return produto
        return None

    def editar_produto(self, id: int, **campos) -> Produto:
        # Atualiza apenas os campos informados e revalida as regras de negócio
        produtos = self.produto_repo.carregar()
        produto = next((p for p in produtos if p.id == id), None)
        if produto is None:
            raise ValueError(f"Produto com ID {id} não encontrado.")

        if "nome" in campos:
            validar_texto_obrigatorio(campos["nome"], "nome")
            produto.nome = campos["nome"].strip()
        if "categoria" in campos:
            validar_texto_obrigatorio(campos["categoria"], "categoria")
            produto.categoria = campos["categoria"].strip()
        if "preco_custo" in campos:
            validar_numero_positivo(campos["preco_custo"], "preço de custo")
            produto.preco_custo = float(campos["preco_custo"])
        if "preco_venda" in campos:
            validar_numero_positivo(campos["preco_venda"], "preço de venda")
            produto.preco_venda = float(campos["preco_venda"])
        if "quantidade_estoque" in campos:
            validar_numero_nao_negativo(campos["quantidade_estoque"], "quantidade em estoque")
            produto.quantidade_estoque = int(campos["quantidade_estoque"])
        if "estoque_minimo" in campos:
            validar_numero_nao_negativo(campos["estoque_minimo"], "estoque mínimo")
            produto.estoque_minimo = int(campos["estoque_minimo"])

        self.produto_repo.salvar(produtos)
        return produto

    def registrar_entrada(self, produto_id: int, quantidade: int) -> Movimentacao:
        # Soma a quantidade ao estoque e registra a movimentação (RN05)
        validar_numero_positivo(quantidade, "quantidade")

        produtos = self.produto_repo.carregar()
        produto = next((p for p in produtos if p.id == produto_id), None)
        if produto is None:
            raise ValueError(f"Produto com ID {produto_id} não encontrado.")

        produto.quantidade_estoque += int(quantidade)
        self.produto_repo.salvar(produtos)

        movimentacoes = self.movimentacao_repo.carregar()
        novo_id = self.movimentacao_repo.proximo_id(movimentacoes)
        movimentacao = Movimentacao(
            id=novo_id,
            produto_id=produto_id,
            tipo=TipoMovimentacao.ENTRADA,
            quantidade=int(quantidade),
        )
        movimentacoes.append(movimentacao)
        self.movimentacao_repo.salvar(movimentacoes)
        return movimentacao

    def registrar_saida(self, produto_id: int, quantidade: int) -> Movimentacao:
        # Subtrai do estoque somente se houver saldo suficiente (RN03, RN05)
        validar_numero_positivo(quantidade, "quantidade")

        produtos = self.produto_repo.carregar()
        produto = next((p for p in produtos if p.id == produto_id), None)
        if produto is None:
            raise ValueError(f"Produto com ID {produto_id} não encontrado.")

        if int(quantidade) > produto.quantidade_estoque:
            raise ValueError(
                f"Estoque insuficiente. Disponível: {produto.quantidade_estoque}, "
                f"solicitado: {quantidade}."
            )

        produto.quantidade_estoque -= int(quantidade)
        self.produto_repo.salvar(produtos)

        movimentacoes = self.movimentacao_repo.carregar()
        novo_id = self.movimentacao_repo.proximo_id(movimentacoes)
        movimentacao = Movimentacao(
            id=novo_id,
            produto_id=produto_id,
            tipo=TipoMovimentacao.SAIDA,
            quantidade=int(quantidade),
        )
        movimentacoes.append(movimentacao)
        self.movimentacao_repo.salvar(movimentacoes)
        return movimentacao

    def gerar_relatorio(self) -> dict:
        # Gera relatório com alertas, mais vendidos e valor total do estoque
        produtos = self.produto_repo.carregar()
        movimentacoes = self.movimentacao_repo.carregar()

        # Produtos em alerta (RN04)
        produtos_em_alerta = [p for p in produtos if p.em_alerta()]

        # Ranking dos 5 mais vendidos por total de saídas (RN07)
        totais_vendidos: dict[int, int] = {}
        for mov in movimentacoes:
            if mov.tipo == TipoMovimentacao.SAIDA:
                totais_vendidos[mov.produto_id] = (
                    totais_vendidos.get(mov.produto_id, 0) + mov.quantidade
                )

        mapa_produtos = {p.id: p for p in produtos}
        mais_vendidos = sorted(
            [
                (mapa_produtos[pid], total)
                for pid, total in totais_vendidos.items()
                if pid in mapa_produtos
            ],
            key=lambda item: item[1],
            reverse=True,
        )[:5]

        # Valor total do estoque (RN06)
        valor_total_estoque = sum(
            p.quantidade_estoque * p.preco_custo for p in produtos
        )

        return {
            "produtos_em_alerta": produtos_em_alerta,
            "mais_vendidos": mais_vendidos,
            "valor_total_estoque": valor_total_estoque,
        }
