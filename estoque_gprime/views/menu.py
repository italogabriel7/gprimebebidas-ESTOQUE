# Interface de linha de comando — menu principal do sistema
from utils.validadores import validar_opcao_menu

OPCOES_VALIDAS = ["0", "1", "2", "3", "4", "5", "6"]

SEPARADOR = "=" * 55


def _ler_inteiro(mensagem: str) -> int:
    valor = input(mensagem).strip()
    if not valor.lstrip("-").isdigit():
        raise ValueError("Informe um número inteiro válido.")
    return int(valor)


def _ler_float(mensagem: str) -> float:
    valor = input(mensagem).strip().replace(",", ".")
    try:
        return float(valor)
    except ValueError:
        raise ValueError("Informe um número válido (ex: 12.50).")


def exibir_menu():
    print(f"\n{SEPARADOR}")
    print("   G PRIME BEBIDAS — Controle de Estoque")
    print(SEPARADOR)
    print("  1. Cadastrar produto")
    print("  2. Listar produtos")
    print("  3. Registrar entrada de estoque")
    print("  4. Registrar saída de estoque")
    print("  5. Editar produto")
    print("  6. Relatório")
    print("  0. Sair")
    print(SEPARADOR)


def _exibir_produto(produto) -> None:
    alerta = "  [ALERTA]" if produto.em_alerta() else ""
    print(
        f"  [{produto.id}] {produto.nome} | {produto.categoria} | "
        f"Estoque: {produto.quantidade_estoque} | "
        f"Mín: {produto.estoque_minimo} | "
        f"Custo: R$ {produto.preco_custo:.2f} | "
        f"Venda: R$ {produto.preco_venda:.2f}{alerta}"
    )


# ── Opção 1 ──────────────────────────────────────────────
def cadastrar_produto(service) -> None:
    print(f"\n--- Cadastrar Produto ---")
    nome = input("Nome: ").strip()
    categoria = input("Categoria: ").strip()
    preco_custo = _ler_float("Preço de custo (R$): ")
    preco_venda = _ler_float("Preço de venda (R$): ")
    quantidade_inicial = _ler_inteiro("Quantidade inicial em estoque: ")
    estoque_minimo = _ler_inteiro("Estoque mínimo para alerta: ")

    produto = service.cadastrar_produto(
        nome, categoria, preco_custo, preco_venda, quantidade_inicial, estoque_minimo
    )
    print(f"\nProduto '{produto.nome}' cadastrado com sucesso! ID: {produto.id}")


# ── Opção 2 ──────────────────────────────────────────────
def listar_produtos(service) -> None:
    print(f"\n--- Lista de Produtos ---")
    produtos = service.listar_produtos()
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    for produto in produtos:
        _exibir_produto(produto)


# ── Opção 3 ──────────────────────────────────────────────
def registrar_entrada(service) -> None:
    print(f"\n--- Registrar Entrada de Estoque ---")
    produto_id = _ler_inteiro("ID do produto: ")
    quantidade = _ler_inteiro("Quantidade a adicionar: ")
    mov = service.registrar_entrada(produto_id, quantidade)
    produto = service.buscar_produto_por_id(produto_id)
    print(
        f"\nEntrada registrada! Produto: {produto.nome} | "
        f"Qtd adicionada: {mov.quantidade} | "
        f"Novo estoque: {produto.quantidade_estoque}"
    )


# ── Opção 4 ──────────────────────────────────────────────
def registrar_saida(service) -> None:
    print(f"\n--- Registrar Saída de Estoque ---")
    produto_id = _ler_inteiro("ID do produto: ")
    quantidade = _ler_inteiro("Quantidade a retirar: ")
    mov = service.registrar_saida(produto_id, quantidade)
    produto = service.buscar_produto_por_id(produto_id)
    print(
        f"\nSaída registrada! Produto: {produto.nome} | "
        f"Qtd retirada: {mov.quantidade} | "
        f"Novo estoque: {produto.quantidade_estoque}"
    )


