> Registro histórico: situação até 20/11/2026, antes do piloto final e da coleta. O estado atual está em [STATUS.md](../STATUS.md). Trechos abaixo citam pendências já resolvidas.

# Situação e próximos marcos

Atualizado em 20/11/2026. A narrativa das etapas anteriores está em
[STATUS_ATE_2026-11-15.md](STATUS_ATE_2026-11-15.md).

## Protocolo vigente

**4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108
tentativas de geração.** São doze funções, 9 gerações por função, 27 por projeto
e 36 por estratégia. Piloto e avaliação posterior não entram nesse total. A
decisão está em [REVISAO_PROTOCOLO_2026-10-18.md](../REVISAO_PROTOCOLO_2026-10-18.md).

A comparação é entre L, R e A, com modelo, versão e configuração do Codex
fixados. Outros agentes ficam para trabalhos futuros. As conclusões serão
exploratórias, pareadas por função e limitadas à configuração avaliada.

| Categoria | Projeto | Versão | Alvos |
|---|---|---|---|
| Aplicação (web) | Fava | 1.30.16 | `calculate_budget`, `group_entries_by_account`, `find_insert_position` |
| Aplicação (linha de comando) | bump-my-version | 1.8.1 | `VersionConfig.parse`, `serialize`, `SCMConfig.get_version_from_tag` |
| Biblioteca | python-dotenv | 1.2.4 | `parse_value`, `parse_variables`, `resolve_variables` |
| Biblioteca | python-stdnum | 2.2 | `br.cpf.validate`, `isbn.validate`, `es.nif.validate` |

## Regra de redação do TCC

O texto acadêmico deve estar pronto para leitura pelo orientador: apresenta o
estudo, a amostra, as escolhas e os procedimentos, sem comentários sobre o
andamento da escrita ou da implementação. Pendências, verificações ainda não
realizadas e decisões provisórias ficam em `docs/`. Evitar no PDF expressões
como "ainda não verificado" e "validação pendente".

Essa redação não transforma uma pendência em execução concluída. Se a preparação
ou o experimento exigirem mudanças, atualizar o TCC conforme os procedimentos e
os dados efetivos e registrar o motivo aqui.

A escrita deve ser acadêmica e compreensível: frases diretas, termos técnicos
explicados quando introduzidos, cada decisão ligada ao objetivo do experimento e
exemplos quando ajudarem a entender um critério.

## Onde estamos

- **Texto.** As 22 anotações do orientador de 07/11 foram aplicadas (commit
  `6c5c474`). O TCC tem sete capítulos; o sexto, "Protocolo experimental", reúne
  execução, QP1, QP2, QP3, comparação, discussão e limitações (seções 6.1 a 6.7). Resumo, capítulo 6 e
  considerações finais estão no futuro e serão reescritos com os resultados.
- **ContextLab.** Funcional de ponta a ponta, com 185 testes aprovados. O comando
  `serve` abre um visualizador web somente leitura das tentativas (resultados,
  tokens, custo estimado, contexto, consultas e testes gerados), traz a
  documentação do instrumento com diagramas e exporta a página em um arquivo. O fluxo
  completo com Codex e Docker foi exercitado nos projetos didáticos (câmbio e
  OrçaAPI), que estão fora da amostra.
- **Piloto didático de 16/11.** Lote `20261116-003341-b0cff9` no OrçaAPI, com
  Codex 0.169.0, `gpt-6.1-sol`, Docker, duas funções, L/R/A e três repetições:
  18 gerações, todas aprovadas após revisão registrada em nome do autor. Na
  função de cálculo, as nove suítes detectaram os três defeitos controlados. Em
  L, sem ver as políticas de desconto e frete, o agente as substituiu por
  dublês em parte dos testes; em R e A usou as regras reais. Fora da amostra;
  não é resultado do experimento. Os lotes de 02/11 foram arquivados em
  `.build/orcaapi/runs-anteriores-2026-11-02/`.
- **Amostra.** Os quatro projetos foram analisados estaticamente nas revisões
  fixadas. Nada foi instalado nem executado: faltam imagem de avaliação, testes
  de referência, defeitos e manifesto principal.
- **Coleta principal.** Não iniciada.

## Decisões de 20/11/2026

- O wger saiu da amostra e foi substituído pelo bump-my-version 1.8.1, uma
  aplicação de linha de comando. O Fava continua como aplicação web. Os três
  alvos novos têm R diferente de L, e a amostra passa a ter 10 de 12 alvos nessa
  condição. Motivos, triagem de 14 candidatas e medições:
  [SUBSTITUICAO_WGER_2026-11-20.md](../SUBSTITUICAO_WGER_2026-11-20.md). TCC,
  bibliografia e plano de avaliação foram atualizados.

## Decisões de 15/11/2026

- Até três defeitos por função; a quantidade de cada função sai do piloto.
- O contraste R–L é apresentado com os doze alvos e também só com os alvos em
  que R entrega conteúdo além de L.
- O enunciado comum informa os limites de conteúdo e de consultas e avisa que
  ultrapassá-los encerra a sessão. O encerramento em si não mudou.
