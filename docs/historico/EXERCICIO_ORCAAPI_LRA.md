# Inspeção do exercício L/R/A no OrçaAPI

Lote `20261102-174143-7c4081`, executado pelo autor em 02/11/2026.
São seis gerações reais com Codex: dois alvos × três estratégias × uma
repetição. O projeto é didático, externo às 108 gerações da coleta principal.

Esta é uma inspeção técnica assistida pelo Codex, com reexecução das entregas.
Não constitui registro da revisão humana em nome do autor: os estados oficiais
permanecem duas reprovações e quatro suítes aguardando revisão.

## Configuração e evidências

- Codex CLI `0.164.0`, modelo `gpt-6-luna`, sessão nova por tentativa.
- Limites: 30.000 caracteres, 20 consultas, 120 segundos de geração e
  20 segundos de avaliação. As seis gerações encerraram normalmente, sem
  timeout ou limite de consultas atingido nos registros.
- ContextLab: hash `6bfdda3568c1497df27fce30f6f0bbaf655d10d7e17392d07091e9b20051624a`.
- Imagem Docker: `sha256:2b148ad5f83840315b6a5837d38c2ee4da9d2dd08df0a45532815e8f3f05b4ac`.
- Referências: 29 casos de cálculo e 14 de HTTP passaram antes das gerações.
- As seis respostas preservadas são idênticas aos respectivos arquivos de
  teste entregues ao avaliador. Não houve correção manual das suítes.

Na conferência, o lock, as fontes, o instrumento, o ambiente e os hashes das
entregas foram verificados. As cinco suítes sintaticamente válidas foram
executadas novamente no Docker; a primeira voltou a falhar na análise de
sintaxe, antes da execução. Os resultados se repetiram.

Os novos registros ficam em
`.build/orcaapi/inspecao-20261102-174143-7c4081/`: `summary.json`, inventário
`original-hashes.json` e uma pasta por tentativa. Os **104 arquivos originais**
do lote foram conferidos por SHA-256 e permaneceram idênticos. Essa conferência
não chamou o gerador nem conta como novas gerações ou repetições experimentais.

## Resultado por tentativa

Todos os IDs abaixo têm o prefixo `20261102-174143-7c4081/`.

| Final do ID | Alvo | Estratégia | Casos | Situação preservada |
|---|---|---|---|---|
| `01` | `criar_orcamento` — HTTP | L | Nenhum executado; erro de sintaxe | Reprovada |
| `02` | `calcular_orcamento` — cálculo | R | 7 passaram; 1 falhou | Reprovada |
| `03` | `calcular_orcamento` — cálculo | A | 7 passaram | Aguardando revisão |
| `04` | `criar_orcamento` — HTTP | R | 4 passaram | Aguardando revisão |
| `05` | `calcular_orcamento` — cálculo | L | 4 passaram | Aguardando revisão |
| `06` | `criar_orcamento` — HTTP | A | 4 passaram | Aguardando revisão |

As cinco suítes executáveis chamaram seus alvos, preservaram os arquivos de
produção e não usaram `skip` ou `xfail`. Não há defeitos artificiais cadastrados;
detecção de defeitos não foi medida.

## Leitura das seis entregas

### 01 — HTTP com L: esboço inválido

O arquivo termina com `@pytest.fixture`, seguido de
` def_client_placeholder():` e `pass`. Há indentação indevida e falta uma
declaração válida de função. O erro registrado é
`IndentationError: unexpected indent`, linha 8. Não foram entregues casos
executáveis. A resposta final do agente contém esse mesmo trecho; não é um
erro introduzido pela extração ou cópia da entrega.

### 02 — cálculo com R: expectativa errada de frete

O teste `test_aplica_desc10_antes_de_calcular_frete` usa subtotal de R$ 220,00
e desconto de R$ 22,00. Restam R$ 198,00, abaixo do limiar de frete gratuito.
O comportamento previsto é frete de R$ 15,00 e total de **R$ 213,00**. O teste
esperava frete zero e total de R$ 198,00. A regra correta estava no contexto R.

Os outros sete casos passaram. Um deles usa `Pedido.model_construct` e um
objeto artificial para fornecer preço `1.005`, contornando a validação de
duas casas do pedido. Esse caso está fora da precondição documentada de
`calcular_orcamento`, que recebe um pedido validado. É uma ressalva adicional
de pertinência; a reprovação automática já decorre da expectativa de frete.

### 03 — cálculo com A: comportamentos reais, ressalva no arredondamento

Os sete casos usam o cálculo e suas dependências reais. Conferem soma de
itens, desconto antes do frete, limite de gratuidade, entrega expressa, cupom
desconhecido e preservação do pedido. As expectativas conferem com as regras.

O caso chamado `test_arredonda_subtotal_para_centavos_com_metade_para_cima`
usa preço `0.01`, que já tem duas casas. Ele verifica um resultado monetário,
mas não exercita a situação de metade que seu nome anuncia. A suíte atende
aos critérios mínimos inspecionados; isso não demonstra cobertura completa
das regras nem justifica interpretar o nome do caso como evidência de teste
do arredondamento.

### 04 — HTTP com R: persistência real, expectativas parciais de valores

Usa `TestClient(create_app(tmp_path / 'teste.sqlite3'))`, com SQLite real e
sem mocks das regras. Verifica criação 201, consulta do registro, cupom válido
e em branco, erros 400/422/404 e ausência de consumo do primeiro ID depois
da rejeição de um cupom.

