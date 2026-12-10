# Checklist da banca (08/12/2026)

Ajustes no texto pedidos pela banca na defesa (nota 9). Cada item vai ser discutido
antes de qualquer edição. O protocolo de 108 gerações continua igual.

## Pedidos da banca

<!-- Formato: - [ ] (quem pediu, se souber) capítulo/página — pedido · decisão -->

- [x] (Prof. Márcio Piffer) **Título novo:** sugeridas duas opções. **Decisão final (10/12):
      manter o título antigo**, "Seleção de contexto na geração de testes unitários por agentes
      de programação: uma avaliação experimental". Motivo: a ata da defesa já foi assinada com
      esse título, então ele não pode mais mudar. Nada a alterar.
- [x] **Temporalidade dos custos.** A banca pediu a data exata dos preços do modelo, porque a
      OpenAI pode mudar preço ou comportamento mesmo mantendo o nome do modelo.
  - Situação atual:
    - a data das tarifas aparece só uma vez, no fim de um parágrafo (`experimentos.tex:190`,
      "consultadas em 22 de novembro de 2026");
    - a data da coleta não aparece. Pelos `record.json`, as 108 tentativas rodaram em
      22/11/2026, entre 03:11 e 04:48 UTC (00h11–01h48 em Brasília).
  - Decisão (10/12), três ajustes:
    1. **6.3:** dizer que a coleta foi em 22/11/2026 e que o custo usa as tarifas consultadas
       no mesmo dia. Avisar que o provedor pode alterar preços e comportamento do modelo sem
       mudar o nome, então os valores valem para essa data.
    2. **Junto dos números:** acrescentar "a preços de 22/11/2026"
       - na fonte da Tabela 6 (`tab:recursos-estrategia`; antes anotada por engano como Tabela 5);
       - na fonte da Tabela 7 (esforço por suíte aprovada);
       - nas frases com US$ (`experimentos.tex:221` e demais).
    3. **Resumo e Abstract:** "a preços de API de 22/11/2026" / "at API prices as of
       22 Nov. 2026" (ou formulação equivalente).
  - *Feito (10/12):* 6.3, fontes das Tabelas 6 e 7 e da Figura 3, frase da soma (US$ 4,47), Resumo e Abstract. Considerações finais (4º parágrafo) também, aprovado em 10/12.

- [x] (Prof. Márcio Piffer) **Fluxogramas como apêndices e gráficos**, aproveitando o site
      contextlab.lspr.dev e adaptando ao formato da tese.
  - **Fluxogramas (apêndices):** decisão de 10/12, três apêndices desenhados em TikZ com os
    termos da tese (suíte, tentativa, alvo).
    - **Apêndice A, preparação do contexto.** Candidatos → filtros (testes, `.git`,
      credenciais, instruções para agentes, links) → remoção de doctest → visão preparada →
      L (arquivo focal + tipos da assinatura), R (L + dependências diretas) e A (consulta à
      visão). Complementa as seções 5.3 e 5.4 e o Quadro 4.
    - **Apêndice B, caminho de uma tentativa até a aprovação.** Geração → entrega preservada →
      avaliação → aguardando revisão → aprovada, com cada saída para reprovada (sem entrega,
      limite, erro, falha, alvo não exercitado, revisão negativa) e a falha de
      infraestrutura à parte. Complementa as seções 5.5 e 6.2.3.
    - **Apêndice C, verificação dos defeitos controlados.** Testemunha no original → testemunha
      no alterado → suíte no alterado → detectado, sobreviveu, não atribuído ou inelegível.
      Complementa a seção 6.2.4.
    - **Fora:** execução do experimento (repete o Quadro 3 e a 6.1.2) e o contêiner (detalhe de
      implementação). O isolamento vai para a Figura 1 como seta tracejada: "nenhum resultado
      volta ao agente".
    - Conferir os estados e os desfechos no código do ContextLab antes de desenhar.
  - **Gráficos:** decisão de 10/12, só os dois principais.
    - Tokens de entrada por tentativa, um ponto por tentativa por estratégia, na 6.3 junto da
      Tabela 6.
    - Esforço por suíte aprovada por função, em barras L/R/A, na 6.4 **junto** da Tabela 7.
    - Gerados por script Python que lê os `record.json` e salva PDF vetorial em tons de
      cinza. O script fica no repositório do ContextLab; os PDFs ficam no TCC.
  - **Figura 1 (cap. 5):** redesenhar em TikZ no mesmo estilo, com a seta tracejada do
    isolamento, e avaliar o resultado.
  - Cada figura ou apêndice ganha uma frase de chamada no texto.
  - *Feito (10/12):*
    - Figura 1 redesenhada (`figuras/tikz/fluxo-tentativa.tex`).
    - Apêndices A–C em `texto/apendices.tex`, com os diagramas em `figuras/tikz/`. Os
      estados e desfechos foram conferidos em `evaluation.py`.
    - Gráficos gerados por `experimento-tcc/figuras/graficos_tcc.py` (repositório do
      ContextLab), com a fonte Latin Modern. Os valores conferem com as Tabelas 6 e 7.
      Ficaram em `figuras/graficos/` como Figuras 2 e 3.
    - Frases de chamada: fim do 1º parágrafo da 5.4 (Ap. A), fim do parágrafo da revisão
      humana na 6.2.3 (Ap. B), último parágrafo da 6.2.4 (Ap. C), 1º parágrafo da 6.3.1
      (Fig. 2) e 1º parágrafo da 6.4.1 (Fig. 3).
    - Rótulo `sec:estrategias-contexto` acrescentado à seção 5.4.
