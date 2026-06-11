# G Prime Bebidas — Sistema de Controle de Estoque

Sistema CLI de controle de estoque desenvolvido em Python 3.10+ para a G Prime Bebidas.  
Os dados são persistidos em arquivos JSON na pasta `data/`.

## Como executar

```bash
cd estoque_gprime
python main.py
```

> Não é necessário instalar dependências externas. O sistema usa apenas a biblioteca padrão do Python.

## Funcionalidades do menu

| Opção | Funcionalidade | Descrição |
|-------|---------------|-----------|
| 1 | Cadastrar produto | Registra um novo produto com nome, categoria, preços, quantidade inicial e estoque mínimo. |
| 2 | Listar produtos | Exibe todos os produtos cadastrados. Produtos com estoque ≤ mínimo aparecem com a marcação `[ALERTA]`. |
| 3 | Registrar entrada | Adiciona unidades ao estoque de um produto e grava a movimentação com data/hora automática. |
| 4 | Registrar saída | Retira unidades do estoque. Operação bloqueada se a quantidade solicitada superar o estoque disponível. |
| 5 | Editar produto | Atualiza qualquer campo do produto (campos deixados em branco mantêm o valor atual). |
| 6 | Relatório | Exibe: produtos em alerta de estoque, top 5 produtos mais vendidos e valor total do estoque em R$. |
| 0 | Sair | Encerra o programa. |

## Estrutura do projeto

```
estoque_gprime/
├── main.py                          # Ponto de entrada
├── models/
│   ├── produto.py                   # Modelo Produto
│   └── movimentacao.py              # Modelo Movimentacao + enum TipoMovimentacao
├── repository/
│   ├── produto_repository.py        # Persistência dos produtos em JSON
│   └── movimentacao_repository.py   # Persistência das movimentações em JSON
├── services/
│   └── estoque_service.py           # Regras de negócio
├── utils/
│   └── validadores.py               # Funções de validação de entrada
├── views/
│   └── menu.py                      # Interface de linha de comando
└── data/
    ├── produtos.json                 # Dados persistidos dos produtos
    └── movimentacoes.json            # Dados persistidos das movimentações
```