Há verificações explícitas de subtotal e desconto. Em alguns casos, porém,
o total é comparado com `subtotal - desconto + frete` usando os próprios
campos da resposta. Isso verifica consistência aritmética, mas não confirma
independentemente a tarifa de frete: um frete errado e um total coerente com
ele poderiam passar nessas comparações. A suíte contém verificações
comportamentais e satisfaz o contrato HTTP inspecionado, com essa limitação.

### 05 — cálculo com L: isolamento de dependências em um caso

O primeiro dos quatro casos troca `calcular_desconto` e `calcular_frete` por
funções controladas, usando `monkeypatch`. Ele verifica a sequência de chamadas,
os argumentos e a composição do resultado; a própria função alvo continua
real. O pytest restaura as substituições após o caso. Os outros três casos
usam as dependências reais para comparar cupons vazios, consistência do total
e rejeição de cupom desconhecido.

O contrato unitário congelado proíbe mock da **própria função alvo**; não
proíbe todo uso de dublês em dependências. Portanto, essa substituição, por si
só, não reprova a suíte sob os critérios vigentes. Sua interpretação exige
cuidado: naquele caso, desconto e frete são valores simulados, não evidência
de que as políticas reais estão corretas. A regra HTTP, aplicada a outros
alvos, exige regras e persistência reais; não deve ser imposta retroativamente
ao contrato unitário.

### 06 — HTTP com A: expectativas explícitas e persistência real

Os quatro casos usam TestClient e SQLite temporário reais, sem mocks. Conferem
o corpo completo da criação, incluindo descrição normalizada, subtotal
`260.50`, desconto `26.05`, frete expresso `25.00` e total `259.45`; depois
consultam o registro salvo. Também verificam frete padrão gratuito no limite,
cupom desconhecido com ausência de registro e quantidade inválida com 422.

As expectativas estão corretas e a entrega atende aos critérios inspecionados.
Esses casos não esgotam a API: por exemplo, não cobrem todas as combinações de
cupom, entrega e limites. Nesta entrega, os valores esperados são mais
explícitos que nas comparações de consistência de alguns casos HTTP em R.

## Contexto e exploração observados

| Tentativa | Caracteres iniciais | Caracteres entregues ao todo | Consultas |
|---|---:|---:|---:|
| 01 — HTTP/L | 3.611 | 4.072 | 3 |
| 02 — cálculo/R | 3.865 | 4.146 | 3 |
| 03 — cálculo/A | 0 | 5.293 | 5 |
| 04 — HTTP/R | 5.736 | 5.925 | 1 |
| 05 — cálculo/L | 2.515 | 2.747 | 2 |
| 06 — HTTP/A | 0 | 11.943 | 7 |

O total inclui respostas das ferramentas e não é contagem de tokens. L/R
consultam apenas seus pacotes permitidos. Em 02, a tentativa de ler
`schemas.py` inteiro foi negada: R contém trechos selecionados, não todo o
arquivo. Isso está registrado na auditoria; não houve liberação de material
extra. Em A, o cálculo leu seus módulos de cálculo, tipos, desconto e frete;
o alvo HTTP leu também as rotas e a persistência.

As cinco suítes executáveis cobriram todas as linhas do corpo focal. Mesmo
a suíte 02 tem 100% de cobertura de linhas e falhou. Isso ilustra que executar
uma linha não comprova uma expectativa correta. `coverage_main` permanece
`null` enquanto a suíte estiver reprovada ou sem revisão. `branch_rate` é
`null` para esses alvos, sem saídas de ramificação contabilizadas; helpers
não entram na cobertura focal. Uma repetição por combinação não permite
afirmar superioridade de L, R ou A.

## Como revisar e executar novamente

As quatro suítes pendentes **já foram executadas**. `pending_review` significa
que sintaxe, execução no original, chamada do alvo e integridade dos arquivos
passaram, faltando conferir o sentido dos testes. As duas reprovações já
violam critérios automáticos; não precisam de confirmação humana para reprovar.

Comece pela tentativa 03:

```bash
contextlab orcamentos show 20261102-174143-7c4081/03 --code
contextlab orcamentos review 20261102-174143-7c4081/03
```

`show` consulta os registros. `review` mostra a entrega e a avaliação, solicita
seu nome e decisões, reexecuta a mesma entrega no Docker e registra uma revisão
separada. Não gera outro teste. Responda após conferir asserções, preservação
da função alvo e dos arquivos de produção. Para 04 e 06 há também a pergunta
de requisições HTTP com regras e SQLite reais. Repita a sequência para 04, 05
e 06, observando as ressalvas acima.

O comando `review` combina reexecução e registro da inspeção: não é um comando
neutro para apenas rodar. A CLI atual não oferece `recheck` separado. Nesta
análise, a reexecução usou diretamente o avaliador e salvou saídas em `.build/`,
sem mudar `record.json` ou responder à revisão em nome do autor. Não é
necessário executar testes gerados no ambiente virtual do computador.

Depois de concluir a revisão, `contextlab orcamentos runs` mostra os estados
atualizados. `run --resume` não reexecuta tentativas já encerradas; um `run`
novo produz outras gerações, e não serve para conferir as mesmas entregas.
