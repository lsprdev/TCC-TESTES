# Verificação do protocolo de 108 gerações

Registro iniciado em 18/10/2026, com atualizações datadas abaixo. As verificações
cobrem texto, documentação e regras do instrumento; não executam a coleta
principal nem chamam agentes reais.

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
  [REGISTRO_EXPERIMENTAL.md](../REGISTRO_EXPERIMENTAL.md), como documentação operacional.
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

A revisão anterior está em [historico/VERIFICACAO_2026-10-11.md](VERIFICACAO_2026-10-11.md).
Os registros do piloto e os limites operacionais estão em
[contextlab/docs/VERIFICACAO.md](https://github.com/lsprdev/contextlab/blob/main/docs/VERIFICACAO.md).

## Redação da seleção planejada — 18/10/2026

Registro da primeira redação dessa seleção. As expressões de acompanhamento no
texto acadêmico foram substituídas na revisão editorial registrada a seguir.

- A metodologia passou a apresentar Fava 1.30.16, wger 2.7, python-dotenv 1.2.4
  e python-stdnum 2.2, com três funções ou métodos por projeto. Os doze nomes e
  caminhos foram conferidos nas fontes já consultadas; não houve execução desses alvos.
- As tabelas descrevem uma seleção planejada, sujeita à validação técnica.
  Instalação, importações, referências, métricas e integração com o ContextLab
  permanecem pendentes. Nenhum dos projetos foi clonado ou instalado nesta revisão.
- A composição de duas aplicações e duas bibliotecas e seus limites de validade
  externa foram incorporados ao texto. Runeson e Höst (2009), seção 5.2.3,
  fundamentam o conceito; a composição da amostra é uma decisão deste estudo.
- Foram acrescentadas cinco referências: quatro fontes de código com revisão
  identificada e o artigo sobre validade. As **25 chaves citadas** resolvem na
  bibliografia, sem chaves duplicadas.
- README, status e catálogos foram alinhados à redação. A matriz continua com
  **108 tentativas**; nenhum resultado experimental foi acrescentado.
- `make pdf` gerou o PDF atual com **35 páginas**. Foram conferidos visualmente
  o sumário, a matriz, as tabelas de projetos e alvos, as pendências de validação,
  as ameaças e as novas referências. O log final não apresenta citações ou
  referências indefinidas nem caixas excedendo as margens.
- A suíte Python não foi repetida, pois não houve alteração no instrumento.
  `git diff --check` passou; permanecem apenas os avisos de depreciação do Babel
  e da classe memoir já registrados acima.

## Separação entre redação acadêmica e acompanhamento — 18/10/2026

- A metodologia apresenta diretamente a amostra, as versões e as doze funções
  selecionadas. Foram retirados os avisos de seleção provisória, validação
  pendente e verificações ainda não realizadas, inclusive das legendas.
- A seção inicial do artefato passou a se chamar “Arquitetura e funcionamento”.
  A descrição trata da interface e da separação entre geração e avaliação;
  o estado da validação do adaptador está em [STATUS.md](../STATUS.md).
- As referências bibliográficas mantêm fontes, revisões e datas de acesso;
  as notas sobre pendências de congelamento foram transferidas para o acompanhamento.
- A regra editorial do autor foi registrada em [STATUS.md](../STATUS.md#regra-de-redação-do-tcc)
  e indicada no README. Os catálogos foram alinhados à nova redação.
- Critérios de validação, piloto, limites de interpretação e tratamento de
  falhas permanecem no TCC como conteúdo metodológico. Não foram acrescentadas
  afirmações de experimentos concluídos ou resultados obtidos.
- `make pdf` concluiu com **35 páginas**, sem citações/referências indefinidas
  nem caixas excedendo as margens. Foram conferidos visualmente sumário,
  seleção e tabelas, arquitetura, critérios de isolamento e referências.
  As **25 chaves citadas** continuam resolvidas, sem duplicações.
- `git diff --check` passou. O instrumento não foi alterado e a suíte Python
  não foi repetida; permanecem somente os avisos de depreciação já documentados.

## Critérios de avaliação das doze funções — 22/10/2026

- O capítulo de experimentos passou a explicar o oráculo de teste, a construção
  das referências e os comportamentos examinados em cada alvo. As seções ligam
  resultados esperados, asserções e defeitos controlados, com um exemplo numérico
  do cálculo de porções. A definição de oráculo usa Barr et al. (2015), já citado.
- A [ficha de cada função](../PLANO_AVALIACAO_FUNCOES.md) registra casos, expectativas,
  fontes por revisão e uma alteração candidata. Foram consultados arquivos públicos
  de código e testes, incluindo exemplos executáveis. Não houve clonagem,
  instalação ou execução dos quatro projetos, nem implementação dos defeitos.
- As questões de prefixo de conta no Fava e de zero/ausência no wger estão nas
  fichas como pontos a resolver. Não foram apresentadas como defeitos confirmados.
  Os candidatos não constituem inventário aceito ou quantidade final de defeitos.
- A matriz continua com 108 gerações. Referências e testemunhas ficam fora da
  geração e das métricas da suíte gerada. As alterações propostas se restringem
  ao corpo focal e precisam de evidência de falha comportamental antes de serem
  aceitas; as dependências originais são preservadas.
- README, status e guia de registros apontam para o novo plano. A preferência
  por escrita formal, direta e conectada foi registrada na regra de redação.
  As pendências operacionais permanecem em `docs/`.
- `make pdf` gerou **38 páginas**. Foram conferidos visualmente o sumário, todo o
  capítulo de experimentos e a transição para as ameaças à validade. O log final
  não apresenta citações/referências indefinidas nem caixas excedendo as margens;
  permanecem apenas os avisos de depreciação do Babel e da classe memoir.
- As **25 chaves citadas** resolvem na bibliografia, sem duplicações. As doze
  fichas têm identificadores distintos, e os links locais dos documentos
  atualizados foram conferidos. `git diff --check` passou.
- O código do ContextLab não foi alterado; a suíte Python não foi repetida.
  Esta revisão não produz resultados das 108 gerações.

## Organização por projeto e tutorial de câmbio — 01/11/2026

- `projects/cambio/` reúne aplicação interativa, testes, entrega didática e
  `contextlab.json`. A interface do instrumento permite cadastrar por nome,
  inspecionar plano/contexto e consultar tentativas em tabela, mantendo os
  comandos por manifesto para a matriz principal.
- O README do ContextLab foi reduzido, e o conteúdo detalhado foi preservado em
  [USO_POR_MANIFESTO.md](https://github.com/lsprdev/contextlab/blob/main/docs/USO_POR_MANIFESTO.md). O
  [primeiro tutorial](https://github.com/lsprdev/contextlab/blob/main/docs/PRIMEIRO_PROJETO.md) explica função,
  estratégias, JSON, execução e revisão. README geral, AGENTS e status foram atualizados.
- Os exemplos internos passaram para `contextlab/tests/fixtures/`; o exemplo
  independente de loja foi arquivado em `docs/historico/exemplos/loja/`.
  Fontes, testes e resultados históricos foram preservados. Locks anteriores
  precisam de seus caminhos e ambiente originais para reprodução.
- **131 testes do ContextLab e 32 da aplicação passaram**. O menu foi exercitado
  em terminal, a integração HTTP real foi conferida para as duas moedas e uma
  entrega didática passou nos três testes, permanecendo com revisão pendente.
  Detalhes e limites estão no [registro do instrumento](https://github.com/lsprdev/contextlab/blob/main/docs/VERIFICACAO.md).
- O capítulo do artefato descreve a interface por projeto e usa a conversão de
  câmbio como exemplo de asserção comportamental. A matriz permanece em **108**,
  com os quatro projetos escolhidos; o exercício autoral está fora da amostra.
- `make pdf` gerou **38 páginas**, sem referências/citações indefinidas ou caixas
  excedendo as margens. Foram inspecionadas visualmente a arquitetura, a seção
  didática e a transição para o capítulo de experimentos. Permanecem os dois
  avisos conhecidos de depreciação do Babel e da classe memoir.
- Links locais de 15 documentos conferidos; as 25 chaves citadas resolvem na
  bibliografia, sem duplicações. `git diff --check` passou. Ambientes, caches,
  arquivos de instalação e novos resultados permanecem ignorados pelo Git.
