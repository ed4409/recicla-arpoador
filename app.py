
import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

from armazenamento import (
    carregar_coletas,
    carregar_solicitacoes,
    salvar_coletas,
    salvar_solicitacoes
)
from ordenacao import ordenar_coletas


FUNDO = "#10251E"
SIDEBAR = "#153629"
CARD = "#1B3A2E"
VERDE = "#62D99A"
BRANCO = "#FFFFFF"
CINZA = "#A7DCC0"


class ReciclaFacil:

    def __init__(self, janela):

        self.janela = janela
        self.janela.title("Recicla Arpoador | Gestão Ambiental")
        self.janela.geometry("1100x700")
        self.janela.minsize(900, 600)
        self.janela.configure(bg=FUNDO)

        self.coletas = carregar_coletas()
        self.fila = carregar_solicitacoes()

        self.criar_interface()

    def criar_interface(self):

        self.sidebar = tk.Frame(
            self.janela, bg=SIDEBAR, width=230
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="♻ RECICLA\nARPOADOR",
            font=("Segoe UI", 23, "bold"),
            fg=VERDE,
            bg=SIDEBAR,
            justify="left"
        ).pack(anchor="w", padx=22, pady=30)

        tk.Label(
            self.sidebar,
            text="GESTÃO AMBIENTAL",
            font=("Segoe UI", 9, "bold"),
            fg=CINZA,
            bg=SIDEBAR
        ).pack(anchor="w", padx=22, pady=(0, 25))

        opcoes = [
            "Visão geral",
            "Cadastrar coleta",
            "Listar coletas",
            "Pesquisar coleta",
            "Ordenar coletas",
            "Solicitações",
            "Estatísticas",
            "Relatórios",
            "Excluir coleta"
        ]

        for opcao in opcoes:

            tk.Button(
                self.sidebar,
                text="   " + opcao,
                font=("Segoe UI", 10),
                fg=BRANCO,
                bg=SIDEBAR,
                activebackground=CARD,
                activeforeground=VERDE,
                relief="flat",
                anchor="w",
                padx=12,
                pady=11,
                cursor="hand2",
                command=lambda nome=opcao: self.abrir_opcao(nome)
            ).pack(fill="x", padx=10, pady=2)

        tk.Label(
            self.sidebar,
            text="Versão 1.0",
            font=("Segoe UI", 9),
            fg=CINZA,
            bg=SIDEBAR
        ).pack(side="bottom", pady=20)

        self.conteudo = tk.Frame(
            self.janela, bg=FUNDO
        )
        self.conteudo.pack(
            side="right",
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        self.montar_dashboard()

    def limpar_conteudo(self):

        for widget in self.conteudo.winfo_children():
            widget.destroy()

    def montar_dashboard(self):

        self.limpar_conteudo()

        self.coletas = carregar_coletas()
        self.fila = carregar_solicitacoes()

        tk.Label(
            self.conteudo,
            text="Visão geral",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Bem-vindo ao Recicla Arpoador!",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 25))

        peso_total = sum(
            float(item["peso"]) for item in self.coletas
        )

        total = len(self.coletas)

        media = peso_total / total if total else 0

        indicadores = tk.Frame(
            self.conteudo, bg=FUNDO
        )
        indicadores.pack(fill="x")

        self.criar_cartao(
            indicadores, "COLETAS CADASTRADAS", str(total)
        )

        self.criar_cartao(
            indicadores, "PESO RECICLADO", f"{peso_total:.2f} kg"
        )

        self.criar_cartao(
            indicadores, "SOLICITAÇÕES PENDENTES", str(len(self.fila))
        )

        self.criar_cartao(
            indicadores, "MÉDIA POR COLETA", f"{media:.2f} kg"
        )

        tk.Label(
            self.conteudo,
            text="Reciclagem por material",
            font=("Segoe UI", 17, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w", pady=(35, 15))

        materiais = {}

        for coleta in self.coletas:
            nome = coleta["material"]
            materiais[nome] = materiais.get(nome, 0) + 1

        if materiais:

            for nome, quantidade in materiais.items():

                percentual = quantidade / total * 100

                linha = tk.Frame(
                    self.conteudo, bg=CARD
                )
                linha.pack(fill="x", pady=5)

                tk.Label(
                    linha,
                    text=f"{nome}  |  {quantidade} coleta(s)",
                    font=("Segoe UI", 10, "bold"),
                    fg=BRANCO,
                    bg=CARD
                ).pack(side="left", padx=12, pady=10)

                tk.Label(
                    linha,
                    text=f"{percentual:.1f}%",
                    font=("Segoe UI", 10, "bold"),
                    fg=VERDE,
                    bg=CARD
                ).pack(side="right", padx=12)

        else:

            tk.Label(
                self.conteudo,
                text="Nenhuma coleta cadastrada.",
                fg=CINZA,
                bg=FUNDO
            ).pack(anchor="w")

    def criar_cartao(self, pai, titulo, valor):

        cartao = tk.Frame(
            pai, bg=CARD, padx=12, pady=18
        )
        cartao.pack(
            side="left", fill="both", expand=True, padx=5
        )

        tk.Label(
            cartao,
            text=titulo,
            font=("Segoe UI", 9, "bold"),
            fg=CINZA,
            bg=CARD,
            wraplength=170
        ).pack(anchor="w")

        tk.Label(
            cartao,
            text=valor,
            font=("Segoe UI", 21, "bold"),
            fg=VERDE,
            bg=CARD
        ).pack(anchor="w", pady=(12, 0))

    def tela_cadastro(self):

        self.limpar_conteudo()

        tk.Label(
            self.conteudo,
            text="Cadastrar coleta",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Preencha os dados da nova coleta.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 25))

        formulario = tk.Frame(
            self.conteudo,
            bg=CARD,
            padx=30,
            pady=30
        )
        formulario.pack(fill="x", anchor="n")

        tk.Label(
            formulario,
            text="Material reciclável",
            font=("Segoe UI", 11, "bold"),
            fg=BRANCO,
            bg=CARD
        ).pack(anchor="w")

        self.material_var = tk.StringVar(value="Plástico")

        materiais = [
            "Plástico",
            "Papel",
            "Papelão",
            "Vidro",
            "Metal"
        ]

        seletor = ttk.Combobox(
            formulario,
            textvariable=self.material_var,
            values=materiais,
            state="readonly",
            font=("Segoe UI", 11)
        )
        seletor.pack(fill="x", pady=(8, 20), ipady=5)

        tk.Label(
            formulario,
            text="Peso em quilogramas (kg)",
            font=("Segoe UI", 11, "bold"),
            fg=BRANCO,
            bg=CARD
        ).pack(anchor="w")

        self.peso_var = tk.StringVar()

        tk.Entry(
            formulario,
            textvariable=self.peso_var,
            font=("Segoe UI", 12),
            bg="#FFFFFF",
            fg="#222222",
            relief="flat"
        ).pack(fill="x", pady=(8, 20), ipady=8)

        tk.Label(
            formulario,
            text="Nome do responsável",
            font=("Segoe UI", 11, "bold"),
            fg=BRANCO,
            bg=CARD
        ).pack(anchor="w")

        self.responsavel_var = tk.StringVar()

        tk.Entry(
            formulario,
            textvariable=self.responsavel_var,
            font=("Segoe UI", 12),
            bg="#FFFFFF",
            fg="#222222",
            relief="flat"
        ).pack(fill="x", pady=(8, 25), ipady=8)

        botoes = tk.Frame(
            formulario, bg=CARD
        )
        botoes.pack(fill="x")

        tk.Button(
            botoes,
            text="CADASTRAR COLETA",
            command=self.salvar_nova_coleta,
            font=("Segoe UI", 10, "bold"),
            bg=VERDE,
            fg=FUNDO,
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2"
        ).pack(side="left")

        tk.Button(
            botoes,
            text="LIMPAR CAMPOS",
            command=self.limpar_campos,
            font=("Segoe UI", 10, "bold"),
            bg=SIDEBAR,
            fg=BRANCO,
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2"
        ).pack(side="left", padx=12)

    def limpar_campos(self):

        self.material_var.set("Plástico")
        self.peso_var.set("")
        self.responsavel_var.set("")

    def salvar_nova_coleta(self):

        material = self.material_var.get()

        try:
            peso = float(
                self.peso_var.get().strip().replace(",", ".")
            )

            if peso <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Atenção",
                "Informe um peso válido e maior que zero."
            )
            return

        responsavel = self.responsavel_var.get().strip()

        if not responsavel or not any(
            letra.isalpha() for letra in responsavel
        ):
            messagebox.showerror(
                "Atenção",
                "Informe um nome válido para o responsável."
            )
            return

        codigo = max(
            (int(item["codigo"]) for item in self.coletas),
            default=0
        ) + 1

        nova_coleta = {
            "codigo": codigo,
            "material": material,
            "peso": peso,
            "data": datetime.now().strftime("%d/%m/%Y"),
            "responsavel": responsavel
        }

        self.coletas.append(nova_coleta)
        salvar_coletas(self.coletas)

        messagebox.showinfo(
            "Sucesso",
            f"Coleta cadastrada!\nCódigo: {codigo}"
        )

        self.limpar_campos()
        self.montar_dashboard()

    def aplicar_marca_dagua(self):

        # Marca-d'agua discreta no fundo da area principal.
        # Fica atras dos demais componentes para nao atrapalhar a leitura.
        marca = tk.Label(
            self.conteudo,
            text="♻\nRECICLA ARPOADOR",
            font=("Segoe UI", 30, "bold"),
            fg="#1B382D",
            bg=FUNDO,
            justify="center"
        )
        marca.place(relx=0.55, rely=0.58, anchor="center")
        marca.lower()

    def tela_listagem(self):

        self.limpar_conteudo()
        self.coletas = carregar_coletas()
        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Coletas cadastradas",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Consulte os materiais recicláveis registrados no sistema.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 20))

    
        # Campo de pesquisa
        tk.Label(
            self.conteudo,
            text="Pesquisar por código, material ou responsável:",
            font=("Segoe UI", 10, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 5))

        self.pesquisa_var = tk.StringVar()

        campo_pesquisa = tk.Entry(
            self.conteudo,
            textvariable=self.pesquisa_var,
            font=("Segoe UI", 11),
            bg="#FFFFFF",
            fg="#222222",
            relief="flat"
        )
        campo_pesquisa.pack(fill="x", pady=(0, 15), ipady=8)

        tabela_frame = tk.Frame(
            self.conteudo, bg=CARD, padx=12, pady=12
        )
        tabela_frame.pack(fill="both", expand=True)

        # Estilo visual da tabela para combinar com a identidade do sistema.
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Recicla.Treeview",
            background=CARD,
            foreground=BRANCO,
            fieldbackground=CARD,
            font=("Segoe UI", 10),
            rowheight=34,
            borderwidth=0
        )
        estilo.configure(
            "Recicla.Treeview.Heading",
            background=SIDEBAR,
            foreground=VERDE,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padding=(8, 12)
        )
        estilo.map(
            "Recicla.Treeview",
            background=[("selected", VERDE)],
            foreground=[("selected", FUNDO)]
        )
        estilo.map(
            "Recicla.Treeview.Heading",
            background=[("active", CARD)]
        )

        colunas = ("codigo", "material", "peso", "responsavel", "data")

        tabela = ttk.Treeview(
            tabela_frame,
            columns=colunas,
            show="headings",
            style="Recicla.Treeview"
        )

        # Função para filtrar as coletas
        def filtrar_coletas(event=None):

            termo = self.pesquisa_var.get().strip().casefold()

            for item in tabela.get_children():
                tabela.delete(item)

            for indice, coleta in enumerate(self.coletas):

                codigo = str(coleta.get("codigo", ""))
                material = str(coleta.get("material", ""))
                responsavel = str(coleta.get("responsavel", ""))

                if (
                    termo in codigo.casefold()
                    or termo in material.casefold()
                    or termo in responsavel.casefold()
                ):
                    faixa = "linha_par" if indice % 2 == 0 else "linha_impar"

                    tabela.insert(
                        "",
                        "end",
                        values=(
                            coleta.get("codigo", ""),
                            coleta.get("material", ""),
                            coleta.get("peso", ""),
                            coleta.get("responsavel", ""),
                            coleta.get("data", "")
                        ),
                        tags=(faixa,)
                    )

        campo_pesquisa.bind("<KeyRelease>", filtrar_coletas)
        filtrar_coletas()

        tabela.heading("codigo", text="Código")
        tabela.heading("material", text="Material")
        tabela.heading("peso", text="Peso (kg)")
        tabela.heading("responsavel", text="Responsável")
        tabela.heading("data", text="Data")

        tabela.column("codigo", width=80, anchor="center")
        tabela.column("material", width=150, anchor="center")
        tabela.column("peso", width=120, anchor="center")
        tabela.column("responsavel", width=200, anchor="center")
        tabela.column("data", width=140, anchor="center")

        tabela.tag_configure("linha_par", background=CARD)
        tabela.tag_configure("linha_impar", background="#244A3A")

        barra = ttk.Scrollbar(
            tabela_frame,
            orient="vertical",
            command=tabela.yview
        )
        tabela.configure(yscrollcommand=barra.set)

        tabela.pack(side="left", fill="both", expand=True, padx=(15, 0), pady=15)
        barra.pack(side="right", fill="y", padx=(0, 15), pady=15)

        if not self.coletas:
            tk.Label(
                self.conteudo,
                text="Nenhuma coleta cadastrada.",
                font=("Segoe UI", 11),
                fg=CINZA,
                bg=FUNDO
            ).pack(anchor="w", pady=15)

    
    def tela_ordenacao(self):
        self.limpar_conteudo()

        self.coletas = carregar_coletas()
        coletas_ordenadas = ordenar_coletas(self.coletas)

        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Ordenação de Coletas",
            font=("Segoe UI", 22, "bold"),
            fg=VERDE,
            bg=FUNDO
        ).pack(anchor="w", pady=(10, 5))

        tk.Label(
            self.conteudo,
            text="Consulte as coletas organizadas pelo menor para o maior peso.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(0, 20))

        if not coletas_ordenadas:
            tk.Label(
                self.conteudo,
                text="Nenhuma coleta cadastrada.",
                font=("Segoe UI", 12),
                fg=BRANCO,
                bg=FUNDO
            ).pack(anchor="w", pady=15)
            return

        tabela_frame = tk.Frame(
            self.conteudo,
            bg=FUNDO
        )
        tabela_frame.pack(fill="both", expand=True)

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Recicla.Treeview",
            background=CARD,
            foreground=BRANCO,
            fieldbackground=CARD,
            font=("Segoe UI", 10),
            rowheight=34,
            borderwidth=0
        )

        estilo.configure(
            "Recicla.Treeview.Heading",
            background=SIDEBAR,
            foreground=VERDE,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )

        estilo.map(
            "Recicla.Treeview",
            background=[("selected", VERDE)],
            foreground=[("selected", FUNDO)]
        )

        colunas = (
            "codigo",
            "material",
            "peso",
            "responsavel",
            "data"
        )

        tabela = ttk.Treeview(
            tabela_frame,
            columns=colunas,
            show="headings",
            style="Recicla.Treeview"
        )

        tabela.heading("codigo", text="Código")
        tabela.heading("material", text="Material")
        tabela.heading("peso", text="Peso (kg)")
        tabela.heading("responsavel", text="Responsável")
        tabela.heading("data", text="Data")

        tabela.column("codigo", width=80, anchor="center")
        tabela.column("material", width=150, anchor="center")
        tabela.column("peso", width=100, anchor="center")
        tabela.column("responsavel", width=180, anchor="center")
        tabela.column("data", width=120, anchor="center")

        tabela.tag_configure(
            "linha_par",
            background=CARD,
            foreground=BRANCO
        )

        tabela.tag_configure(
            "linha_impar",
            background="#245344",
            foreground=BRANCO
        )

        for indice, coleta in enumerate(coletas_ordenadas):

            faixa = "linha_par" if indice % 2 == 0 else "linha_impar"

            tabela.insert(
                "",
                "end",
                values=(
                    coleta.get("codigo", ""),
                    coleta.get("material", ""),
                    coleta.get("peso", ""),
                    coleta.get("responsavel", ""),
                    coleta.get("data", "")
                ),
                tags=(faixa,)
            )

        barra = ttk.Scrollbar(
            tabela_frame,
            orient="vertical",
            command=tabela.yview
        )

        tabela.configure(yscrollcommand=barra.set)

        tabela.pack(
            side="left",
            fill="both",
            expand=True
        )

        barra.pack(
            side="right",
            fill="y"
        )





    def tela_solicitacoes(self):
        self.limpar_conteudo()

        self.fila = carregar_solicitacoes()

        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Solicitações de Coleta",
            font=("Segoe UI", 22, "bold"),
            fg=VERDE,
            bg=FUNDO
        ).pack(anchor="w", pady=(10, 5))

        tk.Label(
            self.conteudo,
            text="Gerencie as solicitações de materiais recicláveis.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(0, 15))

        botoes = tk.Frame(self.conteudo, bg=FUNDO)
        botoes.pack(fill="x", pady=(0, 15))

        tk.Button(
            botoes,
            text="+ Nova solicitação",
            command=self.abrir_cadastro_solicitacao,
            bg=VERDE,
            fg=FUNDO,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            botoes,
            text="Atender próxima",
            command=self.atender_proxima_solicitacao,
            bg=SIDEBAR,
            fg=BRANCO,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=15,
            pady=8
        ).pack(side="left")

        tk.Label(
            self.conteudo,
            text=f"Solicitações pendentes: {len(self.fila)}",
            font=("Segoe UI", 11, "bold"),
            fg=VERDE,
            bg=FUNDO
        ).pack(anchor="w", pady=(0, 10))

        
        tabela_frame = tk.Frame(
            self.conteudo,
            bg=FUNDO
        )
        tabela_frame.pack(fill="both", expand=True)

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Recicla.Treeview",
            background=CARD,
            foreground=BRANCO,
            fieldbackground=CARD,
            font=("Segoe UI", 10),
            rowheight=34,
            borderwidth=0
        )

        estilo.configure(
            "Recicla.Treeview.Heading",
            background=SIDEBAR,
            foreground=VERDE,
            font=("Segoe UI", 10, "bold"),
            relief="flat"
        )

        colunas = ("codigo", "material", "responsavel")

        self.tabela_solicitacoes = ttk.Treeview(
            tabela_frame,
            columns=colunas,
            show="headings",
            style="Recicla.Treeview"
        )

        self.tabela_solicitacoes.heading("codigo", text="Código")
        self.tabela_solicitacoes.heading("material", text="Material")
        self.tabela_solicitacoes.heading("responsavel", text="Solicitante")

        self.tabela_solicitacoes.column("codigo", width=100, anchor="center")
        self.tabela_solicitacoes.column("material", width=180, anchor="center")
        self.tabela_solicitacoes.column("responsavel", width=220, anchor="center")

        self.tabela_solicitacoes.tag_configure(
            "linha_par",
            background=CARD,
            foreground=BRANCO
        )

        self.tabela_solicitacoes.tag_configure(
            "linha_impar",
            background="#245344",
            foreground=BRANCO
        )

        for indice, solicitacao in enumerate(self.fila):
            faixa = "linha_par" if indice % 2 == 0 else "linha_impar"

            self.tabela_solicitacoes.insert(
                "",
                "end",
                values=(
                    solicitacao.get("codigo", ""),
                    solicitacao.get("material", ""),
                    solicitacao.get("responsavel", "")
                ),
                tags=(faixa,)
            )

        self.tabela_solicitacoes.pack(
            side="left",
            fill="both",
            expand=True
        )

        barra = ttk.Scrollbar(
            tabela_frame,
            orient="vertical",
            command=self.tabela_solicitacoes.yview
        )

        self.tabela_solicitacoes.configure(
            yscrollcommand=barra.set
        )

        barra.pack(side="right", fill="y")



    def abrir_cadastro_solicitacao(self):

        janela = tk.Toplevel(self.janela)
        janela.title("Nova solicitação | Recicla Arpoador")
        janela.geometry("420x350")
        janela.configure(bg=FUNDO)
        janela.resizable(False, False)
        janela.transient(self.janela)
        janela.grab_set()

        tk.Label(
            janela,
            text="Nova solicitação",
            font=("Segoe UI", 18, "bold"),
            fg=VERDE,
            bg=FUNDO
        ).pack(pady=(20, 5))

        tk.Label(
            janela,
            text="Selecione o material e informe o solicitante.",
            font=("Segoe UI", 10),
            fg=CINZA,
            bg=FUNDO
        ).pack(pady=(0, 20))

        tk.Label(
            janela,
            text="Material:",
            font=("Segoe UI", 10, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w", padx=35)

        material_var = tk.StringVar()

        materiais = [
            "Plástico",
            "Papel",
            "Papelão",
            "Vidro",
            "Metal"
        ]

        campo_material = ttk.Combobox(
            janela,
            textvariable=material_var,
            values=materiais,
            state="readonly",
            font=("Segoe UI", 11)
        )
        campo_material.pack(fill="x", padx=35, pady=(5, 15))
        campo_material.set("Selecione um material")

        tk.Label(
            janela,
            text="Nome do solicitante:",
            font=("Segoe UI", 10, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w", padx=35)

        campo_responsavel = tk.Entry(
            janela,
            font=("Segoe UI", 11),
            relief="flat"
        )
        campo_responsavel.pack(
            fill="x",
            padx=35,
            pady=(5, 20),
            ipady=7
        )

        def salvar_solicitacao():

            material = material_var.get()
            responsavel = campo_responsavel.get().strip()

            if material not in materiais:
                messagebox.showwarning(
                    "Atenção",
                    "Selecione um material.",
                    parent=janela
                )
                return

            if not responsavel:
                messagebox.showwarning(
                    "Atenção",
                    "Informe o nome do solicitante.",
                    parent=janela
                )
                return

            self.fila = carregar_solicitacoes()

            codigo = max(
                (item.get("codigo", 0) for item in self.fila),
                default=0
            ) + 1

            solicitacao = {
                "codigo": codigo,
                "material": material,
                "responsavel": responsavel
            }

            self.fila.append(solicitacao)
            salvar_solicitacoes(self.fila)

            janela.destroy()
            self.tela_solicitacoes()

            messagebox.showinfo(
                "Sucesso",
                "Solicitação cadastrada com sucesso!",
                parent=self.janela
            )

        botoes = tk.Frame(janela, bg=FUNDO)
        botoes.pack(pady=10)

        tk.Button(
            botoes,
            text="Cadastrar",
            command=salvar_solicitacao,
            bg=VERDE,
            fg=FUNDO,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=20,
            pady=8
        ).pack(side="left", padx=5)

        tk.Button(
            botoes,
            text="Cancelar",
            command=janela.destroy,
            bg=SIDEBAR,
            fg=BRANCO,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=20,
            pady=8
        ).pack(side="left", padx=5)





    
    def atender_proxima_solicitacao(self):

        self.fila = carregar_solicitacoes()

        if not self.fila:
            messagebox.showinfo(
                "Solicitações",
                "Não existem solicitações pendentes."
            )
            return

        solicitacao = self.fila.pop(0)

        salvar_solicitacoes(self.fila)

        messagebox.showinfo(
            "Solicitação atendida",
            f"Código: {solicitacao['codigo']}\n"
            f"Material: {solicitacao['material']}\n"
            f"Solicitante: {solicitacao['responsavel']}"
        )

        self.tela_solicitacoes()

    def excluir_solicitacao_gui(self):

        selecionada = self.tabela_solicitacoes.selection()

        if not selecionada:
            messagebox.showwarning(
                "Atenção",
                "Selecione uma solicitação na tabela."
            )
            return

        valores = self.tabela_solicitacoes.item(
            selecionada[0],
            "values"
        )

        codigo = int(valores[0])

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir a solicitação de código {codigo}?"
        )

        if not confirmar:
            return

        self.fila = carregar_solicitacoes()

        self.fila = [
            item for item in self.fila
            if item.get("codigo") != codigo
        ]

        salvar_solicitacoes(self.fila)

        messagebox.showinfo(
            "Sucesso",
            "Solicitação excluída com sucesso!"
        )

        self.tela_solicitacoes()


    def tela_estatisticas(self):
        self.limpar_conteudo()
        self.coletas = carregar_coletas()
        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Estatísticas",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Acompanhe os resultados da reciclagem no condomínio.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 25))

        total = len(self.coletas)
        peso_total = sum(
            float(item.get("peso", 0) or 0) for item in self.coletas
        )
        media = peso_total / total if total else 0

        cards = tk.Frame(self.conteudo, bg=FUNDO)
        cards.pack(fill="x", pady=(0, 25))

        self.criar_cartao(cards, "TOTAL DE COLETAS", str(total))
        self.criar_cartao(cards, "PESO RECICLADO", f"{peso_total:.2f} kg")
        self.criar_cartao(cards, "MÉDIA POR COLETA", f"{media:.2f} kg")

        tk.Label(
            self.conteudo,
            text="Detalhamento por material",
            font=("Segoe UI", 17, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 12))

        resumo = {}
        for coleta in self.coletas:
            material = str(coleta.get("material", "Não informado"))
            dados = resumo.setdefault(material, {"quantidade": 0, "peso": 0.0})
            dados["quantidade"] += 1
            dados["peso"] += float(coleta.get("peso", 0) or 0)

        tabela_frame = tk.Frame(self.conteudo, bg=CARD)
        tabela_frame.pack(fill="both", expand=True)

        colunas = ("material", "quantidade", "peso", "percentual")
        tabela = ttk.Treeview(
            tabela_frame, columns=colunas, show="headings",
            style="Recicla.Treeview"
        )
        titulos = {
            "material": "Material",
            "quantidade": "Coletas",
            "peso": "Peso total (kg)",
            "percentual": "Participação"
        }
        larguras = {"material": 180, "quantidade": 120, "peso": 160, "percentual": 140}
        for coluna in colunas:
            tabela.heading(coluna, text=titulos[coluna])
            tabela.column(coluna, width=larguras[coluna], anchor="center")

        for indice, (material, dados) in enumerate(sorted(resumo.items())):
            percentual = (dados["peso"] / peso_total * 100) if peso_total else 0
            tabela.insert(
                "", "end",
                values=(
                    material,
                    dados["quantidade"],
                    f'{dados["peso"]:.2f}',
                    f"{percentual:.1f}%"
                ),
                tags=("linha_par" if indice % 2 == 0 else "linha_impar",)
            )

        tabela.tag_configure("linha_par", background=CARD, foreground=BRANCO)
        tabela.tag_configure("linha_impar", background="#245344", foreground=BRANCO)
        tabela.pack(fill="both", expand=True, padx=10, pady=10)

        if not self.coletas:
            tk.Label(
                self.conteudo,
                text="Ainda não existem coletas para calcular estatísticas.",
                font=("Segoe UI", 11),
                fg=CINZA,
                bg=FUNDO
            ).pack(anchor="w", pady=12)

    def tela_relatorios(self):
        self.limpar_conteudo()
        self.coletas = carregar_coletas()
        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Relatórios",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Consulte e exporte um resumo das coletas cadastradas.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 20))

        total = len(self.coletas)
        peso_total = sum(
            float(item.get("peso", 0) or 0) for item in self.coletas
        )
        materiais = {}
        for coleta in self.coletas:
            material = str(coleta.get("material", "Não informado"))
            materiais[material] = materiais.get(material, 0) + 1

        painel = tk.Frame(self.conteudo, bg=CARD, padx=22, pady=20)
        painel.pack(fill="x", anchor="n")

        tk.Label(
            painel,
            text=f"Resumo geral: {total} coleta(s) cadastrada(s)",
            font=("Segoe UI", 14, "bold"),
            fg=VERDE,
            bg=CARD
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            painel,
            text=f"Peso total reciclado: {peso_total:.2f} kg",
            font=("Segoe UI", 12),
            fg=BRANCO,
            bg=CARD
        ).pack(anchor="w", pady=4)

        tk.Label(
            painel,
            text="Quantidade por material:",
            font=("Segoe UI", 12, "bold"),
            fg=BRANCO,
            bg=CARD
        ).pack(anchor="w", pady=(15, 5))

        if materiais:
            for material, quantidade in sorted(materiais.items()):
                tk.Label(
                    painel,
                    text=f"• {material}: {quantidade} coleta(s)",
                    font=("Segoe UI", 11),
                    fg=CINZA,
                    bg=CARD
                ).pack(anchor="w", pady=2)
        else:
            tk.Label(
                painel,
                text="Nenhuma coleta cadastrada.",
                font=("Segoe UI", 11),
                fg=CINZA,
                bg=CARD
            ).pack(anchor="w")

        tk.Button(
            self.conteudo,
            text="EXPORTAR RELATÓRIO (.TXT)",
            command=self.exportar_relatorio,
            font=("Segoe UI", 10, "bold"),
            bg=VERDE,
            fg=FUNDO,
            relief="flat",
            padx=18,
            pady=12,
            cursor="hand2"
        ).pack(anchor="w", pady=20)

    def exportar_relatorio(self):
        from tkinter import filedialog

        coletas = carregar_coletas()
        total = len(coletas)
        peso_total = sum(
            float(item.get("peso", 0) or 0) for item in coletas
        )
        materiais = {}
        for coleta in coletas:
            material = str(coleta.get("material", "Não informado"))
            materiais[material] = materiais.get(material, 0) + 1

        caminho = filedialog.asksaveasfilename(
            parent=self.janela,
            title="Salvar relatório",
            defaultextension=".txt",
            filetypes=[("Arquivo de texto", "*.txt")],
            initialfile="relatorio_recicla_arpoador.txt"
        )
        if not caminho:
            return

        linhas = [
            "RELATÓRIO - RECICLA ARPOADOR",
            f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            "",
            f"Total de coletas: {total}",
            f"Peso total reciclado: {peso_total:.2f} kg",
            "",
            "COLETAS CADASTRADAS:"
        ]
        for item in coletas:
            linhas.append(
                f'Código: {item.get("codigo", "")} | '
                f'Material: {item.get("material", "")} | '
                f'Peso: {item.get("peso", "")} kg | '
                f'Responsável: {item.get("responsavel", "")} | '
                f'Data: {item.get("data", "")}'
            )
        linhas.extend(["", "QUANTIDADE POR MATERIAL:"])
        for material, quantidade in sorted(materiais.items()):
            linhas.append(f"{material}: {quantidade} coleta(s)")

        try:
            with open(caminho, "w", encoding="utf-8") as arquivo:
                arquivo.write("\n".join(linhas))
        except OSError as erro:
            messagebox.showerror(
                "Erro ao exportar",
                f"Não foi possível salvar o relatório.\n{erro}",
                parent=self.janela
            )
            return

        messagebox.showinfo(
            "Relatório exportado",
            "O relatório foi salvo com sucesso!",
            parent=self.janela
        )

    def tela_excluir_coleta(self):
        self.limpar_conteudo()
        self.coletas = carregar_coletas()
        self.aplicar_marca_dagua()

        tk.Label(
            self.conteudo,
            text="Excluir coleta",
            font=("Segoe UI", 25, "bold"),
            fg=BRANCO,
            bg=FUNDO
        ).pack(anchor="w")

        tk.Label(
            self.conteudo,
            text="Selecione uma coleta e confirme a exclusão.",
            font=("Segoe UI", 11),
            fg=CINZA,
            bg=FUNDO
        ).pack(anchor="w", pady=(5, 20))

        tabela_frame = tk.Frame(self.conteudo, bg=CARD, padx=10, pady=10)
        tabela_frame.pack(fill="both", expand=True)

        colunas = ("codigo", "material", "peso", "responsavel", "data")
        self.tabela_excluir_coletas = ttk.Treeview(
            tabela_frame,
            columns=colunas,
            show="headings",
            style="Recicla.Treeview"
        )
        titulos = {
            "codigo": "Código",
            "material": "Material",
            "peso": "Peso (kg)",
            "responsavel": "Responsável",
            "data": "Data"
        }
        larguras = {
            "codigo": 75, "material": 130, "peso": 100,
            "responsavel": 170, "data": 110
        }
        for coluna in colunas:
            self.tabela_excluir_coletas.heading(coluna, text=titulos[coluna])
            self.tabela_excluir_coletas.column(
                coluna, width=larguras[coluna], anchor="center"
            )

        for indice, coleta in enumerate(self.coletas):
            self.tabela_excluir_coletas.insert(
                "", "end",
                values=(
                    coleta.get("codigo", ""),
                    coleta.get("material", ""),
                    coleta.get("peso", ""),
                    coleta.get("responsavel", ""),
                    coleta.get("data", "")
                ),
                tags=("linha_par" if indice % 2 == 0 else "linha_impar",)
            )

        self.tabela_excluir_coletas.tag_configure(
            "linha_par", background=CARD, foreground=BRANCO
        )
        self.tabela_excluir_coletas.tag_configure(
            "linha_impar", background="#245344", foreground=BRANCO
        )
        barra = ttk.Scrollbar(
            tabela_frame, orient="vertical",
            command=self.tabela_excluir_coletas.yview
        )
        self.tabela_excluir_coletas.configure(yscrollcommand=barra.set)
        self.tabela_excluir_coletas.pack(
            side="left", fill="both", expand=True
        )
        barra.pack(side="right", fill="y")

        tk.Button(
            self.conteudo,
            text="EXCLUIR COLETA SELECIONADA",
            command=self.excluir_coleta_gui,
            font=("Segoe UI", 10, "bold"),
            bg="#B94A48",
            fg=BRANCO,
            relief="flat",
            padx=18,
            pady=12,
            cursor="hand2"
        ).pack(anchor="w", pady=15)

        if not self.coletas:
            tk.Label(
                self.conteudo,
                text="Nenhuma coleta cadastrada para excluir.",
                font=("Segoe UI", 11),
                fg=CINZA,
                bg=FUNDO
            ).pack(anchor="w", pady=10)

    def excluir_coleta_gui(self):
        selecionada = self.tabela_excluir_coletas.selection()
        if not selecionada:
            messagebox.showwarning(
                "Atenção",
                "Selecione uma coleta na tabela.",
                parent=self.janela
            )
            return

        valores = self.tabela_excluir_coletas.item(
            selecionada[0], "values"
        )
        codigo = int(valores[0])

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja realmente excluir a coleta de código {codigo}?",
            parent=self.janela
        )
        if not confirmar:
            return

        coletas = carregar_coletas()
        coletas = [
            item for item in coletas
            if int(item.get("codigo", -1)) != codigo
        ]
        salvar_coletas(coletas)
        self.coletas = coletas

        messagebox.showinfo(
            "Sucesso",
            f"Coleta de código {codigo} excluída com sucesso!",
            parent=self.janela
        )
        self.tela_excluir_coleta()

    def abrir_opcao(self, nome):

        if nome == "Visão geral":
            self.montar_dashboard()

        elif nome == "Cadastrar coleta":
            self.tela_cadastro()

        elif nome == "Listar coletas":
            self.tela_listagem()

        elif nome == "Pesquisar coleta":
            self.tela_listagem()

        elif nome == "Ordenar coletas":
            self.tela_ordenacao()

        elif nome == "Solicitações":
            self.tela_solicitacoes()

        elif nome == "Estatísticas":
            self.tela_estatisticas()

        elif nome == "Relatórios":
            self.tela_relatorios()

        elif nome == "Excluir coleta":
            self.tela_excluir_coleta()

        else:
            messagebox.showinfo(
                nome,
                "Esta funcionalidade será integrada nas próximas etapas."
            )

    

if __name__ == "__main__":

    janela = tk.Tk()
    sistema = ReciclaFacil(janela)
    janela.mainloop()
