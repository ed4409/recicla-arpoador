
from datetime import datetime


def cadastrar_coleta(coletas):

    print("\n===== CADASTRO DE COLETA =====")

    if coletas:
        codigo = max(
            coleta["codigo"] for coleta in coletas
        ) + 1
    else:
        codigo = 1

    print(f"Código da coleta: {codigo}")

    materiais = {
        "1": "Plástico",
        "2": "Papel",
        "3": "Papelão",
        "4": "Vidro",
        "5": "Metal"
    }

    print("\nTipos de materiais:")

    for opcao, material in materiais.items():
        print(f"{opcao} - {material}")

    opcao = input("\nEscolha o material: ")

    if opcao not in materiais:
        print("Material inválido!")
        return

    try:
        peso_digitado = input("Informe o peso em kg: ")
        peso = float(peso_digitado.replace(",", "."))

        if peso <= 0:
            print("O peso deve ser maior que zero!")
            return

    except ValueError:
        print("Informe um peso válido!")
        return

    responsavel = input("Nome do responsável: ").strip()

    if not responsavel:
        print("O responsável é obrigatório!")
        return

    if not any(letra.isalpha() for letra in responsavel):
        print("Informe um nome válido!")
        return

    coleta = {
        "codigo": codigo,
        "material": materiais[opcao],
        "peso": peso,
        "data": datetime.now().strftime("%d/%m/%Y"),
        "responsavel": responsavel
    }

    coletas.append(coleta)

    print("\nColeta cadastrada com sucesso!")
    print("-" * 35)
    print(f"Código: {coleta['codigo']}")
    print(f"Material: {coleta['material']}")
    print(f"Peso: {coleta['peso']} kg")
    print(f"Responsável: {coleta['responsavel']}")


def excluir_coleta(coletas):

    print("\n===== EXCLUIR COLETA =====")

    if not coletas:
        print("Não existem coletas cadastradas.")
        return

    for coleta in coletas:
        print("-" * 35)
        print(f"Código: {coleta['codigo']}")
        print(f"Material: {coleta['material']}")
        print(f"Peso: {coleta['peso']} kg")
        print(f"Responsável: {coleta['responsavel']}")

    try:
        codigo = int(input("\nDigite o código da coleta: "))
    except ValueError:
        print("Digite um código válido!")
        return

    for coleta in coletas:

        if coleta["codigo"] == codigo:

            print("\nColeta encontrada!")
            print(f"Material: {coleta['material']}")
            print(f"Peso: {coleta['peso']} kg")
            print(f"Responsável: {coleta['responsavel']}")

            confirmar = input(
                "\nConfirma a exclusão? (s/n): "
            ).strip().lower()

            if confirmar == "s":
                coletas.remove(coleta)
                print("\nColeta excluída com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("\nCódigo não encontrado!")
