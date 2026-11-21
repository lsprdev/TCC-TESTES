# Exercício das três estratégias no câmbio

Executado em 01/11/2026, horário de Brasília. O nome do lote usa UTC:
`20261102-020722-a321cd`. Este é um exercício de aprendizado com o projeto
autoral de câmbio, fora das 108 gerações da amostra principal.

Por decisão do autor, a preparação das seis funções de python-dotenv e
python-stdnum fica para depois. A sequência de aprendizado é câmbio com L/R/A,
seguido de outro projeto didático que exponha uma API.

## O que foi executado

- Função: `cambio.conversao.converter_para_brl`.
- Uma geração por estratégia L/R/A: **três gerações**, cada uma com sua suíte.
- Codex CLI `0.164.0`, modelo `gpt-6-luna`, configuração mantida entre estratégias.
- Limites: 30.000 caracteres de contexto, 20 consultas às ferramentas,
  120 segundos de geração e 20 segundos por execução do avaliador.
- Avaliação Docker, sem defeitos controlados configurados.
- Instrumento correspondente ao commit `ce1ee0f`, sem alterações em seu código.

O plano foi configurado com `contextlab cambio configure --conditions L R A
--repetitions 1`. A ordem sorteada foi R, L e A. O `setup` construiu a imagem
porque a tag configurada estava ausente, aproveitando camadas em cache.
O comando `contextlab cambio run --max-runs 3` validou as referências de câmbio,
congelou o novo lote, chamou o agente três vezes e avaliou as entregas.

A imagem usada neste lote é identificada pelo Docker como
`sha256:011c59811e1db65c75dc7c40a8e1334b441b2e83d267643bb77c645ac8221240`.
O identificador efetivo também fica no lock; não se pressupõe que seja a mesma
imagem dos lotes anteriores.

## O que mudou entre as estratégias

| Estratégia | Material e comportamento observados |
|---|---|
| L — local | Recebeu o arquivo da conversão no contexto inicial, com 1.251 caracteres incluindo a identificação do arquivo. Não fez consultas às ferramentas. |
| R — recuperado | Recebeu exatamente o mesmo contexto de L. Não houve dependência direta em outro arquivo local para acrescentar. Não fez consultas às ferramentas. |
| A — autônomo | Começou sem texto de código no contexto inicial, com cinco arquivos de produção disponíveis para consulta. Listou arquivos e leu `conversao.py` e `__init__.py`. |

Em A, `agent/tool_audit.json` registra três consultas, nesta ordem:

1. `list_files`, na raiz da área permitida.
2. `read_file`, para `src/cambio/conversao.py`.
3. `read_file`, para `src/cambio/__init__.py`.

Foram contabilizados 1.603 caracteres entregues nessas respostas, incluindo
identificações dos arquivos. Não são contagens de tokens. Os outros arquivos
estavam disponíveis, mas não há leitura deles nessa auditoria.

**L e R são iguais neste alvo.** Resultados distintos entre suas entregas não
demonstram efeito de contexto adicional. O exercício permite conhecer o fluxo
das três estratégias, mas não exercita a inclusão efetiva de uma dependência
local em R. Para isso, o próximo exercício deverá incluir uma função que chame
outra função de um módulo local.

## Resultados preservados

| Estratégia | ID da tentativa | Casos coletados | Passaram | Casos com erro | Situação |
|---|---|---:|---:|---:|---|
| R | `20261102-020722-a321cd/01` | 31 | 31 | 0 | Aguardando revisão |
| L | `20261102-020722-a321cd/02` | 23 | 23 | 0 | Aguardando revisão |
| A | `20261102-020722-a321cd/03` | 32 | 31 | 1 | Reprovada |

As gerações e as avaliações das três tentativas concluíram, sem falhas de
infraestrutura registradas. L e R cumpriram os critérios automáticos; a
aprovação ainda depende da inspeção humana. Nenhuma revisão foi registrada
nesta etapa e nenhuma entrega foi corrigida.

