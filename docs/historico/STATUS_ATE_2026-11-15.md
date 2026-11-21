> Registro histórico: situação e narrativa do trabalho até 15/11/2026. O estado atual está em [STATUS.md](../STATUS.md). Trechos abaixo citam alvos, contagens e pendências já superados.

# Situação e próximos marcos

Atualizado em 15/11/2026. O protocolo vigente é **4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108 tentativas de geração**. São doze funções distintas, 9 gerações por função, 27 por projeto e 36 por estratégia. Cada entrega pode conter vários casos de teste; piloto e avaliação posterior não entram nesse total.

A comparação é entre L, R e A com modelo, versão e configuração do Codex fixados. Outros agentes, como Claude Code, ficam para trabalhos futuros. As conclusões serão exploratórias, pareadas por função e limitadas à configuração avaliada. Consulte a [decisão de 18/10](../REVISAO_PROTOCOLO_2026-10-18.md).

## Regra de redação do TCC

Por orientação do autor, o texto acadêmico deve estar pronto para leitura pelo orientador: apresentar o estudo, sua amostra, escolhas e procedimentos, sem comentários sobre o andamento da escrita ou da implementação. Pendências, verificações ainda não realizadas e decisões provisórias ficam em `docs/`. Evitar no PDF expressões de acompanhamento como “ainda não verificado”, “validação pendente” e “referências de partida”.

As escolhas são descritas diretamente, e os procedimentos mantêm a sequência metodológica do estudo. Essa redação não transforma uma pendência em execução concluída ou resultado obtido. Se a preparação ou o experimento exigirem mudanças, atualizar o TCC conforme os procedimentos e os dados efetivos, registrando os motivos aqui.

A escrita deve ser acadêmica e compreensível: preferir frases diretas, explicar termos técnicos quando introduzidos e ligar cada decisão ao objetivo do experimento. Usar exemplos quando ajudarem a entender um critério. A formalidade não deve acrescentar palavras difíceis, repetições ou etapas de raciocínio que o leitor precise deduzir sozinho.

## Estado do texto e do instrumento

