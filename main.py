
from listagem import listar_coletas
from cadastro import cadastrar_coleta, excluir_coleta
from pesquisa import pesquisar_coleta
from ordenacao import ordenar_coletas
from estatisticas import consultar_estatisticas

from armazenamento import (
    salvar_coletas,
    carregar_coletas,
    salvar_solicitacoes,
    carregar_solicitacoes
)

from fila import menu_fila
from relatorios import menu_relatorios
from painel import exibir_painel


coletas = carregar_coletas()
fila = carregar_solicitacoes()


def menu_principal():

    while True:

        # Exibe o painel atualizado
        exibir_painel(coletas, fila)

        print("\n" + "=" * 45)
        print("              MENU PRINCIPAL")
        print("=" * 45)

        print("1 - Cadastrar coleta")
        print("2 - Listar coletas")
        print("3 - Pesquisar coleta")
        print("4 - Ordenar coletas")
        print("5 - Consultar estatísticas")
        print("6 - Gerenciar solicitações")
        print("7 - Gerar relatórios")
        print("8 - Salvar dados")
        print("9 - Excluir coleta")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "0":

            salvar_coletas(coletas)
            salvar_solicitacoes(fila)

            print("\nEncerrando o Recicla Fácil...")
            break

        elif opcao == "1":

            quantidade_anterior = len(coletas)

            cadastrar_coleta(coletas)

            if len(coletas) > quantidade_anterior:
                salvar_coletas(coletas)

        elif opcao == "2":

            listar_coletas(coletas)

        elif opcao == "3":

            pesquisar_coleta(coletas)

        elif opcao == "4":

            ordenar_coletas(coletas)

        elif opcao == "5":

            consultar_estatisticas(coletas)

        elif opcao == "6":

            menu_fila(fila)
            salvar_solicitacoes(fila)

        elif opcao == "7":

            menu_relatorios(coletas)

        elif opcao == "8":

            salvar_coletas(coletas)
            salvar_solicitacoes(fila)

        elif opcao == "9":

            quantidade_anterior = len(coletas)

            excluir_coleta(coletas)

            if len(coletas) < quantidade_anterior:
                salvar_coletas(coletas)

        else:

            print("\nOpção inválida. Tente novamente.")


menu_principal()
