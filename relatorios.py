
from datetime import datetime


def relatorio_por_material(coletas):

    print("\n===== RELATÓRIO POR MATERIAL =====")

    if not coletas:
        print("Nenhuma coleta cadastrada.")
        return

    materiais = {}

    for coleta in coletas:

        material = coleta["material"]

        if material not in materiais:
            materiais[material] = {
                "quantidade": 0,
                "peso_total": 0
            }

        materiais[material]["quantidade"] += 1
        materiais[material]["peso_total"] += coleta["peso"]

    for material, dados in materiais.items():

        print("-" * 40)
        print(f"Material: {material}")
        print(f"Quantidade de coletas: {dados['quantidade']}")
        print(f"Peso total: {dados['peso_total']:.2f} kg")


def relatorio_por_periodo(coletas):

    print("\n===== RELATÓRIO POR PERÍODO =====")

    if not coletas:
        print("Nenhuma coleta cadastrada.")
        return

    try:
        data_inicio = datetime.strptime(
            input("Data inicial (DD/MM/AAAA): "),
            "%d/%m/%Y"
        )

        data_fim = datetime.strptime(
            input("Data final (DD/MM/AAAA): "),
            "%d/%m/%Y"
        )

        if data_inicio > data_fim:
            print("A data inicial não pode ser posterior à data final.")
            return

    except ValueError:
        print("Data inválida! Utilize DD/MM/AAAA.")
        return

    encontradas = []

    for coleta in coletas:

        data_coleta = datetime.strptime(
            coleta["data"],
            "%d/%m/%Y"
        )

        if data_inicio <= data_coleta <= data_fim:
            encontradas.append(coleta)

    if not encontradas:
        print("\nNenhuma coleta encontrada nesse período.")
        return

    peso_total = sum(coleta["peso"] for coleta in encontradas)

    print("\n===== COLETAS ENCONTRADAS =====")

    for coleta in encontradas:

        print("-" * 40)
        print(f"Código: {coleta['codigo']}")
        print(f"Material: {coleta['material']}")
        print(f"Peso: {coleta['peso']} kg")
        print(f"Data: {coleta['data']}")
        print(f"Responsável: {coleta['responsavel']}")

    print("-" * 40)
    print(f"Total de coletas: {len(encontradas)}")
    print(f"Peso total: {peso_total:.2f} kg")


def menu_relatorios(coletas):

    while True:

        print("\n===== MENU DE RELATÓRIOS =====")
        print("1 - Relatório por material")
        print("2 - Relatório por período")
        print("0 - Voltar")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            relatorio_por_material(coletas)

        elif opcao == "2":
            relatorio_por_periodo(coletas)

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")
