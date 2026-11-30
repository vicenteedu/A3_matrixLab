# Validação — estrutura matricial 0.1.2

Data: 17 de novembro de 2026.

## Registro histórico da versão inicial

- Python 3.12 no Windows, Flask 3.1.2 instalado em ambiente virtual isolado.
- Servidor iniciado em loopback, resposta HTTP 200 para a página principal.
- 31 testes Python executados: 21 aprovados (9 da base e 12 da API matricial) e 10 pulados por algoritmos ainda não implementados. Retornos simulados verificam encaminhamento, formatos, erros e passos, sem afirmar correção matemática.
- Navegador: chamadas reais à API retornaram HTTP 501 para função pendente e 400 para dimensões incompatíveis. Em sete operações, respostas de sucesso simuladas verificaram payloads e renderização de matrizes, determinante e passos; os algoritmos não foram preenchidos.
- Persistência de A/B, migração do rascunho antigo, armazenamento bloqueado, campos inválidos, operação unária com B oculta, cancelamento de resposta antiga, botão de carregamento e apresentação segura dos passos verificados.
- Navegador Chrome automatizado com Playwright: navegação entre páginas, edição e restauração de matriz, redimensionamento com preservação de células, persistência após recarga e recusa de célula vazia ao redimensionar.
- Três abas visíveis em desktop e celular; abertura direta no editor. Guia expansível operável com Enter. Link de pular ao conteúdo preserva o módulo atual.
- Links antigos `#overview` e `#roadmap` redirecionam para Matrizes e Guia, respectivamente. Rota desconhecida retorna ao editor.
- Animação de entrada presente na preferência padrão e desativada com movimento reduzido.
- Sem exceções JavaScript na sequência de verificação.
- Sem transbordamento horizontal da página em 15 combinações: três telas em larguras de 1440, 1024, 768, 390 e 320 px. Matriz 8×8 também verificada a 390 px com rolagem restrita ao editor.
- Mais 35 combinações de largura/operação verificadas para os editores A/B e geradores de identidade/nula.

## Checklist da versão atual

1. Execute `python -m unittest discover -s tests` e `node tests/playback.test.mjs`.
2. Inicie o aplicativo e confira a navegação entre Matrizes e Guia.
3. Calcule uma identidade 3 × 3 e uma nula 2 × 3. Abra **Visualizar resolução**, avance, volte e reinicie. Confira os valores preenchidos e as explicações.
4. Em uma janela estreita, confira as duas abas e abra um tópico do Guia pelo teclado.
