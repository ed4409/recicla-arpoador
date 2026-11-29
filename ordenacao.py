
def ordenar_coletas(coletas):

    if not coletas:
        return []

    # Criamos uma cópia para preservar a lista original
    coletas_ordenadas = coletas.copy()

    quantidade = len(coletas_ordenadas)

    # Algoritmo Bubble Sort
    for i in range(quantidade - 1):

        for j in range(quantidade - 1 - i):

            peso_atual = float(coletas_ordenadas[j]["peso"])
            proximo_peso = float(coletas_ordenadas[j + 1]["peso"])

            if peso_atual > proximo_peso:

                temporario = coletas_ordenadas[j]

                coletas_ordenadas[j] = coletas_ordenadas[j + 1]

                coletas_ordenadas[j + 1] = temporario

    return coletas_ordenadas