# ── Opção 5 ──────────────────────────────────────────────
def editar_produto(service) -> None:
    print(f"\n--- Editar Produto ---")
    produto_id = _ler_inteiro("ID do produto a editar: ")
    produto = service.buscar_produto_por_id(produto_id)
    if produto is None:
        print(f"Produto com ID {produto_id} não encontrado.")
        return

    print(f"Editando: {produto.nome} (deixe em branco para manter o valor atual)")
    campos = {}

    nome = input(f"Nome [{produto.nome}]: ").strip()
    if nome:
        campos["nome"] = nome

    categoria = input(f"Categoria [{produto.categoria}]: ").strip()
    if categoria:
        campos["categoria"] = categoria

    preco_custo_str = input(f"Preço de custo [{produto.preco_custo:.2f}]: ").strip().replace(",", ".")
    if preco_custo_str:
        try:
            campos["preco_custo"] = float(preco_custo_str)
        except ValueError:
            raise ValueError("Preço de custo inválido.")

    preco_venda_str = input(f"Preço de venda [{produto.preco_venda:.2f}]: ").strip().replace(",", ".")
    if preco_venda_str:
        try:
            campos["preco_venda"] = float(preco_venda_str)
        except ValueError:
            raise ValueError("Preço de venda inválido.")

    estoque_minimo_str = input(f"Estoque mínimo [{produto.estoque_minimo}]: ").strip()
    if estoque_minimo_str:
        if not estoque_minimo_str.lstrip("-").isdigit():
            raise ValueError("Estoque mínimo inválido.")
        campos["estoque_minimo"] = int(estoque_minimo_str)

    if not campos:
        print("Nenhuma alteração informada.")
        return

    service.editar_produto(produto_id, **campos)
    print(f"\nProduto atualizado com sucesso!")


# ── Opção 6 ──────────────────────────────────────────────
def exibir_relatorio(service) -> None:
    print(f"\n--- Relatório de Estoque ---")
    relatorio = service.gerar_relatorio()

    # Produtos em alerta
    print("\n>> Produtos em Alerta de Estoque:")
    if relatorio["produtos_em_alerta"]:
        for produto in relatorio["produtos_em_alerta"]:
            print(f"   [ALERTA] {produto.nome} | Estoque: {produto.quantidade_estoque} | Mín: {produto.estoque_minimo}")
    else:
        print("   Nenhum produto em alerta.")

    # Top 5 mais vendidos
    print("\n>> Top 5 Produtos Mais Vendidos:")
    if relatorio["mais_vendidos"]:
        for posicao, (produto, total) in enumerate(relatorio["mais_vendidos"], start=1):
            print(f"   {posicao}. {produto.nome} — {total} unidades vendidas")
    else:
        print("   Nenhuma venda registrada ainda.")

    # Valor total do estoque
    print(f"\n>> Valor Total do Estoque: R$ {relatorio['valor_total_estoque']:.2f}")


# ── Loop principal ────────────────────────────────────────
def iniciar(service) -> None:
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        try:
            validar_opcao_menu(opcao, OPCOES_VALIDAS)
        except ValueError as erro:
            print(f"\nErro: {erro}")
            continue

        try:
            if opcao == "1":
                cadastrar_produto(service)
            elif opcao == "2":
                listar_produtos(service)
            elif opcao == "3":
                registrar_entrada(service)
            elif opcao == "4":
                registrar_saida(service)
            elif opcao == "5":
                editar_produto(service)
            elif opcao == "6":
                exibir_relatorio(service)
            elif opcao == "0":
                print("\nEncerrando o sistema. Até logo!")
                break
        except ValueError as erro:
            print(f"\nErro: {erro}")
        except Exception as erro:
            print(f"\nOcorreu um erro inesperado: {erro}")
