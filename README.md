<div align="center">

<img src="matrixlab/static/favicon.svg" width="64" height="64" alt="Símbolo do MatrixLab">

# MatrixLab

**Da teoria à descoberta.**

Um laboratório interativo de Matemática Computacional Aplicada.<br>
Matrizes na prática, com resolução passo a passo.

![Versão](https://img.shields.io/badge/vers%C3%A3o-0.1.2--alpha-8b7cf8?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.2-252a3b?style=flat-square&logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/entrega-fase%201%20de%205-7386ff?style=flat-square)

[Começar](#executar-localmente) · [Funcionalidades](#o-que-já-funciona) · [Arquitetura](docs/ARCHITECTURE.md)

</div>

## Sobre o projeto

O MatrixLab é um projeto acadêmico da disciplina de **Matemática Computacional Aplicada**, desenvolvido para aproximar teoria e experimentação. A proposta é permitir que o estudante edite matrizes e acompanhe a resolução dos problemas passo a passo.

A aplicação combina **Python e Flask** no backend com **HTML, CSS, JavaScript e SVG** no frontend. Os algoritmos matemáticos foram implementados manualmente em Python, sem NumPy ou bibliotecas que resolvam os cálculos.

> **Versão atual · v0.1.2-alpha — laboratório de matrizes**
>
> Os sete cálculos estão em `matrixlab/domain/matrizes.py`, com visualizações disponíveis no editor.

**Vai programar as resoluções? Comece pelo [guia de implementação das matrizes](docs/IMPLEMENTAR_MATRIZES.md).** Ele explica os argumentos, os retornos e os testes.

### Uma interface mais simples

A interface abre no editor e tem duas abas, **Matrizes** e **Guia**. As animações respeitam a preferência por movimento reduzido.

## O que já funciona

- **Interface responsiva:** tema escuro, duas abas no topo, animações suaves, estados de foco e navegação por teclado.
- **Editores A e B:** matrizes de 1×1 a 8×8, dimensões independentes, valores editáveis e restauração dos exemplos. B aparece apenas nas operações que precisam dela.
- **Operações implementadas:** adição, subtração, multiplicação, transposta, determinante de ordem 1 a 8, identidade e matriz nula.
- **Resultado e passos:** apresentação de matriz ou número, resolução opcional, carregamento, mensagens de erro e cancelamento de respostas antigas após uma edição.
- **Rascunho local:** A, B e a operação são salvas no navegador. O rascunho antigo da matriz A é preservado na migração.
- **Guia de matrizes:** exemplos das operações e respostas para dúvidas frequentes.
- **Base Flask:** API JSON, indicador de conexão, tratamento de falhas e página 404.
- **Testes Python:** cobertura da estrutura, dos endpoints e das operações matriciais.

Os recursos da aplicação são locais: sem CDN, fontes remotas ou serviços externos obrigatórios durante o uso. Não é necessário instalar Node.js. Os badges acima são apenas elementos do README no GitHub.

Para reproduzir um cálculo, selecione a operação, clique em **Calcular** e abra **Visualizar resolução**. A transposta mostra a transferência de cada célula. O determinante mostra o método usado conforme a ordem da matriz. A identidade e a nula mostram o preenchimento célula por célula. Os controles permitem acompanhar, pausar ou rever cada etapa produzida pelo Python.

## Executar localmente

**Pré-requisitos:** Python 3.10 ou superior com `pip`, Git para clonar e um navegador moderno. A instalação inicial das dependências precisa de internet; depois disso, a aplicação funciona localmente.

### 1. Obtenha o projeto

```bash
git clone https://github.com/vicenteedu/A3_matrixLab.git
cd A3_matrixLab
```

Também é possível usar **Code → Download ZIP** no GitHub, extrair o arquivo e abrir um terminal na pasta que contém `run.py`.

### 2. Instale e execute

**Windows / PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Se o Python estiver disponível como `python`, substitua `py` por `python` no primeiro comando. Não é necessário ativar o ambiente virtual nem alterar a política de execução do PowerShell.

**macOS / Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py
```

### 3. Abra o laboratório

Acesse **[http://127.0.0.1:5000](http://127.0.0.1:5000)** no navegador. Para encerrar o servidor, pressione `Ctrl+C` no terminal.

<details>
<summary><strong>Solução de problemas de instalação</strong></summary>

- **Python não encontrado:** instale pelo [site oficial](https://www.python.org/downloads/), habilite a opção de adicionar ao PATH e reabra o terminal.
- **`venv` indisponível no Linux:** instale o pacote `venv` correspondente à versão do Python da sua distribuição.
- **Porta 5000 ocupada:** escolha outra porta com o comando abaixo e abra o endereço indicado no terminal.

```powershell
.\.venv\Scripts\python.exe -m flask --app matrixlab run --port 5001
```

No macOS/Linux, substitua o executável por `.venv/bin/python`.

</details>

O servidor inicia sem debug e atende somente no computador local. Esta configuração é destinada ao desenvolvimento e à apresentação acadêmica; publicação em produção exige uma configuração própria.

## Testes e validação

Execute os testes a partir da raiz do repositório:

**Windows / PowerShell**

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

**macOS / Linux**

```bash
.venv/bin/python -m unittest discover -s tests -v
```

Os testes Python cobrem a aplicação, a API, as operações matriciais e os dados das visualizações.

A interface também foi verificada em Chrome com automação de navegador: navegação, persistência, validações do editor, teclado, recuperação de falha da API e cinco larguras de tela. Consulte o [registro de validação](docs/VALIDATION.md) para os cenários e limites dessa verificação.


## Organização do código

```text
A3_matrixLab/
├── run.py                     # Inicialização do servidor local
├── requirements.txt           # Dependências Python
├── .gitignore
├── .gitattributes
├── README.md
├── matrixlab/
│   ├── __init__.py             # Application factory e rotas de página
│   ├── api/
│   │   ├── __init__.py        # Registro dos endpoints REST
│   │   └── matrices.py        # Recebe JSON e devolve resultado/erro
│   ├── domain/
│   │   ├── matrix_service.py   # Validação e ligação com as funções
│   │   └── matrizes.py         # IMPLEMENTEM AS RESOLUÇÕES AQUI
│   ├── templates/             # Páginas HTML
│   └── static/
│       ├── css/app.css         # Design system e responsividade
│       ├── js/                 # Navegação, editor e visualização SVG
│       └── favicon.svg
├── tests/                     # Base, API e aceitação das resoluções
└── docs/
    ├── IMPLEMENTAR_MATRIZES.md # Guia para os estudantes
    ├── ARCHITECTURE.md         # Decisões, contratos e plano técnico
    ├── VALIDATION.md           # Evidências e checklist de validação
    └── images/                # Capturas usadas neste README
```

**Separação de responsabilidades:** Flask cuida do HTTP; o domínio Python concentrará os cálculos; JavaScript apresenta os dados e controla a interação.

### API disponível

- `GET /api/health` — informa aplicação, estado e fase atual.
- `POST /api/matrices/calculate` — recebe `operacao` e seus argumentos, valida e chama `matrizes.py`. Devolve `resultado` e `passos`, ou erro explícito. Funções pendentes retornam HTTP 501.


## Observações da versão alpha

- O rascunho pertence ao navegador e à origem usados; não há sincronização entre computadores.
- Reduzir uma matriz descarta as células fora das novas dimensões.
- O indicador de servidor é atualizado ao abrir a aplicação e ao tentar novamente um carregamento; não é monitoramento contínuo.

## Referências

- [Flask — Application factories](https://flask.palletsprojects.com/en/stable/patterns/appfactories/)
- [Flask — Testes de aplicações](https://flask.palletsprojects.com/en/stable/testing/)
- [Flask — Instalação](https://flask.palletsprojects.com/en/stable/installation/)

---

<div align="center">
Projeto acadêmico de Matemática Computacional Aplicada · <a href="https://github.com/vicenteedu">vicenteedu</a><br>
<sub>MatrixLab · Pense. Conecte. Descubra.</sub>
</div>
