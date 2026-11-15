# Plano de avaliação das doze funções

Atualizado em **15/11/2026** (troca de dois alvos do Fava; demais fichas de 22/10). Este documento reúne casos, justificativas e alterações
candidatas para preparar a avaliação. A descrição acadêmica está no capítulo de
[experimentos](../texto/capitulos/experimentos.tex).

**Estado:** inspeção de código, documentação e testes dos projetos. Os casos abaixo
não foram executados e os defeitos não foram implementados nem aprovados. Não houve
clonagem ou instalação dos projetos. As versões continuam como referências de
preparação, sujeitas à validação técnica registrada em [STATUS.md](STATUS.md).

Este material é reservado ao pesquisador e ao avaliador. Não incluir estas fichas,
respostas esperadas, referências ou defeitos nos materiais fornecidos ao Codex.
Elas não alteram o enunciado comum nem exigem que os testes gerados reproduzam os
mesmos exemplos. O total permanece em **108 tentativas de geração**; casos de
referência e avaliações de defeitos não são novas tentativas.

## Critérios comuns

1. Registrar entrada, preparação, resultado esperado e sua justificativa. Confrontar
   documentação, testes existentes e cálculos conferíveis; não usar a própria função
   como único meio de produzir sua resposta esperada.
2. Incluir situações usuais, limites e rejeições que pertençam à responsabilidade
   do alvo. Não exigir validações realizadas por outras camadas.
3. Isolar a condição examinada. Para conferir um limite, manter os demais campos
   válidos; para conferir uma exceção, evitar uma entrada com várias causas de erro.
4. Preservar a função e as regras auxiliares. Objetos mínimos ou dublês, quando
   necessários, devem apenas fornecer entradas ou representar infraestrutura, sem
   devolver antecipadamente o resultado da regra avaliada.
5. Definir representação numérica, tolerâncias e estado externo antes da coleta.
   Não arredondar resultados após observar uma falha para fazê-la desaparecer.
6. Cada defeito elegível precisa de uma testemunha: um teste que passe no original e
   falhe no alterado por diferença de comportamento. Falhas de sintaxe, importação,
   configuração ou infraestrutura não validam uma alteração.
7. As alterações propostas abaixo ficam no corpo do alvo, preservando suas
   dependências. O ContextLab exige correspondência única do trecho substituído:
   incluir contexto suficiente quando uma linha aparecer mais de uma vez.

