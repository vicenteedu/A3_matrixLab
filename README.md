<div align="center">

<img src="matrixlab/static/favicon.svg" width="64" height="64" alt="Símbolo do MatrixLab">

# MatrixLab

**Da teoria à descoberta.**

Um laboratório interativo de Matemática Computacional Aplicada.<br>
Matrizes na prática, com resolução passo a passo.

![Versão](https://img.shields.io/badge/vers%C3%A3o-final-8b7cf8?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1.2-252a3b?style=flat-square&logo=flask&logoColor=white)
![Status](https://img.shields.io/badge/entrega-acad%C3%AAmica-7386ff?style=flat-square)

[Começar](#executar-localmente) · [Funcionalidades](#funcionalidades) · [Arquitetura](#arquitetura)

</div>

## Sobre o projeto

O MatrixLab é um projeto acadêmico da disciplina de **Matemática Computacional Aplicada**, desenvolvido para aproximar teoria e experimentação. A proposta é permitir que o estudante edite matrizes e acompanhe a resolução dos problemas passo a passo.

A aplicação combina **Python e Flask** no backend com **HTML, CSS, JavaScript e SVG** no frontend. Os algoritmos matemáticos foram implementados manualmente em Python, sem NumPy ou bibliotecas que resolvam os cálculos.

> **Versão final da entrega acadêmica**
>
> O laboratório reúne sete operações matriciais, resolução animada e um guia de estudo.

## Funcionalidades

- **Interface responsiva:** tema escuro, duas abas no topo, animações suaves, estados de foco e navegação por teclado.
- **Editores A e B:** matrizes de 1×1 a 8×8, dimensões independentes, valores editáveis e restauração dos exemplos. B aparece apenas nas operações que precisam dela.
- **Resultado e passos:** apresentação de matriz ou número, explicações textuais, indicação de carregamento e mensagens de erro. Alterar os dados ou a operação limpa o resultado e cancela a requisição anterior.
- **Rascunho local:** A, B, a operação e as dimensões dos geradores são salvos no navegador.
- **Guia de matrizes:** tópicos expansíveis com exemplos resolvidos e dúvidas sobre dimensões, ordem da multiplicação, transposta, inversa, determinante e matrizes especiais.

### Operações disponíveis

- **Adição e subtração:** combinam células correspondentes de matrizes com as mesmas dimensões.
- **Multiplicação:** combina linhas de A com colunas de B. O número de colunas de A deve ser igual ao número de linhas de B.
- **Transposta:** troca linhas por colunas. A visualização acompanha a transferência de cada elemento.
- **Determinante:** aceita matrizes quadradas de ordem 1 a 8. Usa o elemento único em 1 × 1, a diferença dos produtos das diagonais em 2 × 2, a regra de Sarrus em 3 × 3 e eliminação de Gauss com pivoteamento parcial de 4 × 4 a 8 × 8.
- **Identidade:** gera uma matriz quadrada com 1 na diagonal principal e 0 nas demais posições.
- **Matriz nula:** gera uma matriz quadrada ou retangular preenchida com zeros.

### Como acompanhar a resolução

Selecione a operação, informe os valores ou as dimensões e clique em **Calcular**. Em **Visualizar resolução**, é possível reproduzir, pausar, avançar, voltar, reiniciar e ajustar a velocidade. A identidade e a nula são preenchidas célula por célula. As animações respeitam a preferência por movimento reduzido do sistema.

Para a apresentação, experimente o determinante da matriz com linhas `[2, 1]` e `[3, 4]`. O resultado é **5**, e a resolução destaca os dois produtos antes da subtração. Depois, gere uma identidade de ordem 3 para mostrar como a diagonal é preenchida.

## Executar localmente

**Pré-requisitos:** Python 3.10 ou superior com `pip`, Git para clonar e um navegador moderno. A instalação inicial das dependências precisa de internet; depois disso, a aplicação funciona localmente.

O Flask serve os recursos da interface no mesmo endereço. Node.js é usado apenas para executar os testes dos controles de reprodução.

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

Os testes Python cobrem as rotas, a validação da API, os cálculos e os dados das visualizações. Para verificar os controles de reprodução, execute também:

```bash
node tests/playback.test.mjs
```

O [registro de validação](docs/VALIDATION.md) inclui um checklist para conferir a navegação, as animações e o Guia no navegador.

## Arquitetura

1. **Navegador.** `matrix-editor.js` coleta a operação e seus argumentos e envia o pedido à API.
2. **HTTP.** `api/matrices.py` recebe o JSON, chama o serviço e converte falhas em respostas com código e mensagem.
3. **Domínio.** `matrix_service.py` valida as dimensões e os valores, chama a função em `matrizes.py` e valida o retorno. Para identidade e nula, deriva as etapas da matriz produzida. Para determinantes, `determinant_visualization.py` reconstrói as etapas no Python e só as anexa quando o resultado coincide com o da função de cálculo.
4. **Apresentação.** O editor exibe o resultado e os passos. `resolution-view.js` desenha as etapas fornecidas pela API, e `playback.js` controla a posição e o tempo da reprodução.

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
│   │   ├── matrizes.py         # Implementação das sete operações
│   │   └── determinant_visualization.py # Etapas para animar determinantes
│   ├── templates/             # Páginas HTML
│   └── static/
│       ├── css/app.css         # Design system e responsividade
│       ├── js/
│       │   ├── app.js          # Navegação e indicador do servidor
│       │   ├── icons.js        # Ícones da interface
│       │   ├── matrix-editor.js   # Editor, API e rascunho local
│       │   ├── resolution-view.js # Apresentação das etapas
│       │   └── playback.js        # Controles de reprodução
│       └── favicon.svg
├── tests/                     # Base, API e aceitação das resoluções
└── docs/
    ├── IMPLEMENTAR_MATRIZES.md # Guia para os estudantes
    ├── ARCHITECTURE.md         # Detalhes técnicos da arquitetura
    └── VALIDATION.md           # Registro e checklist de validação
```

### API disponível

- `GET /api/health` informa se o servidor está respondendo. O indicador da interface consulta essa rota na abertura.
- `POST /api/matrices/calculate` recebe `operacao` e os argumentos em JSON. Use `a` e `b` nas operações binárias, somente `a` para transposta e determinante, `ordem` para identidade e `linhas` e `colunas` para matriz nula.

A resposta de sucesso inclui `operacao`, `resultado` e `passos`. Quando há resolução animada disponível, inclui também `visualizacao` com as etapas. Erros de entrada retornam HTTP 400, pedidos sem JSON retornam 415 e falhas no cálculo retornam 500.

### Onde os dados ficam

O rascunho fica no `localStorage` do navegador, na chave `matrixlab.matrices.v2`. Cada cálculo envia os valores necessários ao Flask, que os processa em memória. O projeto não usa banco de dados. Ao reduzir uma matriz, as células fora das novas dimensões são descartadas.

## Referências

- [Flask — Application factories](https://flask.palletsprojects.com/en/stable/patterns/appfactories/)
- [Flask — Testes de aplicações](https://flask.palletsprojects.com/en/stable/testing/)
- [Flask — Instalação](https://flask.palletsprojects.com/en/stable/installation/)

---

<div align="center">
Projeto acadêmico de Matemática Computacional Aplicada · <a href="https://github.com/vicenteedu">vicenteedu</a><br>
<sub>MatrixLab · Pense. Conecte. Descubra.</sub>
</div>
