# ♻️ Recicla Arpoador

### Sistema de Gestão Ambiental e Controle de Reciclagem

O **Recicla Arpoador** é um sistema desenvolvido em Python com o objetivo de facilitar o gerenciamento de materiais recicláveis em condomínios, contribuindo para a organização das coletas e o incentivo à sustentabilidade.

O projeto busca tornar o acompanhamento das atividades de reciclagem mais simples, organizado e acessível.

## 🎯 Objetivo

Desenvolver uma solução informatizada para registrar, consultar e acompanhar as coletas de materiais recicláveis, além de organizar solicitações e gerar informações para auxiliar a gestão ambiental do condomínio.

## 🚀 Funcionalidades

- **Visão geral:** painel com indicadores das atividades de reciclagem.
- **Cadastro de coletas:** registro de materiais, peso e responsável.
- **Listagem de coletas:** visualização dos registros cadastrados.
- **Pesquisa:** localização de coletas por informações do registro.
- **Ordenação:** organização das coletas por peso.
- **Solicitações:** cadastro e gerenciamento de solicitações de coleta.
- **Fila FIFO:** atendimento das solicitações na ordem de chegada.
- **Estatísticas:** acompanhamento dos dados e resultados da reciclagem.
- **Relatórios:** geração de relatórios das atividades.
- **Exclusão de coletas:** gerenciamento dos registros cadastrados.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem de programação |
| Tkinter | Desenvolvimento da interface gráfica |
| JSON | Armazenamento dos dados |
| Git | Controle de versão |
| GitHub | Hospedagem e compartilhamento do projeto |
| PyInstaller | Geração do aplicativo executável |

## 🧠 Conceitos de programação aplicados

Durante o desenvolvimento foram utilizados conceitos importantes da programação:

- Programação modular.
- Funções e estruturas condicionais.
- Manipulação de arquivos.
- Leitura e gravação de dados em JSON.
- Estruturas de dados.
- Algoritmo de ordenação Bubble Sort.
- Estrutura de fila FIFO (First In, First Out).
- Desenvolvimento de interface gráfica.

## 📂 Estrutura do projeto

```text
RECICLA_FACIL/
│
├── app.py
├── app_backup.py
├── app1.py
├── armazenamento.py
├── cadastro.py
├── estatisticas.py
├── fila.py
├── listagem.py
├── main.py
├── ordenacao.py
├── painel.py
├── pesquisa.py
├── relatorios.py
│
├── dados/
│   ├── coletas.json
│   └── solicitacoes.json
│
└── README.md
```

## 💾 Armazenamento de dados

O sistema utiliza arquivos JSON para armazenar as informações das coletas e solicitações.

Essa estrutura permite salvar e recuperar os registros, mantendo os dados disponíveis entre as execuções do programa.

## ▶️ Como executar o projeto

### 1. Pré-requisitos

- Windows 10 ou Windows 11.
- Python 3 instalado.
- Visual Studio Code (opcional).

### 2. Baixar o projeto

Clone o repositório:

```bash
git clone https://github.com/ed4409/recicla-arpoador.git
```

### 3. Acessar a pasta

```bash
cd recicla-arpoador
```

### 4. Executar o sistema

```bash
python app.py
```

## 🖥️ Aplicativo executável

O projeto também possui uma versão executável para Windows, permitindo iniciar o Recicla Arpoador diretamente pelo arquivo `.exe`, sem precisar abrir o código pelo Visual Studio Code.

## 🌱 Importância do projeto

A reciclagem é uma prática fundamental para a preservação ambiental. O Recicla Arpoador busca contribuir com essa iniciativa por meio da tecnologia, oferecendo uma ferramenta para organizar informações, acompanhar resultados e incentivar uma gestão mais consciente dos resíduos recicláveis em condomínios.

## 🎓 Finalidade acadêmica

Projeto desenvolvido para fins acadêmicos, com o propósito de aplicar na prática os conhecimentos adquiridos em programação, desenvolvimento de sistemas, estruturas de dados e organização de projetos de software.

---

**Recicla Arpoador**

*Tecnologia, organização e sustentabilidade a serviço do meio ambiente.* ♻️
