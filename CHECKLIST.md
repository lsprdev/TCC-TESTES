# Checklist da revisão (20/11/2026) — temporário, apagar depois

Comparação do texto atual com `revisado/2026-11-07-corr4.pdf` (última versão vista
pelo orientador). Compilação limpa: sem citações indefinidas nem caixas estouradas.

## Anotações do orientador

- [x] p. 8 — Fundamentar "preparar contexto exige…" (agora cita Ferrer e Chicano e CoverUp)
- [x] p. 8 — "bases" → "projetos"
- [x] p. 8 — Pergunta com "esforço computacional e monetário…"
- [x] p. 9 — Objetivo geral com executabilidade, aprovação, cobertura…
- [x] p. 11 — Just et al. só parcialmente aderente (texto explica mutação em escala reduzida)
- [x] p. 11 — "Não entendi o termo" (gerações observáveis definidas)
- [x] p. 13 — CATGen: "preprint" → "trabalho" (texto e `.bib`)
- [x] p. 14 / 41 — Incluir Ferrer e Chicano (3.1.7, quadro, posicionamento)
- [x] p. 15 — DSR: reprodutibilidade; problema científico × problema de design
- [x] p. 16 — "A configuração do agente será mantida fixa…"
- [x] p. 17 — Redação dos domínios
- [x] p. 19 — Dúvida se R e L diferem de fato (resolvido no item 2)
- [x] p. 21 — Código no GitHub com README → ver item 1
- [x] p. 30 — Unir caps. 6 e 7 na estrutura sugerida (6.1–6.7, com QP3 a mais)
- [x] p. 30 — Frases curtas e ";" como lista de tarefas (cap. 5 revisado em 20/11)
- [x] p. 35 — "Poucas, quantas?" → "até três"
- [x] p. 35 — "O que é calibrar?" (definido em 4.4)
- [x] p. 37 — Remover "resultados mistos ou insuficientes"
- [x] p. 40 — Considerações finais reescritas com os resultados (22/11)

## Problemas encontrados

1. [x] **Crítico — repositório vazio.** Publicado em 21/11 (licença MIT, 17 commits). `contextlab/` e `projects/` saíram do repositório do TCC; os resultados locais foram para `~/Code/contextlab`. Falta a *tag* da versão da coleta. `github.com/lsprdev/contextlab` é público, mas sem
   commits. O cap. 5 diz que código, testes, `README.md` e `docs/COMANDOS.md` estão lá, e a
   seção 4.1.1 usa isso para a reprodução. Publicar o código e escolher a licença.
2. [x] **R × L (p. 19).** Feito: seção 4.3 com o dado medido, e 6.7.2 diz "coincidem em dois dos doze alvos". Trocar "será verificada em cada alvo" pelo dado já medido: R
   acrescenta conteúdo a L em 10 dos 12 alvos. As exceções são `parse_value` e
   `parse_variables`, do python-dotenv. Fica na seção 4.3.
3. [x] **Avisar o orientador do que ele ainda não viu** (avisado em 21/11):
   - [x] QP3, que acrescentou uma seção à estrutura sugerida
   - [x] troca de dois alvos do Fava
   - [x] wger → bump-my-version
4. [x] **Capa e folha de rosto.**
   - [x] "Projeto de Trabalho de Conclusão de Curso" → "Trabalho de Conclusão de Curso"
     (`\tipotrabalho`, `\preambulo`, `pdfsubject` em `TCC-IFC.tex`)
   - [x] Data → "Dezembro de 2026" (`texto/definicoes.tex`; mês confirmado em 22/11)
5. [x] **Estilo do cap. 5** (`artefato.tex`): as 22 frases com ";" foram reescritas com vírgula, "e", "pois", "enquanto" ou ponto. No resumo e no abstract, só a frase da submissão mudou. Os demais ";" do resumo separam itens de lista ou palavras-chave, como pede a ABNT.
6. [x] **Ajustes pequenos:**
   - [x] Objetivos específicos: terminar o penúltimo item com "; e" (`introducao.tex`)
   - [x] "Substituições e seus motivos serão registrad**a**s" → "registrad**o**s" (seção 4.3)
   - [x] "datas, unidades e estado…" em 6.2.1: "unidades" sobrou do wger → "moedas"
   - [x] Domínios em 6.7.1: "regras de orçamento, interpretação e escrita de versões de software, leitura de configuração e validação de identificadores"
   - [x] Siglas: acrescentar ISBN, EAN e CPF
   - [x] Siglas: JSON sem itálico, ao contrário das outras em inglês
   - [x] Títulos repetidos: 6.1.1 virou "Condições da geração e da avaliação"
   - [x] MultiFileTest: "evita estratégias de recuperação em seu protocolo" → "fornece o
     projeto completo no *prompt*, dispensando estratégias de recuperação"

## Referências

- [x] As 25 citadas existem no `.bib`
- [x] MultiFileTest reconferido (autores, páginas, DOI, linguagens, mecanismos de correção)
- [x] Páginas da documentação do Codex respondem
- [x] Ferrer e Chicano, CATGen e demais (conferidas em 15/11)
- [x] Reler Arcuri e Briand: frase da seção 6.5 reescrita com a recomendação de 1.000 execuções e a justificativa das três repetições (22/11)

## Antes das 108 gerações

- [x] Publicar o repositório (item 1)
- [x] Montar a imagem Docker com os 4 projetos e verificar que os 12 alvos importam e executam (21/11, `contextlab-tcc-avaliador:1`, no SSD em `experimento-tcc/`)
- [x] Escrever os testes de referência dos 12 alvos (21/11: 129 casos, todos passam no original)
- [x] Implementar os defeitos (até 36) e as testemunhas (21/11: 20 defeitos, todos elegíveis no `contextlab validate`)
- [x] Escrever o manifesto principal (21/11: `gpt-6.2-sol`, esforço `medium`; visão A do bump-my-version caiu para 82 mil caracteres)
- [x] Decidir a regra de repetição por falha de infraestrutura (uma repetição, motivo registrado; texto na 6.1.3)
- [x] Implementar a repetição no ContextLab (22/11: `run --resume` repete uma vez; motivo em `retry`/`evaluation_retry`)
- [x] Decidir se dublês de dependências são aceitos na revisão (aceitos e marcados; texto na 6.2.4)
- [x] Implementar a marcação de dublês no `review` (22/11: `--dependency-doubles`, só marca, não reprova)
- [x] "Python 3.11+" no enunciado × imagem 3.12: mantido no protocolo congelado e registrado no cap. 5 (seção do enunciado)
- [x] Rodar o piloto final e congelar (22/11: piloto 12 gerações, 11 aprovadas; lock 49dd66a5; ContextLab v0.1.0)
- [x] Executar as 108 gerações, revisar e analisar (22/11: 108 observáveis, 0 infraestrutura; 85 aprovadas após revisão; 132/132 defeitos detectados e atribuídos; relatório em `coleta/lote-principal/report.md`)
- [x] Redigir resultados e discussão; reescrever resumo e considerações finais (22/11)

## Depois da coleta

- [x] Publicar manifesto, referências, defeitos e relatório no repositório do ContextLab (pasta `experimento-tcc`)
- [x] Nota de rodapé para a página Experimento do site (Resultados da QP1)