A ideia de oráculo de teste é fundamentada em Barr et al. (2015), especialmente na
introdução do [artigo disponível no repositório da UCL](https://discovery.ucl.ac.uk/id/eprint/1471263/1/06963470.pdf).
Os casos e as alterações desta ficha são decisões do estudo, não prescrições desse
artigo. A referência `barr2015` já integra a bibliografia do TCC.

## Versões e fontes

| Projeto | Versão | Revisão de consulta |
|---|---|---|
| Fava | 1.30.16 | [d8d426f9](https://github.com/beancount/fava/tree/d8d426f9cbf08ace852a4a319adb4b9dda853b69) |
| wger | 2.7 | [65a1d405](https://github.com/wger-project/wger/tree/65a1d40595a632984f016d9e9de0c103c004d9c4) |
| python-dotenv | 1.2.4 | [a565c2cc](https://github.com/theskumar/python-dotenv/tree/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7) |
| python-stdnum | 2.2 | [52d31620](https://github.com/arthurdejong/python-stdnum/tree/52d316200c347b4f3d2b61a77ce746f3d28a3815) |

Os links das fichas apontam para essas revisões. Os exemplos numéricos próprios são
derivações das regras inspecionadas, sem afirmação de execução. Exemplos de
identificadores provenientes das fontes são identificados como tais.

## Fava

### FAV-01 — calculate_budget

**Alvo:** `src/fava/core/budgets.py::calculate_budget`.
[Código e descrição](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/budgets.py#L150)
e [testes de orçamento](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/tests/test_core_budgets.py).

- **Casos e expectativas:** conta sem orçamento e intervalo vazio produzem mapa
  vazio. Um orçamento diário de 10 unidades, vigente durante todo o intervalo de
  1 a 3 de março, totaliza 20: o dia 3 não é incluído. Separar moedas; examinar
  mudanças de vigência, meses de durações diferentes e ano bissexto.
- **Referência:** parcelas diárias calculadas e somadas independentemente. Para um
  orçamento mensal de 310 em março, um único dia corresponde a 10.
- **Defeito candidato:** retirar a divisão por `days_in_period` na acumulação.
  O caso mensal de um dia diferencia 10 de 310; um orçamento diário não distingue
  essa alteração e não serve sozinho como testemunha.
- **Preparação:** construir `Budget` e o intervalo do próprio projeto, com
  `Decimal` e entradas ordenadas por vigência. Não extrapolar para listas fora
  das precondições ou exigir exceção para todo intervalo sem dias.

### FAV-02 — group_entries_by_account

**Alvo:** `src/fava/core/group_entries.py::group_entries_by_account`.
[Código](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/group_entries.py#L69);
depende de [`get_entry_accounts`](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/beans/account.py#L60).
Alvo incluído em 15/11/2026, em substituição a `calculate_budget_children`
(ver "Substituições" abaixo). Não há teste direto no projeto; preparar a
referência específica.

- **Casos e expectativas:** lista vazia produz mapa vazio. Uma transação com
  lançamentos em duas contas aparece nas duas, como par (transação, lançamento),
  com o lançamento correspondente a cada conta. Dois lançamentos na mesma conta
  geram dois pares. Diretivas que não são transações entram como a própria
  diretiva: uma por conta para abertura, saldo ou nota; duas contas para `Pad`
  (conta e conta de origem). Diretivas sem conta, como preço, não aparecem.
  As chaves do resultado ficam em ordem alfabética, e a ordem das diretivas de
  cada conta segue a da entrada.
- **Referência:** montar as diretivas com `fava.beans.create` e escrever o mapa
  esperado à mão, conta por conta. Não chamar o alvo para produzir o esperado.
- **Defeito candidato:** devolver o mapa sem ordenar as chaves. A testemunha
  fornece contas fora de ordem alfabética e confere a sequência das chaves; a
  comparação de dicionários por igualdade não distingue a alteração e não serve
  sozinha como testemunha. Segundo candidato: registrar a transação em vez do
  par, o que muda o tipo dos itens.
- **Preparação:** objetos em memória, sem arquivo de registros. Conferir as
  dependências de importação de `fava.beans` no avaliador.

### FAV-03 — find_insert_position

**Alvo:** `src/fava/core/file.py::find_insert_position`.
[Código](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/file.py#L507);
depende de [`get_entry_accounts`](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/beans/account.py#L60)
e de [`InsertEntryOption`](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/src/fava/core/fava_options.py#L39).
Alvo incluído em 15/11/2026, em substituição a `CounterInventory.reduce`.
Os [testes de arquivo](https://github.com/beancount/fava/blob/d8d426f9cbf08ace852a4a319adb4b9dda853b69/tests/test_core_file.py)
exercitam a função apenas indiretamente, por `insert_entry`.

- **Casos e expectativas:** sem opções, ou sem opção aplicável, retorna
  `(arquivo_padrão, None)`. Uma opção com data anterior à da diretiva e
  expressão que case com a conta retorna `(arquivo da opção, linha - 1)`.
  Opção com data igual ou posterior à da diretiva é ignorada. Entre duas opções
  aplicáveis à mesma conta, vale a de data mais recente, qualquer que seja a
  ordem em que foram fornecidas. Em transações, as contas são consideradas na
  ordem inversa dos lançamentos, e a prioridade da conta prevalece sobre a data
  da opção. A expressão é aplicada com `match`, ancorada no início do nome.
- **Referência:** opções e diretivas construídas à mão; o esperado é deduzido
  das regras acima. Exemplo: diretiva de 2024-03-10, opção de 2024-03-01 na
  linha 12 para `Expenses:Food` resulta em `(arquivo, 11)`.
- **Defeitos candidatos:** (1) trocar `>=` por `>` na comparação de datas; a
  testemunha usa uma opção com a mesma data da diretiva. (2) Retirar o `- 1` da
  linha. (3) Ordenar as opções por data crescente; a testemunha usa duas opções
  aplicáveis com datas diferentes.
- **Preparação:** `InsertEntryOption` é um `dataclass` simples; a diretiva pode
  ser criada com `fava.beans.create`. O arquivo focal tem cerca de 17 mil
  caracteres e é o maior pacote L da amostra: considerar na calibração do
  limite de contexto.

### Substituições de 15/11/2026

`calculate_budget_children` e `CounterInventory.reduce` saíram da amostra porque,
nesses alvos, a estratégia R entregava exatamente o mesmo pacote de L: o
resolvedor não encontrou dependência em outro arquivo. A verificação foi feita
com o próprio ContextLab sobre a revisão fixada, sem gerar testes com o Codex,
e está em [ANALISE_2026-11-15.md](ANALISE_2026-11-15.md). O critério da troca
foi a existência de dependência direta em outro arquivo, a possibilidade de
teste com objetos em memória e a presença de ramificações. As fichas
anteriores permanecem no histórico Git. A ambiguidade da seleção por prefixo
de contas deixa de afetar a amostra.

## wger

### WGE-01 — IngredientData.sanity_checks

**Alvo:** `wger/nutrition/dataclasses.py::IngredientData.sanity_checks`.
[Código](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/dataclasses.py#L74),
[testes](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/tests/test_dataclass.py)
e [constantes](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/consts.py).

- **Casos e expectativas:** dados coerentes retornam `None`; nome vazio,
  nutriente acima de 100 e relações incompatíveis provocam `ValueError`.
  Examinar gordura saturada versus gordura total, açúcar versus carboidratos,
  soma dos macronutrientes, classificação nutricional e coerência da energia.
  Conferir também truncamento dos campos de texto a 200 caracteres.
- **Referência:** variar um limite por vez. Para proteína igual a 100, usar os
  outros macronutrientes e fibra iguais a zero e energia igual a 400, mantendo
  os demais atributos válidos. Assim, outra restrição não mascara a fronteira.
- **Defeito candidato:** trocar `value > 100` por `value >= 100`.
  A testemunha na fronteira deve ser aceita pelo original e rejeitada pelo alterado.
- **Preparação:** os testes existentes usam valores numéricos compatíveis com as
  tolerâncias do código. Não impor `Decimal` a todos os campos: há operações com
  constantes de ponto flutuante. O estudo verifica as regras implementadas, sem
  afirmar validade científica ou clínica dessas regras.

### WGE-02 — BaseMealItem.get_nutritional_values

**Alvo:** `wger/nutrition/helpers.py::BaseMealItem.get_nutritional_values`.
[Código](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/helpers.py#L42)
e [testes dos cálculos](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/tests/test_nutritional_calculations.py).

- **Casos e expectativas:** porções em gramas, conversão por unidade, quantidade
  zero e campos opcionais ausentes. Dez gramas de proteína por 100 gramas, em uma
  porção de 50 gramas, resultam em 5; duas unidades de 25 gramas resultam no mesmo.
- **Referência:** cálculo proporcional conferido sem chamar o método para obter
  o esperado. Usar valores decimais construídos a partir de texto quando aplicável.
- **Defeito candidato:** retirar a divisão por 100 somente na atribuição da
  proteína. A testemunha exige 5, enquanto a expressão alterada produz 500.
- **Ponto a resolver:** os campos opcionais só são atribuídos quando o valor do
  ingrediente é avaliado como verdadeiro. Um zero informado pode permanecer
  `None` na saída. Distinguir isso de uma porção zero com nutriente não nulo.
  Os testes consultados usam modelos e fixtures; não presumir que serão executáveis
  sem adaptação no avaliador isolado.

### WGE-03 — NutritionalValues.__add__

**Alvo:** `wger/nutrition/helpers.py::NutritionalValues.__add__`.
[Código](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/helpers.py#L93)
e [testes específicos](https://github.com/wger-project/wger/blob/65a1d40595a632984f016d9e9de0c103c004d9c4/wger/nutrition/tests/test_nutritional_values.py).

- **Casos e expectativas:** somar campos correspondentes; nos opcionais, conferir
  dois valores positivos, um positivo e um ausente, e ambos ausentes. Preservar
  os objetos de entrada e conferir o novo objeto retornado.
- **Referência:** proteína 3 mais 2 resulta em 5; fibra ausente combinada com 4
  resulta em 4; duas fibras ausentes permanecem ausentes. Não confundir ausência
  de informação com quantidade zero.
- **Defeito candidato:** trocar a soma da proteína por subtração. O par 3 e 2
  diferencia o resultado esperado 5 do resultado alterado 1.
- **Ponto a resolver:** a expressão dos campos opcionais usa condições de verdade
  e `or`. A leitura indica que zero à esquerda e `None` à direita produzem um
  resultado diferente da ordem inversa. Os testes consultados não cobrem esse par.
  É uma questão de interpretação a investigar, não um defeito confirmado por
  execução. Não pressupor comutatividade para todos os campos nem introduzir um
  caso ambíguo como testemunha antes de fundamentar a expectativa.

## python-dotenv

### DOT-01 — parse_value

**Alvo:** `src/dotenv/parser.py::parse_value`.
[Código](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/src/dotenv/parser.py)
e [testes do analisador](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/tests/test_parser.py).

- **Casos e expectativas:** construir `Reader` sobre um fluxo de texto e
  posicioná-lo no início do valor. Conferir conteúdo sem aspas, entre aspas
  simples ou duplas, vazio, comentários após espaço e escapes.
- **Referência:** a sequência barra invertida seguida de `n` é convertida em
  quebra de linha dentro de aspas duplas e preservada dentro de aspas simples.
  Conferir também a posição do leitor após o trecho consumido.
- **Defeito candidato:** devolver o conteúdo entre aspas duplas sem aplicar a
  decodificação de escapes. Um caso com a sequência acima distingue as duas saídas.
- **Preparação:** aspas não encerradas provocam `dotenv.parser.Error` na chamada
  direta. Uma função externa pode capturar esse erro; não exigir do alvo o mesmo
  retorno da leitura completa de um arquivo. Os testes existentes ajudam a
  fundamentar a sintaxe, mas a referência precisa chamar o alvo selecionado.

### DOT-02 — parse_variables

**Alvo:** `src/dotenv/variables.py::parse_variables`.
[Código](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/src/dotenv/variables.py)
e [testes específicos](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/tests/test_variables.py).

- **Casos e expectativas:** texto vazio gera sequência vazia; texto comum gera um
  literal; referências geram objetos `Variable`. Examinar referências
  consecutivas, valor padrão e literais nas duas extremidades.
- **Referência:** `pre${NOME:-x}fim` corresponde, nessa ordem, a um literal
  `pre`, uma variável de nome `NOME` e padrão `x`, e um literal `fim`.
  Percorrer o gerador e comparar tipo e atributos dos elementos.
- **Defeito candidato:** omitir o literal posterior à última referência.
  O exemplo acima evidencia a perda de `fim`.
- **Preparação:** a função não substitui as referências por valores do ambiente.
  Uma referência incompleta, como `${NOME`, permanece texto literal; não exigir
  uma exceção apenas por não corresponder ao padrão de variável.

### DOT-03 — resolve_variables

**Alvo:** `src/dotenv/main.py::resolve_variables`.
[Código](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/src/dotenv/main.py)
e [testes de interpolação e precedência](https://github.com/theskumar/python-dotenv/blob/a565c2cc41599c48eabc6b7b7f5b826d43c5a6d7/tests/test_main.py).

- **Casos e expectativas:** ambiente controlado, definições anteriores, variável
  ausente com ou sem padrão, referência repetida e valor de entrada `None`.
  Executar os mesmos dados com `override=True` e `False`.
- **Referência:** com `A=ambiente` no processo e entradas ordenadas
  `A=arquivo`, `B=${A}`, B resulta em `arquivo` com override verdadeiro
  e em `ambiente` com override falso. No mapa retornado, A continua
  `arquivo` nos dois casos: a flag decide a precedência na resolução de B.
- **Defeito candidato:** inverter o ramo controlado por `override`.
  O conflito entre as duas fontes deve servir como testemunha.
- **Preparação:** restaurar o ambiente após cada caso e não usar variáveis reais
  da máquina como dados. A função retorna um mapa; não escreve esses valores em
  `os.environ`. Não confundir esse comportamento com `load_dotenv`.

## python-stdnum

### STD-01 — stdnum.br.cpf.validate

**Alvo:** `stdnum/br/cpf.py::validate`.
[Código, descrição e exemplos executáveis](https://github.com/arthurdejong/python-stdnum/blob/52d316200c347b4f3d2b61a77ce746f3d28a3815/stdnum/br/cpf.py).

- **Casos e expectativas:** separadores permitidos, formato inadequado,
  comprimento inadequado e dígitos verificadores incorretos. A função retorna a
  cadeia normalizada ou lança uma exceção, não `True` ou `False`.
- **Referência:** o exemplo publicado `390.533.447-05` produz `39053344705`.
  Alterar apenas seu último dígito mantém formato e comprimento, mas viola a
  verificação. Conferir os dígitos independentemente, sem usar o helper do alvo
  como única justificativa.
- **Defeito candidato:** desativar a comparação dos dígitos verificadores no
  corpo de `validate`; a entrada alterada não deve ser aceita.
- **Preparação:** isolar cada causa antes de exigir `InvalidFormat`,
  `InvalidLength` ou `InvalidChecksum`. Não presumir rejeição de toda sequência
  de dígitos repetidos: esse requisito não está explicitado no corpo consultado.
  Remover os exemplos executáveis das docstrings da visão de geração.

### STD-02 — stdnum.isbn.validate

**Alvo:** `stdnum/isbn.py::validate`.
[Código](https://github.com/arthurdejong/python-stdnum/blob/52d316200c347b4f3d2b61a77ce746f3d28a3815/stdnum/isbn.py)
e [testes](https://github.com/arthurdejong/python-stdnum/blob/52d316200c347b4f3d2b61a77ce746f3d28a3815/tests/test_isbn.doctest).

- **Casos e expectativas:** ISBN de dez ou treze caracteres normalizados,
  separadores, dígitos inválidos, prefixos 978/979, prefixo inadequado e opção
  de conversão. Usar comprimento inválido após a normalização.
- **Referência:** o exemplo publicado `1 85798218 5` retorna `1857982185`
  normalmente e `9781857982183` com conversão. O EAN `7501031311309`,
  também usado nos testes, tem dígito válido, mas provoca `InvalidComponent`
  por não ter prefixo de ISBN.
- **Defeito candidato:** ignorar a opção de conversão em `validate`.
  O ISBN de dez caracteres com conversão solicitada evidencia a diferença.
- **Preparação:** a normalização completa certas entradas de nove caracteres
  com zero inicial; não tratá-las indistintamente como comprimento inválido.
  A validação não comprova registro do livro, grupo ou editora.

### STD-03 — stdnum.es.nif.validate

**Alvo:** `stdnum/es/nif.py::validate`.
[Código](https://github.com/arthurdejong/python-stdnum/blob/52d316200c347b4f3d2b61a77ce746f3d28a3815/stdnum/es/nif.py)
e [testes dos diferentes grupos](https://github.com/arthurdejong/python-stdnum/blob/52d316200c347b4f3d2b61a77ce746f3d28a3815/tests/test_es_nif.doctest).

- **Casos e expectativas:** identificadores com início numérico, prefixos X/Y/Z,
  grupo K/L/M e identificadores de entidades, com formatos normalizados e
  separadores permitidos. Combinar aceitação e rejeição em cada ramo.
- **Referência:** os testes publicados aceitam `11111111H`, `X1111111G`,
  `L1111111G` e `A11111119`, e rejeitam suas variantes `11111111T`,
  `X1111111A`, `L1111111C` e `A11111118`. Revisar a exceção da chamada
  direta: os testes de origem usam também a interface booleana `is_valid`.
- **Defeito candidato:** omitir a chamada ao validador NIE dentro de
  `nif.validate`. A variante inválida `X1111111A` diferencia aceitação
  indevida de rejeição; não substituir o auxiliar por um mock.
- **Preparação:** manter os validadores auxiliares originais e não consultar
  serviços externos para verificar cadastro ou existência de identificadores.

## Pendências para transformar as fichas em referências executáveis

- Preparar ambientes e objetos nos quatro projetos; confirmar que os casos chamam
  os alvos reais e funcionam no avaliador do ContextLab.
- Resolver as ambiguidades de prefixo no Fava e de zero/ausência no wger antes de
  atribuir correção ou defeito aos casos afetados. Registrar exclusões e motivos.
- Escrever os testes reservados, revisar suas expectativas e executá-los no
  original. Depois implementar cada alteração em cópia e validar sua testemunha.
- Conferir que o trecho substituído é único e que a falha é comportamental.
  Rejeitar alterações equivalentes, não exercitadas ou que só impeçam importação.
- Medir cobertura focal e diferenças entre L e R; o plano de casos não demonstra
  por si só contraste de contexto ou viabilidade.
- Fixar o inventário antes de observar as gerações principais. As doze propostas
  não estabelecem quantidade definitiva de defeitos nem exigência de um por alvo.
  O piloto de geração continua usando outros alvos.

As leituras adicionais ficaram em `.build/avaliacao-funcoes-2026-10-22/`, com URLs,
revisões e hashes dos arquivos consultados. Esse cache não integra o Git; os links
fixados acima preservam a identificação das fontes. Nenhum resultado de execução
desses projetos foi produzido nesta etapa.
