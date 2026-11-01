# Exemplo executável: regra de frete

Este código é **autoral e didático**. Não é extraído de Django, Sphinx ou dos repositórios que serão usados no experimento. Não implementa o harness e não chama Codex, Claude Code ou qualquer LLM.

## Regra usada

- Peso menor ou igual a zero gera `ValueError`.
- A tarifa-base é 10 para `SUL` e 20 para `NORTE`; zona desconhecida gera `ValueError`.
- Cada quilograma acima do primeiro acrescenta 3 ao valor, com cálculo proporcional para frações de quilograma.
- Clientes VIP recebem 20% de desconto quando o peso é menor ou igual a 5 kg.
- O resultado é arredondado para duas casas decimais.

As unidades monetárias e tarifas são fictícias. A implementação usa `float` para manter o exemplo curto; este código não pretende ser uma implementação financeira de produção.

## Executar

Requer Python 3.10 ou superior. A partir desta pasta:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python demonstracao.py --saida resultado_demonstracao.json
```

No Windows, ative com `.venv\Scripts\activate`. `pytest.ini` permite coletar arquivos nomeados `teste_*.py`.

## O que observar

`teste_fraco.py` verifica apenas se o frete é não negativo. `teste_forte.py` verifica valores esperados, o limite de 5 kg, o caso não VIP e a rejeição de entradas inválidas. Os dois conjuntos passam na implementação original.

O runner `demonstracao.py` cria cópias em diretórios temporários e introduz, um por vez, três defeitos fixos:

| Mutante | Alteração | Comportamento incorreto |
| --- | --- | --- |
| `limite_exclusivo` | `peso <= 5` → `peso < 5` | VIP perde o desconto em exatamente 5 kg |
| `desconto_incorreto` | fator `0.8` → `0.9` | desconto cai de 20% para 10% |
| `tarifa_incorreta` | tarifa SUL `10.0` → `12.0` | frete começa com tarifa incorreta |

Os arquivos originais são preservados. Cada combinação de variante e suíte usa uma pasta separada. O JSON contém as contagens do relatório JUnit do pytest, saída completa, versões e uma síntese por suíte. Uma falha de asserção só conta como detecção quando a suíte passa no original; erros de execução são registrados separadamente.

O resultado esperado é: teste fraco detecta **0 de 3** defeitos e teste forte detecta **3 de 3**. Isso ilustra por que uma asserção com resultado esperado pode detectar erros que uma condição permissiva não detecta.

O arquivo `resultado_demonstracao.json` registra uma execução efetivamente realizada com Python 3.12.14 e pytest 9.1.1: os sete testes passaram no original; a suíte fraca detectou 0 de 3 mutantes e a forte detectou 3 de 3, sem erros de execução. Os detalhes de cada falha estão no JSON. Reexecutar o comando com `--saida` substitui esse relatório pela execução local.

**Limite da demonstração:** os mutantes foram escolhidos manualmente para esses casos. A demonstração não mede cobertura, custo, tempo de agentes, robustez geral nem um escore representativo de mutação. O teste forte ainda não esgota as regras possíveis. Esses números não são resultados do experimento científico proposto no TCC.
