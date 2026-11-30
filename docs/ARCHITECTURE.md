# Arquitetura e plano de desenvolvimento

## Objetivo

Criar uma fundação executável para um laboratório acadêmico local. Nesta entrega, a navegação, o editor inicial, a persistência do rascunho e a leitura da API são reais. Não há resultados matemáticos simulados apresentados como cálculos.

## Separação de responsabilidades

O navegador envia JSON para a camada HTTP em `matrixlab/api/`. A API deve validar o contrato, chamar funções puras em `matrixlab/domain/` e transformar os resultados em JSON. O domínio não deve importar Flask. Templates e assets são servidos pelo próprio Flask, na mesma origem, sem CORS ou serviços obrigatórios.

O padrão application factory permite instanciar aplicações isoladas para testes. A base segue a [documentação oficial do Flask](https://flask.palletsprojects.com/en/stable/patterns/appfactories/).

`api/matrices.py` recebe JSON, `domain/matrix_service.py` valida e encaminha, e `domain/matrizes.py` contém os algoritmos das operações matriciais. Identidade e matriz nula usam o próprio resultado para compor as etapas de preenchimento. Os testes de transporte e de cálculo estão em `tests/`.

`POST /api/matrices/calculate` recebe `operacao` e `a`/`b`, ou `ordem`, ou `linhas`/`colunas`. O serviço verifica dimensões compatíveis e entradas finitas, rejeitando booleanos, strings, linhas irregulares e tamanhos fora de 1 a 8. Valida também tipo e dimensão do retorno, mas não calcula nem prova sua correção matemática. As funções podem devolver matriz/número diretamente ou `{resultado, passos}`. O HTTP distingue entrada inválida (400), formato de mídia (415), corpo excessivo (413), função pendente (501) e falha de implementação (500).

O frontend guarda A/B e preferências na chave `matrixlab.matrices.v2`, recuperando o antigo `matrixlab.matrix.v1` como A quando necessário. Ao editar valores/operação/dimensões, limpa resultados e cancela requisições pendentes. Nenhum algoritmo matricial é duplicado no JavaScript. O histórico é exibido a partir das etapas fornecidas pelo Python.

## Design system

Tokens CSS para fundo grafite, superfícies, bordas, texto secundário e violeta. Fontes nativas para execução sem downloads. Componentes reutilizáveis: painel, botão, título, navegação e estados de formulário. Ícones SVG locais. A revisão 0.1.1 abre diretamente em Matrizes e usa duas abas: Matrizes e Guia. Não há sidebar nem menu recolhido. A antiga rota `#overview` redireciona para Matrizes; `#roadmap`, para o Guia. O planejamento completo permanece na documentação.

O layout usa grid/flex, foco visível, navegação por teclado e link para pular ao conteúdo. Transições em botões e campos e uma animação breve de entrada das telas são desativadas por `prefers-reduced-motion`. Explicações detalhadas ficam em elementos `details`/`summary` acessíveis por teclado.

O estado de servidor é verificado em `/api/health` na inicialização; não é monitoramento contínuo. O rascunho da matriz é local ao navegador/origem e não sincroniza entre computadores.

## Plano e critérios de aceitação

1. **Fundação:** iniciar Flask, servir todos os assets localmente, navegar entre áreas, editar rascunho sem erros. Verificar API e layout responsivo.
2. **Matrizes:** validar operações válidas e inválidas, dimensões incompatíveis, resultados e passos em Python. Exemplos de propriedades deverão declarar condições e verificar ambos os lados.
3. **Aprendizagem:** verificar o Guia e os controles de reprodução, avanço, retorno e reinício.
