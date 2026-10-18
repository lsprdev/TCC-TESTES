# Verificação do protocolo de 108 gerações

Atualização de 18/10/2026. Esta verificação cobre texto, documentação e regras do
instrumento; não executa a coleta principal nem chama agentes reais.

## Coerência do protocolo

- Matriz: **4 projetos × 3 funções × 1 agente Codex × 3 estratégias × 3 repetições = 108 tentativas**.
- Distribuição: 12 funções distintas, 9 gerações por função, 27 por projeto e 36 por estratégia.
- Resumo/abstract, introdução, metodologia, artefato, experimentos, planejamento,
  trabalhos relacionados e conclusão alinhados ao Codex com modelo/configuração fixados.
- Outros agentes incluídos em trabalhos futuros; limites de generalização e
  dependência entre repetições mantidos explícitos.
- README, AGENTS, status, guias do ContextLab, piloto genérico e modelo de evidências atualizados.
- Registros anteriores e comentários do orientador preservados com aviso histórico;
  suas contagens originais não descrevem o protocolo vigente.

## Clareza da terminologia

- “Sanitizado” e “sanitização” foram substituídos no texto acadêmico por descrições
  dos materiais permitidos e por “preparação do repositório”. Resumo, abstract,
  capítulos, apêndices e guias atuais foram alinhados.
- A metodologia resume as exclusões; a seção “Preparação do repositório” detalha
  as regras, comuns às três estratégias. Em A, o Codex escolhe o que consultar.
- O identificador técnico `docs_sanitized` foi preservado e explicado no guia do
  ContextLab. Os registros históricos mantêm sua redação original.
- A revisão de redação mantém o protocolo de 108 gerações e não altera o código
  Python. A exigência de pedidos explícitos para commit e push está em `AGENTS.md`.

## Organização dos registros do experimento

- O conteúdo do antigo Apêndice A foi transferido para
  [REGISTRO_EXPERIMENTAL.md](REGISTRO_EXPERIMENTAL.md), como documentação operacional.
  Os oito grupos da tabela foram preservados integralmente.
- A inclusão do apêndice e seu arquivo LaTeX foram removidos. README, guia de
  contribuição e status refletem a organização atual; os capítulos mantêm os
  procedimentos e as métricas do estudo.
- O sumário e a última página foram conferidos após a compilação. O PDF termina
  nas referências, sem entrada de apêndice no sumário.

## Verificação técnica

- **119 testes Python aprovados** pelo comando `python -m pytest -q -p no:cacheprovider`,
  executado em `contextlab/` com o ambiente virtual de verificação na atualização
  do protocolo. A suíte não foi repetida nesta revisão de redação, sem mudanças Python.
- Testes conferem a matriz, pareamento, sorteio dos blocos, sementes, congelamento,
  rejeição dos desenhos anteriores e evidências de piloto apenas Codex em L/R/A.
- As restrições de Docker, revisão nominal, referências e integridade dos locks
  continuam vigentes. Registros simulados nos testes não substituem evidência experimental.
- Após a transferência do apêndice para `docs/`, `make pdf` concluiu e gerou
  `pdf/TCC-IFC.pdf` com 32 páginas. O log final não
  apresenta citações/referências indefinidas nem caixas excedendo as margens.
- Revisão visual do resumo, abstract, sumário, tabela da matriz e trabalhos futuros.
  A transição para as referências encerra o último parágrafo antes da mudança de fonte.
  Nesta revisão de redação, também foram conferidas as páginas da metodologia e
  da seção de preparação do repositório.
- Links locais conferidos e 20 chaves de citação resolvidas na bibliografia;
  nenhuma referência às matrizes antigas permanece nos arquivos LaTeX.
- `git diff --check` sem erros de whitespace.
- Os avisos remanescentes são de depreciação de `brazil` no Babel e de
  `\settocpreprocessor` na classe memoir, já presentes antes desta alteração.

A revisão anterior está em [historico/VERIFICACAO_2026-10-11.md](historico/VERIFICACAO_2026-10-11.md).
Os registros do piloto e os limites operacionais estão em
[contextlab/docs/VERIFICACAO.md](../contextlab/docs/VERIFICACAO.md).
