
def consultar_estatisticas(coletas):

    print("\n===== ESTATÍSTICAS DAS COLETAS =====")

    if not coletas:
        print("Nenhuma coleta cadastrada.")
        return

    quantidade = len(coletas)

    peso_total = sum(coleta["peso"] for coleta in coletas)

    peso_medio = peso_total / quantidade

    maior_coleta = max(coletas, key=lambda x: x["peso"])
    menor_coleta = min(coletas, key=lambda x: x["peso"])

    print(f"\nTotal de coletas: {quantidade}")
    print(f"Peso total: {peso_total:.2f} kg")
    print(f"Peso médio: {peso_medio:.2f} kg")

    print("\nMaior coleta:")
    print(f"Material: {maior_coleta['material']}")
    print(f"Peso: {maior_coleta['peso']} kg")

    print("\nMenor coleta:")
    print(f"Material: {menor_coleta['material']}")
    print(f"Peso: {menor_coleta['peso']} kg")

    # Agrupamento por material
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

    print("\n===== RESUMO POR MATERIAL =====")

    for material, dados in materiais.items():

        media = dados["peso_total"] / dados["quantidade"]

        print(f"\nMaterial: {material}")
        print(f"Quantidade de coletas: {dados['quantidade']}")
        print(f"Peso total: {dados['peso_total']:.2f} kg")
        print(f"Peso médio: {media:.2f} kg")

    print("\nEstatísticas calculadas com sucesso!")