A quantidade de casos é uma decisão do gerador. Produzir 31 casos em vez de 23
não demonstra, por si só, maior qualidade. Uma repetição por condição também
não permite concluir que uma estratégia é superior.

## Por que A foi reprovada

O erro ocorreu em `test_preserva_precisao_do_contexto_decimal_global`, na
linha 80 da entrega de A. O teste reduziu a precisão decimal global para dois
algarismos e chamou a função. Depois tentou calcular a expectativa usando essa
mesma precisão reduzida:

```python
(Decimal("123456789.123") * Decimal("9.87654321")).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP
)
```

Esse cálculo levantou `decimal.InvalidOperation` antes de concluir a comparação.
A mensagem aponta para o cálculo da expectativa no teste, após a chamada à
função. A conferência independente com precisão suficiente produziu
`1219326312.34116750483`, ou `1219326312.34` após arredondar para centavos.
A reprodução isolada da expressão com precisão dois confirmou a exceção,
sem reexecutar ou alterar a entrega gerada.

O `show` apresenta **“31 passaram · 1 com erro”**. O pytest registra esse caso
como falho, e o ContextLab identifica uma exceção de execução. É um problema
do teste entregue, sem indício de falha do Docker nessa avaliação.

As três avaliações registraram cobertura bruta das 11 linhas e 8 saídas de
ramificação focais. Isso é diagnóstico: a cobertura principal continua não
aplicável enquanto a suíte não estiver aprovada. Nenhum resultado de detecção
de defeitos foi medido, pois não há inventário configurado neste exercício.

## Como acompanhar no terminal

Comece pela entrega L, depois R e A. Estes comandos apenas consultam registros:

```bash
contextlab cambio runs
contextlab cambio show 20261102-020722-a321cd/02 --code
contextlab cambio show 20261102-020722-a321cd/01 --code
contextlab cambio show 20261102-020722-a321cd/03 --code
```

Para ver o material preparado pelas configurações atuais:

```bash
contextlab cambio context --condition L
contextlab cambio context --condition R
contextlab cambio context --condition A
```

O comando `context` usa a configuração e as fontes atuais. Para auditar o que
foi usado no lote, consulte o `context.json` de cada tentativa. Em A, compare
os arquivos disponíveis com as leituras em `agent/tool_audit.json`.

Ao inspecionar L e R, verifique se as expectativas fazem sentido, se a função
alvo foi chamada sem substituição por mock e se a produção foi preservada.
Quando concluir essa leitura, a revisão pode ser registrada com:

```bash
contextlab cambio review 20261102-020722-a321cd/02
contextlab cambio review 20261102-020722-a321cd/01
```

`review` reexecuta os testes em Docker e registra as respostas do responsável.
Exige a implementação e o ambiente compatíveis com o lock. Não use `run` para
apenas consultar estas tentativas: um novo `run` inicia outro lote e gera novas
entregas. A [referência de comandos](https://github.com/lsprdev/contextlab/blob/main/docs/COMANDOS.md) explica os
parâmetros, e o [guia das saídas](https://github.com/lsprdev/contextlab/blob/main/docs/SAIDAS.md) detalha os arquivos.

## Próxima experiência

Depois de acompanhar os resultados do câmbio, criar uma API didática pequena,
com regras de negócio separadas da camada HTTP. Incluir uma dependência local
real para observar o acréscimo de R. Na avaliação, distinguir o teste direto
da regra do teste de uma rota HTTP e registrar quais foram efetivamente
exercitados. Essa API também ficará fora dos quatro projetos principais.

Os 89 arquivos das execuções anteriores de câmbio foram comparados por hash
antes e depois deste lote e permaneceram idênticos. As novas saídas ficam em
`projects/cambio/runs/20261102-020722-a321cd/`, ignoradas pelo Git.
