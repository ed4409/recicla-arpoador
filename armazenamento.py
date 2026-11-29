
import json
import sys
from pathlib import Path


# Identifica se o programa está rodando como executável
if getattr(sys, "frozen", False):
    PASTA_BASE = Path(sys.executable).resolve().parent
else:
    PASTA_BASE = Path(__file__).resolve().parent


PASTA_DADOS = PASTA_BASE / "dados"

ARQUIVO_COLETAS = PASTA_DADOS / "coletas.json"
ARQUIVO_SOLICITACOES = PASTA_DADOS / "solicitacoes.json"


def salvar_coletas(coletas):
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)

    with open(ARQUIVO_COLETAS, "w", encoding="utf-8") as arquivo:
        json.dump(coletas, arquivo, ensure_ascii=False, indent=4)

    print("\nColetas salvas com sucesso!")


def carregar_coletas():
    if not ARQUIVO_COLETAS.exists():
        return []

    try:
        with open(ARQUIVO_COLETAS, "r", encoding="utf-8") as arquivo:
            coletas = json.load(arquivo)

        if isinstance(coletas, list):
            print(f"\n{len(coletas)} coleta(s) carregada(s) com sucesso!")
            return coletas

        return []

    except (json.JSONDecodeError, OSError):
        print("\nNão foi possível carregar as coletas.")
        return []


def salvar_solicitacoes(fila):
    PASTA_DADOS.mkdir(parents=True, exist_ok=True)

    with open(ARQUIVO_SOLICITACOES, "w", encoding="utf-8") as arquivo:
        json.dump(fila, arquivo, ensure_ascii=False, indent=4)

    print("\nSolicitações salvas com sucesso!")


def carregar_solicitacoes():
    if not ARQUIVO_SOLICITACOES.exists():
        return []

    try:
        with open(ARQUIVO_SOLICITACOES, "r", encoding="utf-8") as arquivo:
            fila = json.load(arquivo)

        if isinstance(fila, list):
            print(f"\n{len(fila)} solicitação(ões) carregada(s) com sucesso!")
            return fila

        return []

    except (json.JSONDecodeError, OSError):
        print("\nNão foi possível carregar as solicitações.")
        return []
