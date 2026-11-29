
def listar_coletas(coletas):

    print("\n===== LISTAGEM DE COLETAS =====")

    if not coletas:
        print("Nenhuma coleta cadastrada.")
        return

    for coleta in coletas:
        print("-" * 40)
        print(f"Código: {coleta['codigo']}")
        print(f"Material: {coleta['material']}")
        print(f"Peso: {coleta['peso']} kg")
        print(f"Data: {coleta['data']}")
        print(f"Responsável: {coleta['responsavel']}")

    print("-" * 40)
    print(f"Total de coletas: {len(coletas)}")