- Em 15/11, foram aplicadas as 22 anotações do orientador no PDF `revisado/2026-11-07-corr4.pdf`. Principais mudanças: os antigos capítulos 6 e 7 foram unidos em **Protocolo experimental**, com seis seções alinhadas à estrutura sugerida para a versão final (execução, QP1, QP2, comparação, discussão, limitações); `planejamento.tex` passou a conter a seção 6.6; Ferrer e Chicano (2026) entrou como sétimo trabalho relacionado; CATGen passou a ser citado pela publicação na PACMSE/ISSTA; a metodologia distingue problema científico e problema de design e descreve o que é reproduzível; o TCC cita o repositório público `https://github.com/lsprdev/contextlab`.
- Pendências abertas por essa revisão: (1) publicar o código e o README no repositório citado, que ainda está vazio; (2) confirmar o limite de **até três defeitos por função**, redigido para responder ao pedido de quantificação e ainda não decidido no plano de avaliação; (3) confirmar a regra de apresentar o contraste R–L também restrito aos alvos em que os pacotes diferem; (4) o título "Resultados e Discussão", sugerido pelo orientador, fica para quando houver dados.
- A [análise geral de 15/11](../ANALISE_2026-11-15.md) registra a verificação do texto, das fontes e do ContextLab, os problemas encontrados e as perguntas em aberto. Principais achados: R coincide com L em seis dos doze alvos; o limite de contexto pode encerrar tentativas de A sem que o agente o conheça; a citação de Arcuri e Briand precisa de ajuste; há lacunas entre o texto e o código (repetição por infraestrutura, custo, contraste R–L restrito). Decisões do autor em 15/11: confirmados o limite de até três defeitos por função e o contraste R–L restrito aos alvos com diferença; o enunciado comum passou a informar os limites de conteúdo e de consultas (implementado, 173 testes); trocados dois alvos do Fava em que R coincidia com L: `calculate_budget_children` e `CounterInventory.reduce` deram lugar a `group_entries_by_account` e `find_insert_position`, que dependem de `get_entry_accounts`, definida em outro arquivo. A troca seguiu critério técnico (dependência direta em outro arquivo, teste com objetos em memória, ramificações), verificado com o ContextLab sobre a revisão fixada e sem gerar testes com o Codex. A amostra passa a ter 8 de 12 alvos com R diferente de L; wger e python-dotenv não oferecem substitutos isoláveis e ficam como estão. Metodologia, capítulo 6 e fichas do plano de avaliação foram atualizados. O caminho `auth_file` do câmbio passou a usar `~`.
- A [revisão de 02/11 para a cópia do orientador](PLANO_REVISAO_TCC_2026-11-02.md#aplicação-da-revisão) foi aplicada ao resumo/abstract e aos oito capítulos. O ContextLab é descrito como instrumento existente, com fluxo, comandos, configuração, avaliação, revisão e exemplos didáticos. Os experimentos permanecem no futuro, sem incorporar resultados dos pilotos. O cronograma administrativo foi preservado no documento de revisão.
- Texto acadêmico, resumo/abstract e documentação seguem a matriz de 108.
- A redação usa “preparação do repositório” e explica os materiais permitidos e excluídos. Essa preparação é comum a L/R/A; em A, o Codex escolhe o que consultar na visão preparada, composta por arquivos virtuais.
- A lista de dados por tentativa está em [REGISTRO_EXPERIMENTAL.md](../REGISTRO_EXPERIMENTAL.md), como documentação operacional. O antigo Apêndice A foi retirado do PDF; os procedimentos e as métricas permanecem nos capítulos.
- A apuração de [tokens e custos dos pilotos do OrçaAPI](COMPARACAO_MODELOS_ORCAAPI.md#tokens-e-custos-o-que-está-implementado) confirmou entrada/saída no CSV e cache/raciocínio nos registros brutos. O cálculo monetário automático ainda não está implementado: faltam modalidade de cobrança, tarifas com fonte/data, categorias de tokens nos relatórios e custos por geração/estratégia/suíte aprovada. O TCC descreve a apuração como procedimento de análise pelo pesquisador; uma automação futura poderá apoiá-la. O cenário de API documentado foi calculado separadamente e não representa despesa efetiva.
- A interface é `contextlab`, também acessível por `python -m contextlab`. O diretório `contextlab/` contém o instrumento e seus testes; `projects/cambio/` contém a aplicação de aprendizado. O capítulo do artefato descreve a arquitetura e o funcionamento.
- O adaptador Codex ainda precisa ser validado com a versão, o modelo, as ferramentas e as credenciais do ambiente da coleta principal. A demonstração com saídas autorais fixas verifica o instrumento e não constitui resultado do agente.
- A fase `main` valida quatro projetos, três alvos por projeto, somente Codex, L/R/A, três repetições e avaliação Docker. Sorteia os blocos de função/repetição e as estratégias dentro deles.
- O congelamento exige evidências de piloto do Codex nas três estratégias, com o mesmo modelo, limites, versão, ambiente e implementação, além de validação das referências e revisão nominal.
- A coleta principal ainda não foi executada. Os exemplos didáticos e o piloto anterior não são resultados das 108 gerações. Os quatro projetos escolhidos para preparação estão na tabela abaixo; elegibilidade técnica, funções, revisões e configuração do modelo ainda precisam ser validadas e congeladas.
- A pesquisa de candidatos reúne [26 projetos, versões consultadas e funções para inspeção](PROJETOS_CANDIDATOS.md). O catálogo apoia a escolha do autor; instalação, testes e integração desses candidatos com o ContextLab ainda não foram validados.
- O levantamento foi ampliado com [dez aplicações com regras de negócio](APLICACOES_CANDIDATAS.md), incluindo revisões fixadas para consulta e limitações de preparação. O autor escolheu Fava e wger e delegou a escolha das duas bibliotecas; foram escolhidas python-dotenv e python-stdnum. Permanecem quatro projetos e 108 gerações, com alvos ainda provisórios.
- A [metodologia](../../texto/capitulos/metodologia.tex) apresenta diretamente os quatro projetos, suas versões e as doze funções selecionadas. O estado da validação fica neste documento: a inspeção confirmou a presença e permitiu descrever o comportamento dos alvos, mas instalação, testes de referência e integração com o ContextLab ainda não foram verificados para eles.
- O capítulo de [experimentos](../../texto/capitulos/experimentos.tex) explica os resultados esperados, os comportamentos avaliados nas doze funções e a relação entre asserções, aprovação e detecção de defeitos. O [plano de avaliação por função](../PLANO_AVALIACAO_FUNCOES.md) registra casos, fontes fixadas e uma alteração candidata por alvo. Os casos não foram executados; as alterações não foram implementadas nem aceitas no inventário. Não houve clonagem ou instalação dos projetos nesta etapa.
- A inspeção identificou questões de interpretação na seleção por prefixo de contas do Fava (alvo retirado em 15/11) e no tratamento de zero e ausência de informação no wger. As fichas documentam essas questões para revisão antes de usar os casos afetados como referência. As alterações propostas ficam no corpo do alvo; cada uma precisará de uma testemunha que passe no original e falhe por comportamento na versão alterada. A quantidade final de defeitos permanece aberta até a validação e o congelamento.
- Nos alvos de Fava e wger, a ausência de consultas diretas a banco ou rede nos corpos inspecionados não comprova independência das dependências de execução. Conferir imports, inicialização e construção dos objetos na preparação.
- As versões de Python, do analisador AST e do coverage usadas no experimento ainda precisam ser definidas e congeladas; a bibliografia identifica as fontes consultadas, sem carregar essa pendência no PDF.
- O capítulo de [ameaças à validade](../../texto/capitulos/planejamento.tex) explicita os limites da composição 2+2 e do recorte de funções isoláveis. Runeson e Höst (2009) foram incluídos na bibliografia para fundamentar o conceito de validade externa; a escolha 2+2 é uma decisão deste estudo, não uma prescrição do artigo.

## Interface por projeto e tutorial de câmbio

A aplicação autoral está em `projects/cambio/`, com menu de consulta de dólar/euro,
conversão e modo sem internet. O guia [Primeiro projeto](https://github.com/lsprdev/contextlab/blob/main/docs/PRIMEIRO_PROJETO.md)
explica configuração, contexto, execução e revisão. O README do instrumento foi
reduzido; o guia completo permanece em `contextlab/docs/USO_POR_MANIFESTO.md`.
Uma [referência de comandos](https://github.com/lsprdev/contextlab/blob/main/docs/COMANDOS.md) reúne a sintaxe de
ambas as interfaces, todas as opções, exemplos e as diferenças entre demonstração,
piloto, avaliação local e Docker. Ela complementa o tutorial com consulta por comando.

`contextlab create NOME` cadastra código já existente em `projects/NOME/`.
`contextlab NOME plan`, `context`, `run`, `runs`, `show`, `review`, `configure` e `setup`
reutilizam o protocolo. Configuração: `contextlab.json`; novos resultados:
`projects/NOME/runs/`. A primeira configuração de câmbio é demo, uma tentativa em
L, com entrega autoral e sem defeitos configurados. Ela não chama o Codex. As
interfaces por projeto atendem demo/pilot; a matriz principal continua conjunta,
com os quatro projetos, 108 gerações e as mesmas regras de aceitação.

`setup` centraliza a preparação da imagem Docker; reutiliza imagens existentes
e constrói a base quando ausente. O cadastro de piloto indica esse próximo
passo. A configuração e a preparação não iniciam gerações. O avaliador continua
criando contêineres temporários somente ao executar testes. Dependências próprias
exigem receita explícita e tag específica; não são inferidas automaticamente.

Loja e Agenda foram movidos de `contextlab/examples/` para
`contextlab/tests/fixtures/`. O exemplo independente está preservado em
`docs/historico/exemplos/loja/`. Nenhum registro histórico em `contextlab/runs/`
foi reescrito. Locks antigos continuam identificando os caminhos e a versão da
implementação da época: para reproduzi-los é preciso restaurar esse ambiente e
esses caminhos, sem editar os locks. As mudanças atuais exigem novos locks e
validação antes de qualquer novo piloto de coleta.

A verificação inicial de 01/11 aprovou 131 testes do instrumento e 32 da aplicação,
conferiu as consultas reais e executou uma entrega didática com três testes.
Ela permanece aguardando revisão e não constitui geração por IA. O registro
detalhado está em [Verificação do ContextLab](https://github.com/lsprdev/contextlab/blob/main/docs/VERIFICACAO.md).
Após acrescentar `setup`, 143 testes do instrumento passaram; a construção e
a reutilização da imagem foram verificadas com Docker real, sem geração por IA.
A implementação anterior à inclusão de `setup` foi guardada localmente para
permitir revisar a demonstração com seu lock original, conforme esse registro.

Depois dessa preparação, o autor executou o piloto Codex/Docker
`20261101-221724-9f63ba/01`, em L, sobre `converter_para_brl`. A entrega teve
29 casos: 28 passaram e um falhou por expectativa numérica incorreta. A suíte
foi reprovada automaticamente, sem revisão humana; não houve falha de
infraestrutura. Não há defeitos configurados nesse exercício. Trata-se de
aprendizado fora da amostra principal, sem comparação entre estratégias.

O `show` agora apresenta resumo, tabela por caso e detalhes das falhas.
`--code` acrescenta a entrega; `--json` exibe a avaliação técnica. O
[guia dos arquivos de saída](https://github.com/lsprdev/contextlab/blob/main/docs/SAIDAS.md) explica a estrutura
dos lotes e propõe uma ordem de leitura. Essa apresentação mantém o critério
de aprovação e as métricas principais existentes; as contagens são diagnósticas.
**151 testes do instrumento passaram** após a mudança, e os 89 arquivos das
runs de câmbio permaneceram idênticos. A implementação usada no piloto foi
preservada em `.build/contextlab-antes-show-casos/` para futura revisão com o
ambiente original; a consulta de resultados funciona com a versão nova.

Por decisão do autor, a preparação das seis funções de python-dotenv e
python-stdnum foi adiada para depois dos exercícios didáticos. O novo
[exercício L/R/A no câmbio](EXERCICIO_CAMBIO_LRA.md), lote
`20261102-020722-a321cd`, executou três gerações reais com a implementação
do commit `ce1ee0f`: R teve 31 casos passando, L teve 23, e A teve 31 passando
e um erro no cálculo da expectativa do próprio teste. L e R aguardam revisão;
A está reprovada. Não houve falha de infraestrutura nem alteração dos registros
anteriores. L e R forneceram o mesmo contexto neste alvo; A fez três consultas.
O segundo projeto de aprendizado é o OrçaAPI, fora da amostra principal.

O [OrçaAPI](ORCAAPI.md) foi implementado com FastAPI e SQLite real. Os 44
testes da aplicação passaram localmente e no Docker; as referências dos dois
alvos e duas entregas autorais passaram pelo avaliador. A suíte do ContextLab
tem 158 testes passando. R acrescenta dependências locais nos dois alvos.
O [piloto de seis tentativas](EXERCICIO_ORCAAPI_LRA.md) (cálculo e HTTP × L/R/A)
foi executado no lote `20261102-174143-7c4081`: HTTP/L foi reprovada por sintaxe;
cálculo/R teve sete casos passando e um falhando por expectativa errada de
frete. Cálculo/A, HTTP/R, cálculo/L e HTTP/A passaram e aguardam revisão.
A reavaliação repetiu os resultados e preservou os 104 arquivos do lote.
O modo HTTP tem contrato e revisão próprios, restritos
ao exercício fora de `main`. Os 148 arquivos de runs anteriores do câmbio
foram preservados; o registro da API documenta a cópia do instrumento anterior
para futuras revisões desses lotes.

A pedido do autor, o [piloto foi repetido com GPT-6.1 Sol](COMPARACAO_MODELOS_ORCAAPI.md),
no lote `20261102-181902-a473e6`. O único parâmetro explícito alterado foi o
modelo. As seis suítes passaram na execução automática, com 26, 31, 33, 20,
17 e 52 casos, respectivamente; todas aguardam revisão. Os 253 arquivos de
runs anteriores foram preservados. Novos lotes do OrçaAPI usam Sol; o câmbio
permanece em Luna, assim como os locks dos lotes anteriores. A comparação é
didática e não altera o compromisso de modelo fixo na coleta principal.

O uso manual revelou que cupom vazio retornava 400. A entrada foi corrigida
para tratar ausência, `null`, texto vazio e somente espaços como sem cupom.
A nova regra tem testes de cálculo e HTTP, incluindo consulta do registro salvo.

A pendência de doctests foi corrigida em 02/11: a preparação comum remove os
comandos, continuações e respostas esperadas das docstrings e da documentação
permitida antes de montar L/R ou disponibilizar os arquivos de A. Preserva
descrições e numeração de linhas e registra a transformação, hashes e tamanhos.
A avaliação continua usando os arquivos originais. A suíte do instrumento
passou com **171 testes**. A curadoria
dos projetos deve conferir outros formatos de exemplos e as exclusões efetivas;
o reconhecimento automático cobre a sintaxe de doctest. Veja o
[registro da verificação](https://github.com/lsprdev/contextlab/blob/main/docs/VERIFICACAO.md#remoção-de-doctests-da-visão-de-geração--02112026).

## Projetos escolhidos para preparação

| Categoria | Projeto | Versão de partida consultada | Contribuição para a amostra |
|---|---|---|---|
| Aplicação | Fava | 1.30.16 | Orçamentos e organização de registros por conta |
| Aplicação | wger | 2.7 | Consistência de ingredientes e composição de refeições |
| Biblioteca | python-dotenv | 1.2.4 | Leitura de configuração, interpolação e precedência de variáveis |
| Biblioteca | python-stdnum | 2.2 | Validação de identificadores, dígitos verificadores e composição de validadores |

As bibliotecas foram escolhidas pela combinação de domínios distintos, ausência de dependências obrigatórias de execução nas versões consultadas e módulos focais relativamente pequenos. A inspeção encontrou tanto lógica concentrada no arquivo quanto chamadas a outros módulos locais, como `resolve_variables` no python-dotenv e a validação de ISBN/NIF no python-stdnum. O acréscimo efetivo de R precisa ser medido; não se pressupõe que uma estratégia produzirá testes melhores.

Esta é uma escolha de projetos para a próxima etapa, não aprovação no piloto nem congelamento. Os três alvos de cada projeto constam na monografia como funções selecionadas; a confirmação técnica permanece pendente neste acompanhamento. No python-dotenv, será necessário controlar o ambiente; no python-stdnum, conferir a remoção dos doctests e revisar o quanto das funções apenas delega a outros validadores. Eventuais substituições terão justificativa técnica registrada, sem selecionar pelo desempenho do Codex.

A escrita pode avançar com essa seleção provisória antes de clonar ou instalar os projetos. A validação posterior deverá comprovar instalação reproduzível, imports, preparação dos objetos, execução das referências no avaliador e diferenças efetivas entre os contextos. A leitura das fontes não substitui essas verificações.

## Próximos marcos

1. Acompanhar com o autor as três entregas do [exercício de câmbio](EXERCICIO_CAMBIO_LRA.md), entender a exploração em A e a igualdade dos contextos de L/R, e registrar a revisão quando a inspeção estiver concluída.
2. Revisar com o autor as quatro suítes pendentes do [piloto OrçaAPI com Luna](EXERCICIO_ORCAAPI_LRA.md) e as seis do [novo piloto com Sol](COMPARACAO_MODELOS_ORCAAPI.md). Discutir expectativas de frete, mocks de dependências e limites das verificações; comparar cada alvo separadamente e manter os exercícios fora da amostra principal.
3. Retomar as fichas do [plano de avaliação](../PLANO_AVALIACAO_FUNCOES.md). Preparar a elegibilidade dos quatro projetos e dos doze alvos, conferir os materiais efetivamente removidos pela preparação, preparar referências e resolver as ambiguidades registradas. Confirmar ou substituir alvos por critérios técnicos, sem escolher pelo desempenho do Codex.
4. Definir modelo e configuração do Codex; validar restrições de ferramentas, referências, testemunhas dos defeitos e métricas no ambiente final. Usar outros alvos no piloto de geração; as verificações das referências das doze funções são parte da preparação, não novas gerações.
5. Medir viabilidade, revisar o protocolo com o orientador e congelar versões, limites e inventário de defeitos.
6. Executar as 108 gerações, avaliar, revisar as suítes e analisar os dados reais.
7. Redigir os resultados e discutir a replicação com outros agentes como trabalho futuro.

## Evidências preservadas

O piloto Codex de 01/10 e suas seis trajetórias estão descritos em [contextlab/docs/VERIFICACAO.md](https://github.com/lsprdev/contextlab/blob/main/docs/VERIFICACAO.md). Os arquivos locais em `contextlab/runs/` permanecem fora do Git. Como a implementação mudou, o piloto antigo não libera a nova coleta: será necessário validar a versão final e gerar novos locks, sem editar os registros antigos.

As decisões anteriores e as anotações originais do orientador continuam preservadas, com indicação de que seus números foram superados. As verificações da atualização estão em [VERIFICACAO.md](VERIFICACAO.md).
