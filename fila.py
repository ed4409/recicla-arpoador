
from armazenamento import salvar_solicitacoes


def adicionar_solicitacao(fila):

    print("\n===== NOVA SOLICITAÇÃO =====")

    materiais = {
        "1": "Plástico",
        "2": "Papel",
        "3": "Papelão",
        "4": "Vidro",
        "5": "Metal"
    }

    print("\nTipos de materiais:")

    for codigo, material in materiais.items():
        print(f"{codigo} - {material}")

    opcao = input("\nEscolha o material: ")

    if opcao not in materiais:
        print("Material inválido!")
        return

    responsavel = input("Nome do solicitante: ").strip()

    if not responsavel:
        print("O nome do solicitante é obrigatório!")
        return

    if fila:
        codigo = max(item["codigo"] for item in fila) + 1
    else:
        codigo = 1

    solicitacao = {
        "codigo": codigo,
        "material": materiais[opcao],
        "responsavel": responsavel
    }

    fila.append(solicitacao)

    salvar_solicitacoes(fila)

    print("\nSolicitação adicionada à fila!")
    print(f"Código: {solicitacao['codigo']}")


def listar_solicitacoes(fila):

    print("\n===== SOLICITAÇÕES PENDENTES =====")

    if not fila:
        print("Não existem solicitações pendentes.")
        return

    for solicitacao in fila:
        print("-" * 35)
        print(f"Código: {solicitacao['codigo']}")
        print(f"Material: {solicitacao['material']}")
        print(f"Solicitante: {solicitacao['responsavel']}")

    print("-" * 35)
    print(f"Total na fila: {len(fila)}")


def consultar_proxima_solicitacao(fila):

    print("\n===== PRÓXIMA SOLICITAÇÃO =====")

    if not fila:
        print("A fila está vazia!")
        return

    solicitacao = fila[0]

    print(f"Código: {solicitacao['codigo']}")
    print(f"Material: {solicitacao['material']}")
    print(f"Solicitante: {solicitacao['responsavel']}")


def atender_solicitacao(fila):

    print("\n===== ATENDER SOLICITAÇÃO =====")

    if not fila:
        print("Não existem solicitações para atender.")
        return

    solicitacao = fila.pop(0)

    salvar_solicitacoes(fila)

    print("\nSolicitação atendida com sucesso!")
    print(f"Código: {solicitacao['codigo']}")
    print(f"Material: {solicitacao['material']}")
    print(f"Solicitante: {solicitacao['responsavel']}")


def excluir_solicitacao(fila):

    print("\n===== EXCLUIR SOLICITAÇÃO =====")

    if not fila:
        print("Não existem solicitações para excluir.")
        return

    listar_solicitacoes(fila)

    try:
        codigo = int(input("\nDigite o código da solicitação: "))
    except ValueError:
        print("Digite um código válido!")
        return

    for solicitacao in fila:

        if solicitacao["codigo"] == codigo:

            print("\nSolicitação encontrada:")
            print(f"Material: {solicitacao['material']}")
            print(f"Solicitante: {solicitacao['responsavel']}")

            confirmar = input(
                "\nConfirma a exclusão? (s/n): "
            ).strip().lower()

            if confirmar == "s":
                fila.remove(solicitacao)
                salvar_solicitacoes(fila)
                print("\nSolicitação excluída com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("\nCódigo não encontrado!")


def menu_fila(fila):

    while True:

        print("\n===== GERENCIAR SOLICITAÇÕES =====")
        print("1 - Adicionar solicitação")
        print("2 - Listar solicitações")
        print("3 - Consultar próxima solicitação")
        print("4 - Atender solicitação")
        print("5 - Excluir solicitação")
        print("0 - Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            adicionar_solicitacao(fila)

        elif opcao == "2":
            listar_solicitacoes(fila)

        elif opcao == "3":
            consultar_proxima_solicitacao(fila)

        elif opcao == "4":
            atender_solicitacao(fila)

        elif opcao == "5":
            excluir_solicitacao(fila)

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
