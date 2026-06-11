# Ponto de entrada do sistema — inicializa dependências e inicia o menu
import sys
import os

# Adiciona a pasta raiz do projeto ao path para permitir imports absolutos
sys.path.insert(0, os.path.dirname(__file__))

import repository.produto_repository as produto_repo
import repository.movimentacao_repository as movimentacao_repo
from services.estoque_service import EstoqueService
from views import menu


def main():
    service = EstoqueService(produto_repo, movimentacao_repo)
    menu.iniciar(service)


if __name__ == "__main__":
    main()
