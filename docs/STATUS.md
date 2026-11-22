# Situação e próximos marcos

Atualizado em 22/11/2026. As etapas anteriores estão em
[historico/STATUS_ATE_2026-11-20.md](historico/STATUS_ATE_2026-11-20.md) e
[historico/STATUS_ATE_2026-11-15.md](historico/STATUS_ATE_2026-11-15.md).

## Protocolo executado

**4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108
tentativas de geração**, conforme a
[decisão de 18/10](REVISAO_PROTOCOLO_2026-10-18.md).

| Categoria | Projeto | Versão | Alvos |
|---|---|---|---|
| Aplicação (web) | Fava | 1.30.16 | `calculate_budget`, `group_entries_by_account`, `find_insert_position` |
| Aplicação (linha de comando) | bump-my-version | 1.8.1 | `VersionConfig.parse`, `serialize`, `SCMConfig.get_version_from_tag` |
| Biblioteca | python-dotenv | 1.2.4 | `parse_value`, `parse_variables`, `resolve_variables` |
| Biblioteca | python-stdnum | 2.2 | `br.cpf.validate`, `isbn.validate`, `es.nif.validate` |

Configuração congelada: `gpt-6.2-sol`, esforço de raciocínio `medium`,
`codex-cli 0.170.0`, imagem de avaliação
`sha256:5fae9b0d2ee1…` (Python 3.12.11, pytest 8.4.2, coverage 7.10.7), limites
de 30 mil caracteres, 20 consultas, 300 s de geração e 60 s de avaliação.
ContextLab na *tag* `v0.1.0`. Lock `principal.lock.json`, `lock_hash 49dd66a5…`.

## Regra de redação do TCC

O texto acadêmico deve estar pronto para leitura pelo orientador: apresenta o
estudo, a amostra, as escolhas e os procedimentos, sem comentários sobre o
andamento da escrita ou da implementação nem frases de insuficiência. Pendências
e decisões provisórias ficam em `docs/`. A escrita deve ser acadêmica e
compreensível: frases diretas, termos técnicos explicados quando introduzidos e
cada decisão ligada ao objetivo do experimento.

## Onde estamos

- **Coleta concluída (22/11).** Piloto final com 12 gerações em alvos externos
  (11 aprovadas), congelamento e 108 tentativas na ordem sorteada: todas
  observáveis, nenhuma falha de infraestrutura e nenhuma repetição. Três
  tentativas de A atingiram o limite de contexto. A execução levou cerca de 1h40.
- **Resultados.** Suítes aprovadas: L 30/36, R 25/36, A 30/36. Cobertura focal
  de 100% e detecção em 132/132 pares suíte–defeito. Média de tokens de entrada
  por tentativa com medição: L 23,8 mil (36), R 23,7 mil (36), A 77,0 mil (33).
  O custo estimado a preços de API para as 105 sessões medidas soma cerca de US$ 4,47,
  piso para a coleta. Por suíte aprovada, L US$ 0,044, R US$ 0,054 e A pelo menos
  US$ 0,060, em valores arredondados.
- **Texto.** Capítulo 6 ("Avaliação experimental") com resultados da QP1 a QP3,
  comparação e discussão por função e por estratégia; resumo, abstract e
  considerações finais reescritos; capítulos no passado; capa como Trabalho de
  Conclusão de Curso, dezembro de 2026. Revisão de consistência feita em 22/11.
- **ContextLab.** *Tag* `v0.1.0` usada na coleta. Material do experimento
  publicado em `experimento-tcc/` no repositório público e na página Experimento
  de [contextlab.lspr.dev](https://contextlab.lspr.dev).

## Decisões de 21 e 22/11/2026

- Falha de infraestrutura: uma repetição, com motivo registrado e registro
  original preservado (seção 6.1.3). Implementada como `run --resume`; não foi
  necessária na coleta.
- Dublês de dependências: aceitos e marcados na revisão (`--dependency-doubles`).
  Três suítes aprovadas os usaram, todas em L, em `group_entries_by_account`.
- O enunciado informa "Python 3.11+", e a imagem usa 3.12.11. Registrado em
  `artefato.tex` como compatível.
- Custo monetário como cenário de preço de API (`precos.json`, tarifas de
  22/11), pois a coleta usou assinatura.
- Arcuri e Briand relidos na versão ICSE 2011 (a versão STVR 2014 está
  bloqueada): a seção 6.5 cita a recomendação de mil execuções e justifica as
  três repetições pelo consumo do modelo e pela revisão humana.

## Próximos marcos

1. Enviar o PDF ao orientador e aplicar suas anotações.
2. Entrega final (prazo por volta de 10/12).
3. Preparar a apresentação, se houver banca.

## Documentos

| Documento | Conteúdo |
|---|---|
| [PLANO_AVALIACAO_FUNCOES.md](PLANO_AVALIACAO_FUNCOES.md) | Casos, fontes e defeitos candidatos dos doze alvos |
| [REGISTRO_EXPERIMENTAL.md](REGISTRO_EXPERIMENTAL.md) | Dados a preservar por tentativa |
| [ANALISE_2026-11-15.md](ANALISE_2026-11-15.md) | Verificação do texto, das fontes e do instrumento; achados e decisões |
| [SUBSTITUICAO_WGER_2026-11-20.md](SUBSTITUICAO_WGER_2026-11-20.md) | Troca do wger pelo bump-my-version: triagem e medições |
| [REVISAO_PROTOCOLO_2026-10-18.md](REVISAO_PROTOCOLO_2026-10-18.md) | Decisão que definiu a matriz de 108 |
| [historico/](historico/) | Etapas concluídas |

Os dados da coleta ficam no SSD externo (`/Volumes/SANDISK I/experimento-tcc/`)
e a versão publicável em `experimento-tcc/` no repositório do ContextLab.
