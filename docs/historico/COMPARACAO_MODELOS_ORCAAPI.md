# OrçaAPI: comparação das saídas de Luna e Sol

Em 02/11/2026, a pedido do autor, as seis combinações do exercício foram
repetidas com um modelo mais capaz, mantendo o agente Codex. A escolha foi
`gpt-6.1-sol`, indicado na [documentação oficial de geração de código](https://developers.openai.com/api/docs/guides/code-generation)
como opção para Codex. A [orientação de seleção](https://developers.openai.com/api/docs/guides/model-selection)
situa Sol em tarefas técnicas complexas com atenção a tempo e custo. Essa
recomendação motivou o piloto; não garantia que as entregas passariam.

| Modelo | Lote |
|---|---|
| `gpt-6-luna` | `20261102-174143-7c4081` |
| `gpt-6.1-sol` | `20261102-181902-a473e6` |

O lote Luna e suas reprovações permanecem preservados. São dois pilotos
didáticos fora das 108 gerações da coleta principal, que continua exigindo
um modelo fixo. Mudar o modelo usado pelo Codex não significa adicionar outro
agente ao protocolo.

## O que foi alterado

Foi executado:

```bash
contextlab orcamentos configure --model gpt-6.1-sol
contextlab orcamentos run --max-runs 6
```

A comparação dos JSON confirmou que o único parâmetro explícito modificado
foi `agents[0].model`. Foram mantidos alvos, código da aplicação, testes de
referência, contextos iniciais, prompts, estratégias, semente, ordem do plano,
repetições, limites, autenticação e imagem Docker. O diagnóstico offline do
adaptador conferiu a restrição de ferramentas para Sol antes das gerações.
Foi necessário restabelecer o nome local da imagem, usando o mesmo ID.

Os locks confirmam igualdade dos hashes de fontes e do instrumento, além do
ambiente de execução. A imagem é
`sha256:2b148ad5f83840315b6a5837d38c2ee4da9d2dd08df0a45532815e8f3f05b4ac`.
O Codex CLI permaneceu em `0.164.0`. O manifesto não configura esforço de
raciocínio explicitamente; o cliente usa o padrão do modelo no catálogo.
Isso deve ser considerado ao interpretar a comparação e ao congelar a
configuração final da coleta principal.

## Resultados automáticos

A numeração das combinações é a mesma nos dois lotes:

| Tentativa | Alvo / estratégia | Luna | Sol |
|---|---|---|---|
| 01 | HTTP / L | Erro de sintaxe; nenhum caso executado | 26/26 passaram |
| 02 | Cálculo / R | 7/8 passaram; expectativa errada de frete | 31/31 passaram |
| 03 | Cálculo / A | 7/7 passaram | 33/33 passaram |
| 04 | HTTP / R | 4/4 passaram | 20/20 passaram |
| 05 | Cálculo / L | 4/4 passaram | 17/17 passaram |
| 06 | HTTP / A | 4/4 passaram | 52/52 passaram |

No lote Sol, as seis gerações e avaliações terminaram. Todos os alvos foram
executados, os arquivos de produção permaneceram intactos e não houve `skip`
ou `xfail`. As seis suítes estão em **`pending_review`**, sem revisão humana
registrada. Há 179 casos coletados no total; eles pertencem a apenas seis
gerações e não são 179 repetições experimentais.

O total registrado de tempo de geração foi aproximadamente **108,7 segundos
no Luna** e **246,3 segundos no Sol**. São somas das gerações deste exercício,
não tempos de avaliação, duração total do trabalho ou medições gerais de
latência. As entregas têm tamanhos e verificações diferentes. Não há registro
da despesa monetária efetiva por geração. O cenário hipotético de API apurado
posteriormente está na seção de tokens e custos abaixo.

## Como foi feita a comparação das saídas

Foram lidos os doze arquivos `test_generated.py`, os resultados automáticos
preservados e as regras da aplicação. Cada entrega foi comparada com a do
outro modelo para o mesmo alvo e estratégia. Nesta análise não houve novas
gerações, alterações nos testes ou registro de aprovação humana.

A inspeção distingue executar sem falhas, verificar comportamentos úteis e
conferir o resultado correto. Uma asserção é a verificação escrita no teste;
se ela exige apenas que o frete seja positivo, não confirma que a tarifa é
R$ 15,00. As conclusões sobre lacunas abaixo vêm da leitura dessas asserções,
sem introdução de defeitos para medir sua capacidade de detecção.

### 01 — HTTP / L: de uma entrega inválida para testes executáveis

**Luna:** entregou nove linhas, terminando em um esboço de fixture com sintaxe
inválida. Nenhum caso pôde ser executado.

**Sol:** gerou 26 casos que passam, usando requisições pelo TestClient e
SQLite real. Verifica criação e consulta, dados preservados após reabrir a
aplicação, cupons vazios, entradas inválidas e orçamentos independentes.

**Limite:** o teste de `DESC10` exige que o resumo mude em relação ao pedido
sem cupom, mas não exige desconto de 10%. Comparar duas respostas é útil para
verificar equivalência ou diferença; sozinho, não determina o valor correto.
Aqui houve grande melhora de funcionalidade, mas a conferência das regras
monetárias continua incompleta.

### 02 — Cálculo / R: expectativas de frete e arredondamento mais precisas

**Luna:** sete dos oito casos passaram. No caso que falhou, o pedido de
R$ 220,00 recebia desconto de R$ 22,00. O teste esperava frete gratuito e
total de R$ 198,00. Como a base **após desconto** fica abaixo de R$ 200,00,
o correto é frete de R$ 15,00 e total de R$ 213,00.

**Sol:** os 31 casos passaram. Há verificações explícitas imediatamente
abaixo, no limite e acima da gratuidade. Estes são casos realmente presentes
na nova entrega, todos com `DESC10` e entrega padrão:

| Subtotal | Desconto | Base após desconto | Frete esperado | Total esperado |
|---|---|---|---|---|
| 222,21 | 22,22 | 199,99 | 15,00 | 214,99 |
| 222,22 | 22,22 | 200,00 | 0,00 | 200,00 |
| 222,23 | 22,22 | 200,01 | 0,00 | 200,01 |

São valores distintos do caso de R$ 220,00 do Luna, mas exercitam a mesma
regra e seus limites. Sol também verifica arredondamento do desconto: 10%
de R$ 10,05 resulta em R$ 1,005, arredondado para R$ 1,01.

Há outra diferença: o teste de arredondamento do Luna usa
`Pedido.model_construct` e um preço de `1.005`, pulando a validação. A função
recebe um pedido já validado, cujos preços têm até duas casas. Esse caso
exercita uma entrada fora do contrato. Sol usa entradas válidas e produz
frações de centavo pelo desconto, o que corresponde ao uso da aplicação.

Fontes: código Luna/R em `projects/orcamentos/runs/20261102-174143-7c4081/results/orcamentos__calcular_orcamento__codex__R__1/test_generated.py`
e código Sol/R em `projects/orcamentos/runs/20261102-181902-a473e6/results/orcamentos__calcular_orcamento__codex__R__1/test_generated.py`,
registros locais fora do Git, hoje no clone do repositório `lsprdev/contextlab`.

### 03 — Cálculo / A: mais situações relevantes com as políticas reais

**Luna:** os sete casos já verificavam valores exatos de subtotal, desconto,
frete e total, além de cupom inválido e preservação do pedido. Porém, o teste
chamado `test_arredonda_subtotal_para_centavos_com_metade_para_cima` usava
`0.01 × 1`, que não exige arredondamento de metade de centavo.

**Sol:** os 33 casos incluem limites do frete, desconto de meio centavo,
arredondamento sobre a soma dos itens, pedido com 100 itens nos limites
permitidos e alteração da ordem dos itens. Também verifica que o cálculo
funciona com precisão decimal externa reduzida e preserva essa configuração.
As duas entregas usam as políticas reais, sem simular desconto ou frete.

A melhoria está nas situações e expectativas escolhidas. Os dois arquivos
têm sete funções de teste; Sol executa várias delas com diferentes entradas.

### 04 — HTTP / R: persistência mais examinada; tarifa ainda pouco verificada

**Luna:** quatro casos verificam criação, consulta, cupom, erro de entrada e
consulta inexistente, usando TestClient e SQLite reais.

**Sol:** os 20 casos acrescentam conferência de registros e valores em
centavos no SQLite, consulta por uma nova instância da aplicação, criações
independentes e mais entradas inválidas. Confere também que pedidos rejeitados
não acrescentam registros nem alteram o orçamento já existente.

**Limite comum:** os dois usam o frete retornado pela própria API para
conferir `total = subtotal - desconto + frete`. Sol ainda exige que o frete
seja finito, não negativo e arredondado para centavos, mas não exige a tarifa
de R$ 15,00 ou R$ 25,00. Pela leitura, uma tarifa errada acompanhada de um
total coerente e da mesma gravação no banco poderia satisfazer essas
verificações. As consultas SQL reforçam a conferência da persistência, mas
não eliminam essa lacuna da regra de negócio.

### 05 — Cálculo / L: melhor verificação da combinação das dependências

**Luna:** quatro casos; um substitui desconto e frete por funções que
retornam valores controlados. Verifica se a função alvo combina esses valores
e chama o frete sobre a base já descontada. Os demais usam as políticas reais.

**Sol:** 17 casos, com mais combinações de entradas, preservação do pedido,
propagação de erros das dependências e restauração do contexto decimal. Por
exemplo, verifica que um cupom inválido interrompe o cálculo antes de chamar
o frete. Parte dos testes também usa funções auxiliares substitutas.

Isso é permitido pelo contrato unitário: **a função alvo continua real**.
Os valores simulados verificam como ela coordena as dependências; não
demonstram que as tarifas reais estão corretas. A entrega do Sol também tem
verificações ligadas à implementação, como exigir precisão interna exatamente
igual a 28. Elas podem falhar após uma refatoração que preserve os resultados.

### 06 — HTTP / A: maior variedade com expectativas monetárias explícitas

**Luna:** quatro casos já conferiam uma resposta completa com desconto e
frete expresso, frete gratuito no limite, cupom desconhecido e quantidade
inválida. Portanto, a entrega anterior já tinha verificações úteis.

**Sol:** 52 casos combinam tarifas e descontos esperados, limites de frete,
arredondamento, cupons opcionais, persistência após reabrir a aplicação,
entradas inválidas e um pedido nos limites aceitos de tamanho, preço e
quantidade. Verifica a ausência de gravações nos pedidos rejeitados. Usa a
API e o SQLite reais, sem substituir o cálculo ou o repositório.

Dos 52 casos, 29 são variações de validação do corpo, como preço negativo,
preço com três casas, quantidade fracionária e campos extras. A quantidade
maior representa essas variações, não 52 funções de teste diferentes.

## O que os números permitem concluir

| Medida | Luna | Sol |
|---|---|---|
| Gerações | 6 | 6 |
| Suítes sem falha automática, aguardando revisão | 4 | 6 |
| Entregas com erro de sintaxe | 1 | 0 |
| Casos coletados pelo pytest | 27 | 179 |
| Casos que passaram / falharam | 26 / 1 | 179 / 0 |
| Funções `test_*` nos arquivos com sintaxe válida | 27 | 41 |
| Soma dos tempos de geração | 108,7 s | 246,3 s |

A parametrização faz uma função `test_*` ser executada com várias entradas.
Por exemplo, HTTP/R tem quatro funções nos dois modelos, mas gera quatro
casos no Luna e vinte no Sol. Luna também reúne algumas entradas em um laço
dentro do mesmo teste, que o pytest contabiliza como um único caso. Por isso,
a razão entre as contagens não mede diretamente a diferença de qualidade.

**A cobertura de linhas da função alvo não separou as entregas:** todas as
onze suítes que executaram cobriram 100% das linhas focais, inclusive a de
cálculo/R do Luna que falhou. São oito linhas no cálculo e cinco na criação
HTTP. Isso não significa 100% da aplicação ou de suas regras. A cobertura
focal de desvios está sem taxa, pois não há desvios contabilizados nesses
alvos. A cobertura principal permanece sem consolidação nas entregas
pendentes ou reprovadas.

A leitura e os resultados favorecem **as entregas do Sol neste piloto**:
mais suítes executáveis sem falha e verificações mais variadas e precisas.
O tempo de geração somado foi aproximadamente 2,3 vezes o do Luna. Entretanto,
há apenas uma geração por combinação em cada modelo. Isso não estabelece
superioridade geral nem permite atribuir as diferenças entre L/R/A apenas ao
contexto. Os contextos iniciais e prompts correspondentes foram idênticos;
as ações de exploração posteriores foram escolhidas por cada modelo.

Não há defeitos artificiais cadastrados neste piloto, portanto não foi
medida a capacidade de detectar defeitos. As seis entregas do Sol continuam
aguardando revisão registrada. A preparação da amostra real e a escolha de
uma configuração fixa para as 108 gerações permanecem etapas separadas.

## Tokens e custos: o que está implementado

A conferência de 02/11/2026 identificou implementação parcial do que prevê a
seção de recursos do [capítulo de experimentos](../../texto/capitulos/experimentos.tex):

| Recurso | Situação no ContextLab |
|---|---|
| Tokens de entrada e saída | Coletados do cliente e exportados em `results.csv` e `report.json` |
| Cache, escrita de cache e raciocínio | Preservados no `generation.usage` de cada `record.json` e no `agent/native.jsonl`; sem colunas próprias no CSV |
| Comparação de entrada/saída por estratégia | Médias, contagem de observações e contrastes disponíveis no JSON do relatório |
| Tokens no comando `show` | Ainda não apresentados; o comando se concentra na avaliação dos testes |
| Tarifas com modelo, moeda, data, fonte e modalidade | Sem configuração estruturada para cálculo monetário |
| Custo estimado por geração/estratégia e por suíte aprovada | Ainda não calculado automaticamente |
| Despesa efetiva, assinatura e motivo de custo indisponível | Sem registro financeiro estruturado por lote |

O adaptador guarda a telemetria; o relatório consolida entrada e saída, mas
não implementa a camada de cálculo financeiro descrita no TCC. Essa é uma
pendência do instrumento. A comparação anterior também deixou de apresentar
os tokens que já estavam disponíveis.

### Consumo dos dois lotes

Os totais incluem todas as seis gerações de cada modelo, inclusive as
entregas reprovadas. Em cada uma das doze entregas existe um evento
`turn.completed`; seu `usage` coincide com o registro salvo. Entrada e saída
também coincidem com as linhas do CSV.

| Contador | Luna | Sol |
|---|---:|---:|
| Entrada total | 159.358 | 159.982 |
| Parte da entrada atendida por cache | 110.592 | 94.464 |
| Parte da entrada registrada como escrita de cache | 0 | 0 |
| Entrada restante, calculada por diferença | 48.766 | 65.518 |
| Saída total | 7.435 | 13.954 |
| Parte da saída atribuída a raciocínio | 1.614 | 747 |

Cache é reutilização de processamento de uma parte da entrada. As linhas
de cache e raciocínio são detalhamentos dos totais; não devem ser somadas
novamente. A documentação do [modo não interativo do Codex](https://learn.chatgpt.com/docs/non-interactive-mode)
mostra os contadores no evento final; a de [raciocínio](https://developers.openai.com/api/docs/guides/reasoning)
explica sua inclusão nos tokens de saída. Não se estimaram tokens a partir
do tamanho dos arquivos de código.

A entrada total foi semelhante; Sol produziu aproximadamente 87,7% mais
tokens de saída e teve menos entrada atendida por cache. Os contadores se
referem à geração da suíte e à interação com o agente, não ao pytest, à
quantidade de testes ou somente ao contexto inicial. Tokens de raciocínio
não são, isoladamente, uma medida de qualidade ou dificuldade.

### Cenário hipotético com tarifas de API

Esta apuração foi feita separadamente, após as execuções. **Não é uma fatura
nem um recurso já implementado no ContextLab.** Os lotes não registram
cobrança monetária efetiva ou modalidade de faturamento. A
[documentação de preços do Codex](https://learn.chatgpt.com/docs/pricing)
distingue uso incluído na assinatura, créditos e uso com chave de API; aplicar
preços de API ao login existente não comprova uma despesa desse valor.

Foram consultadas em 02/11/2026 as tarifas padrão de API, em USD por milhão
de tokens, para contexto curto, sem adicionais regionais:

| Modelo e fonte | Entrada sem cache | Leitura de cache | Escrita de cache de 30 min | Saída |
|---|---:|---:|---:|---:|
| [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | 0,10 | 0,01 | 0,125 | 0,50 |
| [GPT-6.1 Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol) | 2,00 | 0,10 | 2,50 | 10,00 |

O cenário mantém os contadores observados, inclusive escrita de cache zero.
Uma execução via API pode ter outros acertos e escritas de cache; portanto,
esses valores não são uma previsão exata de uma repetição nessa modalidade.
As categorias de entrada recebem tarifas diferentes, sem cobrança duplicada,
conforme a [documentação de cache](https://developers.openai.com/api/docs/guides/prompt-caching).

```text
estimativa USD = (entrada restante × tarifa de entrada
               + leitura de cache × tarifa de leitura
               + escrita de cache × tarifa de escrita
               + saída total × tarifa de saída) / 1.000.000
```

| Lote de seis gerações | Estimativa hipotética de API |
|---|---:|
| Luna | US$ 0,00970002 |
| Sol | US$ 0,28002240 |

Mesmo com entrada total semelhante, a tarifa por categoria e o volume de
saída alteram bastante o resultado. A comparação de consumo e a comparação
financeira devem, portanto, ser apresentadas separadamente. Não se calculou
custo por suíte aprovada: as aprovações humanas ainda não foram registradas.

As contagens, tarifas, premissas, fontes e hashes dos registros consultados
ficam em `.build/orcaapi/novo-piloto-sol/tokens-custos.json`. A apuração não
modifica os registros congelados. Para completar o instrumento, faltam
normalizar essas categorias nos relatórios, registrar a modalidade e as
tarifas de forma reproduzível e calcular custos com tratamento explícito
de dados ausentes e aprovações pendentes.

## Configuração por projeto e próximos passos

`configure` salva opções em `projects/NOME/contextlab.json`. Elas persistem
para novos lotes daquele projeto. O câmbio continua em `gpt-6-luna`; somente
o OrçaAPI mudou para Sol. O cadastro inicial da API já havia sido criado com
Luna e as opções do piloto, por isso foi possível executar sem abrir o
assistente de configuração.

`run --resume` e `review` leem os dados congelados do lote, não o JSON atual.
Portanto, retomar o lote antigo não troca seu modelo. Para acompanhar o novo:

```bash
contextlab orcamentos runs
contextlab orcamentos show 20261102-181902-a473e6/01 --code
contextlab orcamentos review 20261102-181902-a473e6/01
```

O último comando é para registrar a inspeção humana, depois de ler e conferir
a entrega; ele reavalia o mesmo código. Não foi executado nesta etapa.

## Preservação

Os **253 arquivos anteriores** de runs do câmbio e do OrçaAPI foram
conferidos por SHA-256 e preservados. A configuração anterior e o inventário
ficam em `.build/orcaapi/novo-piloto-sol/`, junto de `execucao.log` e
`comparacao.json`. Os registros do novo piloto ficam em
`projects/orcamentos/runs/20261102-181902-a473e6/`. Nenhum teste gerado foi
corrigido, e não houve alteração no código do ContextLab ou da aplicação.
