
def busca_sequencial(coletas, codigo):

    for coleta in coletas:
        if coleta["codigo"] == codigo:
            return coleta

    return None


def busca_binaria(coletas, codigo):

    inicio = 0
    fim = len(coletas) - 1

    while inicio <= fim:

        meio = (inicio + fim) // 2

        codigo_atual = coletas[meio]["codigo"]

        if codigo_atual == codigo:
            return coletas[meio]

        elif codigo_atual < codigo:
            inicio = meio + 1

        else:
            fim = meio - 1

    return None


def pesquisar_coleta(coletas):

    print("\n===== PESQUISAR COLETA =====")
    print("1 - Busca sequencial")
    print("2 - Busca binária")

    opcao = input("\nEscolha o tipo de pesquisa: ")

    try:
        codigo = int(input("Informe o código da coleta: "))
    except ValueError:
        print("Digite um código válido!")
        return

    if opcao == "1":

        resultado = busca_sequencial(coletas, codigo)

    elif opcao == "2":

        # A busca binária exige registros ordenados pelo código.
        coletas_ordenadas = sorted(coletas, key=lambda x: x["codigo"])

        resultado = busca_binaria(coletas_ordenadas, codigo)

    else:
        print("Opção inválida!")
        return

    if resultado:
        print("\nColeta encontrada!")
        print(f"Código: {resultado['codigo']}")
        print(f"Material: {resultado['material']}")
        print(f"Peso: {resultado['peso']} kg")
        print(f"Data: {resultado['data']}")
        print(f"Responsável: {resultado['responsavel']}")

    else:
        print("\nColeta não encontrada!")