- No Fava, `calculate_budget_children` e `CounterInventory.reduce` deram lugar a
  `group_entries_by_account` e `find_insert_position`, porque nos dois primeiros
  R coincidia com L. A amostra ficou com 8 de 12 alvos com R diferente de L
  (10 de 12 após a troca do wger em 20/11).
- Repositório público `github.com/lsprdev/contextlab` (MIT), publicado em
  21/11 com o histórico do instrumento: código e projetos didáticos agora;
  manifesto, referências, defeitos e resultados depois da coleta. O código dos
  quatro projetos não é copiado. `contextlab/` e `projects/` saíram deste
  repositório; alterações no instrumento são feitas só lá, e o TCC citará a
  *tag* da versão usada na coleta.

- **QP3 (16/11).** O autor decidiu explicitar uma terceira pergunta: se alguma
  estratégia obtém suítes aprovadas, capazes de detectar os defeitos, com menor
  consumo de tokens e menor custo. A medida é o esforço por suíte aprovada, em
  tokens e, quando apurado, em custo (seção 6.4). A redação das perguntas foi
  revisada pelo orientador na versão anterior: avisá-lo do acréscimo.

Motivos e medições: [ANALISE_2026-11-15.md](../ANALISE_2026-11-15.md).

## Pendências

Decisões e ajustes:

1. Regra de repetição por falha de infraestrutura: decidida em 21/11 (uma
   repetição quando a falha não é atribuível ao agente, com motivo registrado e
   registro original preservado; texto na seção 6.1.3). Implementada no
   ContextLab em 22/11 (`run --resume`).
2. Citação de Arcuri e Briand na seção 6.5: a frase foi reescrita em 16/11 para
   citar o artigo pela necessidade de repetições, em redação afirmativa. Falta
   reler o artigo para confirmar a formulação.
3. Quadro "critério de aceitação → evidência" no capítulo do ContextLab.
4. Cálculo de custo, totais por estratégia, categorias de cache e raciocínio e
   contraste R–L restrito. O visualizador já estima o custo por tarifas de API
   (`precos.json`), por tentativa e por estratégia, e o custo por suíte
   aprovada; falta levar isso ao relatório exportado e tratar o R–L restrito.
5. O enunciado diz "Python 3.11+"; a imagem de avaliação usa Python 3.12.
6. Orientador avisado em 21/11 da QP3, da troca dos dois alvos do Fava e da
   substituição do wger pelo bump-my-version.
7. Criar a *tag* do ContextLab usada na coleta e citá-la no TCC (repositório
   publicado em 21/11, licença MIT).
8. Dublês de dependências: decidido em 21/11 que são aceitos e marcados na
   revisão, para análise separada (texto na seção 6.2.4). Implementado em 22/11
   como `--dependency-doubles` no `review`. A função-alvo continua sem simulação.

## Próximos marcos

1. Imagem Docker única montada em 21/11 (`contextlab-tcc-avaliador:1`, Python
   3.12.11, dependências com versões exatas). Os doze alvos importam e executam
   nela sem rede, a partir dos clones nas revisões fixadas. Área de trabalho no
   SSD externo: `/Volumes/SANDISK I/experimento-tcc/` (README próprio).
2. Escrever os testes de referência dos doze alvos.
3. Implementar os defeitos e suas testemunhas.
4. Escrever o manifesto principal, com os arquivos incluídos de cada projeto, e
   fixar modelo e versão do Codex.
5. Resolver as pendências que exigem código.
6. Rodar o piloto com código, imagem, limites e modelo finais, em alvos externos
   à amostra. Qualquer mudança no ContextLab ou na imagem depois disso obriga a
   repetir o piloto.
7. Validar referências e defeitos, revisar com o orientador e congelar.
8. Executar as 108 gerações, revisar as suítes e analisar.
9. Redigir resultados e discussão; reescrever resumo e considerações finais.

## Documentos

| Documento | Conteúdo |
|---|---|
| [PLANO_AVALIACAO_FUNCOES.md](../PLANO_AVALIACAO_FUNCOES.md) | Casos, fontes e defeitos candidatos dos doze alvos |
| [REGISTRO_EXPERIMENTAL.md](../REGISTRO_EXPERIMENTAL.md) | Dados a preservar por tentativa |
| [ANALISE_2026-11-15.md](../ANALISE_2026-11-15.md) | Verificação do texto, das fontes e do instrumento; achados e decisões |
| [SUBSTITUICAO_WGER_2026-11-20.md](../SUBSTITUICAO_WGER_2026-11-20.md) | Troca do wger pelo bump-my-version: triagem e medições |
| [REVISAO_PROTOCOLO_2026-10-18.md](../REVISAO_PROTOCOLO_2026-10-18.md) | Decisão que definiu a matriz de 108 |
| [historico/](./) | Etapas concluídas: seleção dos projetos, revisões do orientador, exercícios didáticos, verificações e justificativa das fontes |

Registros locais de pilotos e verificações ficam fora do Git: `.build/` aqui e
`runs/` e `projects/*/runs/` no clone `~/Code/contextlab`.
