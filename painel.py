
from datetime import datetime


# CORES DO SISTEMA
VERDE = "\033[92m"
VERDE_ESCURO = "\033[32m"
CIANO = "\033[96m"
BRANCO = "\033[97m"
CINZA = "\033[90m"
AMARELO = "\033[93m"
RESET = "\033[0m"
NEGRITO = "\033[1m"


def linha():
    print(f"{CINZA}{'━' * 58}{RESET}")


def exibir_painel(coletas, fila):

    total_coletas = len(coletas)

    peso_total = sum(
        coleta["peso"] for coleta in coletas
    )

    total_solicitacoes = len(fila)

    media = (
        peso_total / total_coletas
        if total_coletas > 0 else 0
    )

    materiais = {}

    for coleta in coletas:
        material = coleta["material"]

        materiais[material] = materiais.get(material, 0) + 1

    print("\033[2J\033[H", end="")

    linha()
    print(f"{VERDE}{NEGRITO}                 RECICLA FÁCIL{RESET}")
    print(f"{CIANO}              SISTEMA DE GESTÃO AMBIENTAL{RESET}")
    linha()

    agora = datetime.now().strftime("%d/%m/%Y - %H:%M")

    print(f"\n{CINZA}  PAINEL DE CONTROLE{RESET}")
    print(f"  {BRANCO}Bem-vindo ao sistema!{RESET}")
    print(f"  {CINZA}{agora}{RESET}")

    linha()

    print(f"\n{VERDE}{NEGRITO}  INDICADORES GERAIS{RESET}\n")

    print(f"  {CIANO}COLETAS CADASTRADAS{RESET}")
    print(f"  {NEGRITO}{BRANCO}{total_coletas}{RESET}")

    print(f"\n  {VERDE}PESO TOTAL RECICLADO{RESET}")
    print(f"  {NEGRITO}{BRANCO}{peso_total:.2f} kg{RESET}")

    print(f"\n  {AMARELO}SOLICITAÇÕES PENDENTES{RESET}")
    print(f"  {NEGRITO}{BRANCO}{total_solicitacoes}{RESET}")

    print(f"\n  {CIANO}MÉDIA POR COLETA{RESET}")
    print(f"  {NEGRITO}{BRANCO}{media:.2f} kg{RESET}")

    linha()

    print(f"\n{VERDE}{NEGRITO}  RECICLAGEM POR MATERIAL{RESET}\n")

    if materiais:

        for material, quantidade in materiais.items():

            percentual = (
                quantidade / total_coletas
            ) * 100

            tamanho_barra = round(percentual / 5)

            barra = "█" * tamanho_barra

            print(f"  {BRANCO}{material}{RESET}")
            print(
                f"  {VERDE}{barra}{RESET} "
                f"{percentual:.1f}% ({quantidade})"
            )
            print()

    else:
        print(f"  {CINZA}Nenhuma coleta cadastrada.{RESET}")

    linha()

    if materiais:
        mais_coletado = max(
            materiais,
            key=materiais.get
        )

        print(
            f"\n  {AMARELO}MATERIAL MAIS COLETADO: "
            f"{mais_coletado}{RESET}"
        )

    print(f"\n{VERDE}  RECICLA FÁCIL - Cuidando do futuro!{RESET}")
    linha()