- [x] (Prof. Márcio Piffer) **Resumo no fim de cada capítulo** para facilitar a leitura. Só
      acrescentar; não mudar o conteúdo.
  - Decisão (10/12): um parágrafo simples, sem rótulo e sem seção nova, para não mudar o
    sumário. De 3 a 5 frases, começando com "Em síntese, este capítulo…" e terminando com
    uma ponte para o capítulo seguinte. Só retoma o que o capítulo já diz, sem número ou
    afirmação nova.
  - Por capítulo:
    - **Cap. 1:** parágrafo que apresenta os capítulos seguintes (papel da "Organização do
      trabalho" do modelo), após os objetivos;
    - **Caps. 2, 3, 4 e 5:** síntese;
    - **Cap. 6:** síntese curta (2 a 3 frases) após as limitações, já que a 6.6 resume por QP;
    - **Cap. 7:** nada.
  - Mostrar os 6 parágrafos para aprovação antes de aplicar.

## Formatação: modelo novo do IFC

Referência: `~/Downloads/ModeloTCC` (LaTeX, abnTeX2; TCC de BSI de 2025). Comparação feita
compilando o modelo e a versão atual lado a lado. Só formatação: nada de conteúdo ou seções.

### Elementos novos
  - *Feito (10/12):* parágrafo de organização no Cap. 1 e sínteses "Em síntese, …" nos Caps. 2–6, como aprovado.

- [x] **Capa com logo do IFC.** Copiar `figuras/ifc.png` (2,55 × 2,94 cm) para o repositório.
      Ordem do modelo: logo; "Instituto Federal Catarinense", "Bacharelado em Sistemas de
      Informação" e "*Campus* Araquari" em linhas separadas; autor e título em negrito e
      maiúsculas; local e data no rodapé. O PNG do modelo é pequeno (182 × 210 px): ver se
      existe versão em melhor resolução. *Feito em `texto/pretextuais.tex`; o modelo do Otávio
      usa o mesmo PNG.*
- [ ] **Ficha catalográfica** logo após a folha de rosto (`\imprimirfolhaderosto*` +
      `\includepdf`). O PDF é gerado pelo autor no sistema da biblioteca do IFC ("Programa de
      Geração Automática do ICMC/USP", adaptado pela CTI Araquari). Precisa do número final de
      páginas, então gerar no fim. Até lá, deixar um espaço reservado.
  - *Feito:* página reservada em `texto/pretextuais.tex`, trocada automaticamente quando
    `figuras/ficha-catalografica.pdf` existir. **Falta gerar o PDF no sistema da biblioteca.**
- [x] **Folha de aprovação** (obrigatória, NBR 14724) depois da ficha: autor, título, preâmbulo,
      orientador e banca com linhas de assinatura, local e data. Depois de assinada, trocar
      pelo PDF escaneado (`\includepdf`). Dados da ata (08/12/2026, nota 9,00, Aprovado):
  - presidente/orientador: Prof. Fábio Longo de Moura, Dr.;
  - membro: Prof. Eduardo da Silva, Dr.;
  - membro: Prof. Márcio Marcelo Piffer, Me. (a ata diz "MSc.");
  - todos do IFC – Campus Araquari.
  - **Decisão:** os nomes seguem a ata, com acento ("Fábio", "Márcio"), porque foi o
    documento que a banca assinou. Corrigir também "Fabio" em `texto/definicoes.tex`
    (aparece na capa, na folha de rosto e na ficha).
  - *Feito:* a versão assinada entra automaticamente quando
    `figuras/folha-aprovacao-assinada.pdf` existir.
- [x] **Listas pré-textuais.** O modelo tem lista de ilustrações, de siglas e de símbolos, com
      as de tabelas e de códigos comentadas. A tese tem 1 figura (6 depois dos apêndices e gráficos), 4 quadros, 7 tabelas e 2
      códigos, e hoje só traz a lista de siglas. **Decisão:** incluir as listas de ilustrações,
      de tabelas e de códigos, além da de siglas. *Feito:* os quadros entram na lista de
      ilustrações com as figuras (NBR 14724 conta quadro como ilustração).
- Dedicatória, agradecimentos e epígrafe: **não entram por enquanto** (decisão de 10/12).

### Ajustes de aparência

- [x] **Títulos no padrão do IFC:** opções `chapter=TITLE`, `section=TITLE` e
      `sumario=abnt-6027-2012` na classe, mais as fontes do modelo (`\ABNTEXchapterfont`
      etc.). Hoje a tese usa títulos sem serifa, grandes e em caixa mista. No modelo:
  - capítulo em negrito, tamanho normal e maiúsculas ("1 INTRODUÇÃO");
  - seção em maiúsculas sem negrito;
  - subseção em negrito;
  - subsubseção em itálico.
  - *Feito.* Única diferença: "*et al.*" no título 3.1.3 sai em negrito inclinado, porque a
    fonte não tem negrito itálico. O modelo tem a mesma limitação.
- [x] **Sumário** com as mesmas fontes dos títulos: capítulo em negrito e maiúsculas, seção em
      maiúsculas, subseção em negrito.
- [x] **Folha de rosto no layout do modelo:**
  - autor e título em negrito e maiúsculas, com serifa;
  - preâmbulo e orientador juntos no bloco recuado à direita;
  - sem o bloco "Instituto Federal Catarinense – IFC / Campus / Curso" no meio;
  - local e data no rodapé.
- [x] **Resumo e Abstract:** títulos "RESUMO" e "ABSTRACT" em negrito, maiúsculas e tamanho
      normal, como os capítulos.
- [x] **Espaço entre parágrafos:** o modelo usa `\parskip` 0,2 cm; a tese usa 0,08 cm.
- [x] **Links pretos:** o modelo usa `urlcolor=black`; a tese usa links em verde.
- [x] **Numeração dos códigos:** a tese numera por capítulo ("Código 5.2"), enquanto figuras,
      quadros e tabelas usam número corrido. Usar `numberbychapter=false`, como no modelo.
- [x] **Referências — autores em maiúsculas (ABNT):**
  - "Altmayer Pizzorno, J." sai em caixa mista por causa das chaves no `.bib`;
  - os autores institucionais (OpenAI, Coverage.py, Python Software Foundation e os "Projeto …")
    também saem em caixa mista.
  - *Feito:* `{\relax Nome}` no `.bib`. A lista sai em maiúsculas e as chamadas no texto
    continuam em caixa mista (NBR 10520:2023).
- [x] Textos fixos no padrão do modelo (**aprovado em 10/12**):
  - **Local:** "Araquari" (hoje "Araquari – SC").
  - **Orientador:** formato "Prof. Fábio Longo de Moura, Dr." (hoje "Prof. Dr. Fabio Longo de
    Moura").
  - **Tipo do trabalho:** "Monografia (Graduação)", usado na ficha.
  - **Preâmbulo:** "submetido ao Curso Bacharelado em Sistemas de Informação do Instituto
    Federal Catarinense – Campus Araquari para a obtenção do título Bacharel em Sistemas de
    Informação".

### Já está igual ao modelo

- [x] Classe abnTeX2, 12 pt, A4, `oneside`, Latin Modern, recuo de 1,3 cm, `\frenchspacing`
- [x] Cabeçalho "Capítulo N. Título" com número da página
- [x] Legenda acima e fonte abaixo em figuras, quadros, tabelas e códigos
- [x] Citações e referências `abntex2cite` no estilo `alf`
- [x] Palavras-chave separadas por ponto e vírgula (NBR 6028:2021)

## Pendências gerais

- [ ] Compilar com `make pdf` e conferir as páginas alteradas
- [ ] Atualizar `docs/STATUS.md` ao final
