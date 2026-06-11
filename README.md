# G Prime Bebidas — Sistema de Controle de Estoque

Sistema de gerenciamento de estoque via linha de comando, desenvolvido em Python puro para a G Prime Bebidas.

## Funcionalidades

- **Cadastro de produtos** com nome, categoria, preço de custo, preço de venda, quantidade inicial e estoque mínimo
- **Listagem de produtos** com indicador de alerta para itens abaixo do estoque mínimo
- **Registro de entradas e saídas** de estoque com histórico de movimentações
- **Edição de produtos** com preservação de campos não alterados
- **Relatório gerencial** com:
  - Produtos em alerta (estoque ≤ mínimo)
  - Top 5 produtos mais vendidos
  - Valor total do inventário (baseado no preço de custo)

## Tecnologias

- Python 3.10+
- Sem dependências externas — apenas biblioteca padrão (`json`, `os`, `datetime`, `enum`)
- Persistência em arquivos JSON

## Estrutura do Projeto

```
estoque_gprime/
├── main.py                        # Ponto de entrada
├── models/
│   ├── produto.py                 # Modelo de produto
│   └── movimentacao.py           # Modelo de movimentação (Entrada/Saída)
├── repository/
│   ├── produto_repository.py     # Leitura/escrita de produtos em JSON
│   └── movimentacao_repository.py
├── services/
│   └── estoque_service.py        # Regras de negócio e validações
├── views/
│   └── menu.py                   # Interface CLI
├── utils/
│   └── validadores.py            # Funções de validação de entrada
└── data/
    ├── produtos.json             # Dados persistidos de produtos
    └── movimentacoes.json        # Histórico de movimentações
```

## Como Executar

**Pré-requisito:** Python 3.10 ou superior instalado.

```bash
# Clone o repositório
git clone https://github.com/italogabriel7/gprimeestoque.git
cd gprimeestoque

# Execute o sistema
python main.py
```

Nenhuma instalação de pacotes é necessária.

## Regras de Negócio

| Regra | Descrição |
|-------|-----------|
| RN01/RN02 | Campos obrigatórios validados (nome, categoria, preços positivos) |
| RN03 | Impedimento de saída com saldo insuficiente |
| RN04 | Alerta automático para estoque abaixo do mínimo |
| RN05 | Rastreio de movimentações com timestamp ISO 8601 |
| RN06 | Valoração do inventário pelo preço de custo |
| RN07 | Ranking de produtos mais vendidos por quantidade |

## Licença

Uso interno — G Prime Bebidas.
