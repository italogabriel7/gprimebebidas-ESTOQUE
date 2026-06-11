# Funções de validação reutilizáveis em todo o sistema


def validar_texto_obrigatorio(valor: str, nome_campo: str) -> None:
    # Lança ValueError se o texto for vazio ou None
    if not valor or not str(valor).strip():
        raise ValueError(f"O campo '{nome_campo}' é obrigatório e não pode ser vazio.")


def validar_numero_positivo(valor, nome_campo: str) -> None:
    # Lança ValueError se o número for menor ou igual a zero
    if valor is None or float(valor) <= 0:
        raise ValueError(f"O campo '{nome_campo}' deve ser maior que zero.")


def validar_numero_nao_negativo(valor, nome_campo: str) -> None:
    # Lança ValueError se o número for negativo
    if valor is None or float(valor) < 0:
        raise ValueError(f"O campo '{nome_campo}' não pode ser negativo.")


def validar_opcao_menu(opcao: str, opcoes_validas: list) -> None:
    # Lança ValueError se a opção não estiver na lista de opções válidas
    if opcao not in opcoes_validas:
        raise ValueError(f"Opção inválida. Escolha entre: {', '.join(opcoes_validas)}.")
