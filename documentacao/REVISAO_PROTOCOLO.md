# Revisão independente do protocolo experimental

Data de revisão: 13 de setembro de 2026. Esta nota consolida os dois anexos e propõe decisões operacionais; não relata experimento executado. O DOCX é o documento de escopo mais específico: sua matriz de 384 trajetórias prevalece sobre as 480 do relatório anterior. O cronograma preserva os 30 dias propostos no DOCX, com atualização da janela para 14 de setembro a 13 de outubro de 2026; novembro/dezembro são contingência, não um prazo institucional assumido.

## 1. Decisões que precisam permanecer consistentes no texto e nos slides

- Objeto: sistemas agentivos de programação, nas configurações registradas; não comparação isolada de modelos fundamentais.
- Recorte principal: Python, Django e Sphinx como candidatos sujeitos ao piloto; 8 unidades por projeto, 2 agentes, C0–C3, 3 repetições: 2 × 8 × 2 × 4 × 3 = 384 trajetórias.
- Piloto separado: 2 unidades por projeto, 2 agentes, 4 políticas e 1 repetição = 32 trajetórias. Essas quatro unidades não entram na coleta principal.
- C4 é extensão opcional decidida antes da coleta, acrescentando 96 trajetórias; total com C4 = 480. Não apresentar C4 como parte já garantida do desenho.
- C0 contém a assinatura e a implementação focal. Chamá-lo de “sem contexto” contradiz este protocolo. C1 é estrutural; C2 acrescenta usos/documentação/convenções; C3 acrescenta recuperação determinística entre arquivos.
- A comparação estima o efeito dessas políticas concretas, que alteram simultaneamente quantidade e tipo de informação. Não isola o efeito de cada token nem prova que o algoritmo de recuperação supera seleção aleatória com igual orçamento.
- Dois repositórios permitem examinar dois casos; não permitem atribuir diferenças causalmente ao porte. Repetições não aumentam o número de funções independentes.
- O produto entregue agora é um projeto de TCC/protocolo e material de qualificação. Não pode conter resultados, conclusões empíricas ou gráficos apresentados como já medidos.

## 2. Artefato DSR: o que construir e por quê

Hevner et al. caracterizam artefatos como construtos, modelos, métodos ou instanciações e exigem avaliação de sua utilidade. Neste TCC, o método é a política explícita de construção e acesso ao contexto; a instanciação é uma CLI que aplica o método e registra evidências. A contribuição de conhecimento será a explicação das relações observadas entre contexto, efetividade e recursos no recorte, além das condições necessárias para tornar a comparação auditável. Isso pode ser valioso mesmo se C3 não melhorar os testes. [Artigo original de Hevner et al.](https://www.brian-fitzgerald.com/wp-content/uploads/2014/05/Hevner-et-al-2004-misq-des-sci.pdf)

O processo de Peffers et al. possui seis atividades. Aplicação proposta neste projeto: identificar dificuldades e vazamentos; estabelecer requisitos da solução; implementar; demonstrar no piloto; avaliar com protocolo congelado; comunicar código, dados e limites. Não é obrigatório concluir uma atividade para jamais retornar a ela: a versão experimental só é congelada depois dos ajustes formativos. [Registro da revista JMIS](https://www.jmis-web.org/articles/765)

O FEDS distingue finalidade formativa/somativa e ambiente artificial/naturalístico. O piloto será formativo em laboratório; a comparação final será somativa em laboratório. Empregar repositórios reais não significa estudar o uso por equipes reais. A classificação proposta é de avaliação técnica e artificial; não reivindicar avaliação naturalística nem produtividade real de desenvolvedores. [FEDS](https://link.springer.com/article/10.1057/ejis.2014.36)

### Implementação proposta

Python é indicado para a CLI, independentemente de o agente gerar testes para Python ou outra linguagem: permite compartilhar o parser AST e as bibliotecas de análise com o estudo Python. Não é necessário desenvolver uma IDE, painel, fila distribuída ou agente próprio. Bibliotecas existentes podem ser reutilizadas respeitando suas licenças e citando origem, versão e adaptações. A originalidade não depende de reimplementar parsers ou Docker.

| Componente | Entrada → saída | Critério de aceitação proposto |
|---|---|---|
| Inventário | Checkout fixo → símbolos, imports, unidades elegíveis | Símbolos resolvidos e pendências rastreáveis |
| Construtor de contexto | Manifesto + política → pacote e manifesto | Mesmo input produz mesmo hash; limites respeitados |
| Orquestrador | Matriz + ordem sorteada → sessões novas | Cada célula executada ou com ausência explicitada |
| Adaptadores | Comandos/configuração → eventos normalizados | Identidade do sistema e eventos brutos preservados |
| Validador | Teste submetido → diagnóstico limitado | Sem devolver código oculto ou mensagens arbitrárias |
| Avaliador | Teste + programa real → métricas | Denominadores comuns e produção inalterada |
| Analisador | Registros → tabelas, contrastes, figuras | Métricas recalculáveis sem edição manual |

Interface ilustrativa, a implementar:

```bash
python -m tcc_harness inventory --project configs/django.yaml
python -m tcc_harness build-context --tasks tasks.csv --policies C0 C1 C2 C3
python -m tcc_harness pilot --config configs/pilot.yaml
python -m tcc_harness freeze --config configs/main.yaml
python -m tcc_harness run --manifest frozen/experiment.json
python -m tcc_harness evaluate --runs runs/
python -m tcc_harness analyze --runs runs/ --output analysis/
```

Cada etapa deve poder ser retomada por identificador; não repetir geração ruim sob o pretexto de retomar avaliação. O comando `freeze` salva SHAs, digests de imagens, versões, pacotes, unidades, mutantes, ordem, limites e plano de análise.

## 3. C3 concretamente: recuperação determinística

O Context Builder roda no ambiente do pesquisador, antes de abrir o agente. Recebe o checkout congelado e a localização da função. O resultado é um conjunto fechado de trechos, igual para os dois sistemas. Não é necessário treinar embeddings nem chamar uma terceira LLM para decidir os arquivos.

### 3.1 Índice e relações

1. Enumerar arquivos versionados de produção/documentação permitidos; excluir `.git`, segredos, resultados, instruções agentivas e testes reservados.
2. Decodificar o código usando sua codificação declarada; manter o texto original como referência. Registrar caminhos relativos normalizados, hash, intervalo e transformação aplicada.
3. Usar `ast.parse` para mapear funções, métodos, classes, imports e aliases. Identificar símbolos por caminho de módulo e nome qualificado, não apenas pelo nome curto.
4. Resolver `from .tarifas import tarifa as obter_tarifa` para a definição local usando a raiz do pacote. Resolver `import loja.tarifas as t` seguido de `t.tarifa(...)`. Conservar relações não resolvidas como tais; `getattr`, plugins, imports dinâmicos e dispatch não se tornam um grafo perfeito apenas por usar AST.
5. Construir arestas verificáveis de referência, import, uso de tipo, chamada direta resolvida e chamada de produção à unidade. Expandir dependências de saída até dois saltos a partir da unidade. Acrescentar callers diretos ainda ausentes como candidatos, sem expandir indiscriminadamente todo o grafo reverso.
6. Para identificadores sem resolução estática, procurar ocorrências lexicais delimitadas por tokens e rotulá-las como evidência lexical, de menor prioridade. Não afirmar que coincidência de nome demonstra dependência.

A biblioteca AST fornece estrutura e posições de origem, não uma análise completa de chamadas Python. Seus offsets de coluna são bytes UTF-8; é preciso usar extração compatível, como `ast.get_source_segment`, para não recortar errado quando existem acentos. Comentários podem ser preservados extraindo o texto original por intervalos, em vez de reimprimir a AST. [Documentação oficial de ast](https://docs.python.org/3/library/ast.html)

### 3.2 Ordenação e orçamento

Uma ordenação lexicográfica simples é mais fácil de defender que pesos escolhidos depois de observar resultados:

```text
(distância: 1 antes de 2;
 tipo: definição de dependência, tipo/constante auxiliar, uso de produção, ocorrência lexical;
 caminho relativo;
 linha inicial;
 nome qualificado)
```

Nos casos lexicais, usar uma distância sentinela maior que 2, pois não foi demonstrada distância no grafo. Publicar a tupla completa de cada candidato e a razão de inclusão/omissão.

| Pacote | Limite inicial para o piloto | Regra de preservação |
|---|---:|---|
| C0 | 12.000 caracteres | Trecho focal indivisível |
| C1 | 30.000 no total | C0 + arquivo completo + declarações necessárias |
| C2 | C1 + até 15.000; portanto até 45.000 | Conteúdo de C1 não é removido |
| C3 | 60.000 no total | Conteúdo de C2 não é removido |

Contar caracteres Unicode do pacote serializado, incluindo cabeçalhos, caminhos e separadores. Contar o envelope operacional separadamente; registrar também bytes UTF-8. Esses números são escolhas do protocolo para o piloto, não recomendações extraídas dos artigos e não capacidade máxima dos provedores.

Uma maneira simples de garantir a cumulatividade literal é preservar um bloco focal imutável e acrescentar os demais componentes em ordem. Como C1 inclui o arquivo completo, haverá repetição do corpo focal. Essa redundância deve ser explícita e contada no orçamento. Se optar por deduplicação de intervalos, declarar que a inclusão é informacional e auditar que nenhum trecho anterior desapareceu; não afirmar simultaneamente prefixo byte a byte e remoção de trechos redundantes. A primeira opção é mais simples para o MVP.

Para C3, deduplicar componentes idênticos já existentes; não remover componentes de C2 para acomodar candidatos. Se um candidato não cabe, registrá-lo como omitido por orçamento e continuar examinando os seguintes. Não truncar uma função no meio nem interromper a lista no primeiro item grande.

```python
def construir_c3(c2, candidatos, limite=60_000):
    pacote = list(c2)                 # elementos anteriores imutáveis
    omitidos = []
    for item in sorted(candidatos, key=chave_deterministica):
        if ja_incluido(item, pacote):
            continue
        if len(serializar(pacote + [item])) <= limite:
            pacote.append(item)
        else:
            omitidos.append((item.id, "orcamento"))
    assert len(serializar(pacote)) <= limite
    assert pacote[:len(c2)] == c2
    return pacote, omitidos
```

Exemplo apenas de orçamento: C2 ocupa 43.000 caracteres. C3 possui 17.000 restantes. Um componente de 8.000 entra, outro de 12.000 é omitido, outro de 5.000 entra; total 56.000. A ordem e as omissões constam do manifesto. C3 não precisa ocupar todo o limite. Se não houver candidatos adicionais, registrar C3 = C2 nessa tarefa; não fabricar contexto para obrigar uma diferença.

C2 também deve ser congelado: até dois usos de produção, dois trechos documentais e dois testes vizinhos, mais fixtures/configuração no limite. Usos que revelem contratos podem ser pertinentes; testes que chamem a unidade direta ou indiretamente ficam reservados. Uma triagem estática e rastreamento da suíte de referência ajudam, mas não garantem ausência de contaminação de treinamento.

## 4. Isolamento: o que o agente realmente poderá conhecer

São necessários três papéis lógicos: preparação/referência pelo pesquisador; geração com pacote restrito; validação/avaliação com produção completa. O ambiente de validação precisa da produção, mas não precisa expor os testes de referência. Guardá-los em outro ambiente de pesquisa diminui a superfície de vazamento.

O container do agente contém apenas pacote, ferramentas permitidas e diretório de saída. O pacote é somente leitura. Não contém checkout, `.git`, instalação importável do projeto, caches de fontes, volumes do computador do aluno, socket Docker, arquivos de memória ou sessões anteriores. As credenciais de inferência ficam no caminho autorizado para acessar o provedor; o processo que executa testes não as recebe.

Uma pasta ou worktree separada não restringe leitura por si só. O controle deve ser realizado por namespaces/montagens/permissões e interfaces restritas, com testes de escape de caminho e links simbólicos. Não oferecer shell geral conectado ao avaliador. Desabilitar navegação externa e downloads; se a CLI precisa de rede para inferência, restringir a saída aos endpoints necessários ao serviço, em vez de afirmar “sem rede” para todo o agente.

O adaptador precisa conservar o sistema avaliado. Se as CLIs não permitirem ferramentas controladas, avaliar no piloto uma interface SDK documentada que mantenha o loop do produto. Trocar silenciosamente Codex/Claude Code por chamadas diretas a modelos altera o objeto da pesquisa e deve ser declarado como mudança de escopo.

### 4.1 Não usar mensagem de exceção como canal livre

O teste Python executado no avaliador pode tentar ler o código por introspecção e imprimi-lo, colocá-lo em uma exceção ou incorporá-lo ao identificador de um caso parametrizado. Por isso sanitizar apenas caminhos em um traceback não é suficiente.

O validador deve transformar relatórios em campos limitados: enumeração de etapa (`syntax`, `collection`, `execution`), enumeração de falha (`IMPORT_ERROR`, `ASSERTION_FAILURE`, `TIMEOUT`, `OTHER`) e localização no teste submetido. Nomes de exceções customizadas são mapeados para `OTHER`; não devolver mensagens arbitrárias, valores esperados/obtidos, parâmetros, stdout/stderr, warnings ou identificadores calculados pelo teste. Mensagens sintáticas podem ser reconstruídas a partir do próprio arquivo que o agente acabou de enviar.

```json
{"status":"failed","phase":"execution",
 "code":"ASSERTION_FAILURE","submitted_test_line":12}
```

O envelope e o esquema são os mesmos para todos. O conteúdo retornado não será idêntico, pois depende do teste. Feedback mesmo binário revela comportamento; portanto o tratamento é uma política de contexto estático com feedback limitado. Não prometer ausência absoluta de informação dinâmica.

No piloto, tentar exfiltrar sentinelas por leitura direta, `..`, symlink, import, `inspect.getsource`, stdout, exception message, nomes parametrizados, arquivos de resultados e subprocessos. Verificar que nenhum conteúdo sentinela chega aos eventos visíveis ao agente. Esses ensaios documentam as barreiras testadas; não equivalem a prova formal contra qualquer programa adversarial. Não escrever que simples regex garante isolamento.

## 5. Uma trajetória completa, sem ambiguidades de “tentativa”

1. Selecionar uma célula da ordem previamente sorteada, por exemplo Sphinx/unidade U07/Claude Code/C2/repetição 2.
2. Validar manifests, hashes e imagem; iniciar sessão e ambiente novos.
3. Fornecer mesmo envelope operacional e pacote correspondente. Os nomes C0–C3 não precisam ser apresentados ao agente.
4. Capturar a primeira entrega em arquivo imutável `attempt_1.py` antes de feedback. A avaliação dessa versão é o first-pass.
5. Rodar uma validação externa. Passou e coletou testes: encerrar geração. Falhou: devolver diagnóstico limitado.
6. Permitir `attempt_2.py` e, se necessário, `attempt_3.py`. São três validações totais e no máximo dois reparos. Toda chamada ao validador consome esse orçamento; não permitir invocações ocultas por ferramenta alternativa.
7. Encerrar por sucesso, terceira validação ou teto de cinco minutos, valor a confirmar no piloto. Não selecionar retrospectivamente a versão com maior mutação.
8. Se o tempo acabou durante reparo, conservar como final a última submissão completa; registrar que não recebeu todas as validações possíveis. Ausência de arquivo completo é falha de geração. Submissões parciais não substituem um arquivo previamente completo.
9. Executar a suíte final em três processos limpos; essa checagem ocorre fora do loop e não concede reparo adicional. Registrar instabilidade observada, sem afirmar que três execuções provam determinismo.
10. Medir cobertura inicial/final; executar mutação na versão final para conter custo. Nenhuma cobertura ou informação de mutantes retorna ao agente.

Comparar sempre os mesmos limites externos e registrar esforço/modelo internos. Rótulos de esforço de produtos diferentes não garantem igualdade de computação. Falha do serviço, limite de conta e queda do container são categorias de infraestrutura; não confundi-las com testes ruins. Permitir no máximo uma recuperação de falha comprovadamente externa com configuração igual, mantendo o original; não regenerar até dar certo.

## 6. Métricas e denominadores

Validade de execução exige: sintaxe válida, pelo menos um teste ativo coletado, execução da unidade focal, suíte passando na produção original nas verificações finais e respeito ao escopo. Separar flags de análise sintática, coleta, aprovação e política. Identificar todo-skip, todo-xfail, ausência de verificação comportamental, alteração de produção e mock da própria unidade. Uma varredura AST é apenas triagem: alias e indireções exigem inspeção. Para não atribuir uma classificação perfeita a uma amostra, fazer revisão básica de conformidade em todas as suítes finais, com rótulos cegos quando possível, e análise qualitativa aprofundada em 32 suítes selecionadas previamente.

Cobertura não é prova de efetividade. Inozemtseva e Holmes observaram correlação baixa a moderada após controlar tamanho de suíte, no seu estudo de programas Java. Isso justifica combinar instrumentos, sem extrapolar seus coeficientes para Python. [Texto dos autores](https://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf)

### Cobertura focal

Reportar linhas executáveis cobertas / linhas elegíveis da unidade e saídas de ramificação cobertas / saídas elegíveis da unidade. Filtrar o relatório por região focal, definir tratamento de aninhamento e excluir a mera execução de import da interpretação de que a função foi exercitada. Unidades sem ramos recebem `NA` para cobertura de ramificações. coverage.py registra transições origem–destino e oferece informação de ramos em JSON; o mapeamento focal deve ser validado na versão fixada. [Documentação oficial](https://coverage.readthedocs.io/en/latest/branch.html)

### Mutação

Antes da geração principal, construir o inventário de mutantes de cada unidade. Selecionar até 40 por unidade com semente, estratificação por operador e localização; utilizar mínimo inicial de 10 elegíveis como critério de piloto. O conjunto permanece igual em todos os agentes/políticas/repetições. Não exigir que a suíte original mate um mutante para torná-lo elegível: isso selecionaria defeitos fáceis para a referência e mudaria o objeto da avaliação.

Não deixar a ferramenta determinar quais mutantes existem com base nos testes de cada condição. A documentação atual de mutmut informa que, por padrão, muta funções chamadas e permite filtragem adicional por linhas cobertas. Essa propriedade exige inventário independente da suíte gerada; apenas definir `mutate_only_covered_lines=false` não basta para garantir denominador comum. Escolher antes da coleta uma integração que execute patches fixos, ou Cosmic Ray, caso a versão de mutmut não exponha o controle necessário. [mutmut](https://mutmut.readthedocs.io/en/latest/), [Cosmic Ray](https://cosmic-ray.readthedocs.io/en/latest/)

Classificar cada avaliação como morto, sobrevivente/não exercitado, timeout ou falha de infraestrutura. Excluir do inventário comum apenas mutantes estruturalmente inválidos e equivalentes cuja equivalência tenha sido justificada, sempre para todas as condições. Um erro no programa mutado pode ser um defeito detectado legítimo; não excluir automaticamente qualquer falha de import. Não declarar sobreviventes equivalentes sem demonstração.

Para uma unidade com conjunto elegível M e suíte válida:

```text
MS_conservador = mortos / |M|
MS_superior_timeout = (mortos + timeouts) / |M|
```

Timeout de mutante permanece no denominador e não conta como morto no desfecho conservador. Falha de infraestrutura não vira sobrevivente nem desaparece do denominador: repetir a avaliação, sem nova geração; persistindo, a medição de mutação fica ausente e sua causa é divulgada.

Definir efetividade por tarefa de forma por partes, pois MS não existe para suíte inválida:

```text
Q = 0, se saída inválida por geração/teste;
Q = MS_conservador, se válida e avaliação concluída;
Q = NA, se medição inviável por infraestrutura.
```

Não escrever simplesmente `V × MS` e depois multiplicar `0 × NA` no código. Apresentar conjuntamente taxa de validade, Q considerando falhas de geração, e MS condicionado às válidas. Caso contrário pode parecer melhor um sistema que raramente produz testes, mas acerta uma suíte forte.

Exemplo hipotético: 40 mutantes, 24 mortos, 14 sobreviventes e 2 timeouts: MS = 60%; limite superior = 65%. O mesmo inventário com suíte inválida produz Q = 0. Mutação aproxima capacidade de detectar determinadas perturbações; não demonstra detecção de todo bug real. Just et al. encontraram evidência de associação entre detecção de mutantes e falhas reais, mas também limitações; seu estudo não estabelece equivalência universal entre os dois. [Artigo dos autores](https://homes.cs.washington.edu/~rjust/publ/mutants_real_faults_fse_2014.pdf)

## 7. Custo, tempo e viabilidade

Guardar eventos brutos do provedor e normalizar categorias sem dupla contagem. Nem todo campo de tokens existe em todas as CLIs. Campo ausente deve ficar `NA`, não zero. Separar entrada sem cache, cache lido/escrito, saída e outras cobranças conforme o esquema documentado de cada versão. Não tratar tokens de provedores distintos como unidade física universal.

Se houver assinatura, o custo marginal por execução pode não ser observável. Relatar assinatura separadamente, tokens e tempo; preço equivalente de API será estimativa, identificada como tal. Não imputar preço de API à assinatura como gasto efetivamente cobrado.

```text
custo_por_suite_valida = custo_total_da_condicao / n_validas
```

Se `n_validas=0`, o quociente é indefinido e o gasto total permanece informado. Manter custo por tarefa como eixo primário, que inclui falhas. Medir também preparo humano de C2, indexação C3, geração, validação e mutação; a preparação não é gratuita.

Com 384 trajetórias e teto de cinco minutos, geração serial possui teto nominal de 32 horas, excluindo preparação e avaliação posterior. Com até 40 mutantes por trajetória válida, o máximo é 15.360 execuções de mutantes: 42,7 horas a dez segundos ou 128 horas a trinta segundos por execução. São cálculos de planejamento, não duração medida. O piloto deve estimar percentis de latência e custo por célula, pois uma média geral pode esconder C3 caro ou projeto com mutação lenta.

## 8. Análise estatística sem pseudorreplicação

O bloco principal é a unidade focal: 16 unidades, 8 em cada projeto. As três repetições de uma configuração são medidas repetidas, e não três novas funções. Primeiro calcular média de Q e custo por unidade × agente × política, preservando os dados individuais. Descrever distribuição entre repetições, não selecionar a melhor.

Contrastes principais previamente definidos: C1–C0, C2–C1 e C3–C2 dentro de cada agente; família de seis contrastes. Para cada unidade calcular a diferença entre médias das três repetições. A síntese dá peso igual às 16 unidades; como há oito por projeto, também mantém pesos iguais entre projetos.

Apresentar estimativas de diferença em pontos percentuais, pontos individuais e intervalos exploratórios. Para bootstrap, reamostrar unidades inteiras dentro de cada projeto, levando junto todas as políticas, agentes e repetições; 10.000 reamostragens com semente registrada é uma escolha operacional. Não reamostrar as 384 linhas como independentes. Com poucas unidades e possíveis dependências de módulo, os intervalos são aproximados e a inferência é exploratória; mostrar os resultados por projeto e reconhecer correlação residual.

Se executar testes de hipóteses, usar procedimento pareado apropriado. Permutação pareada requer intercambialidade sob a hipótese nula; Wilcoxon exige cuidado com simetria das diferenças, zeros e empates. Não escolher o teste depois de observar qual oferece p menor. Corrigir a família dos seis contrastes por Holm. Comparações entre agentes e estratos de dependências são secundárias. Arcuri e Briand fundamentam a necessidade de tratar aleatoriedade e análise adequada; não determinam as três repetições, os 16 blocos ou os parâmetros aqui propostos. [Registro Wiley](https://onlinelibrary.wiley.com/doi/abs/10.1002/stvr.1486)

Ausência de significância não demonstra equivalência. Uma margem prática, por exemplo cinco pontos em Q, só pode embasar conclusão de não inferioridade/equivalência se previamente justificada, com análise e precisão compatíveis. Nesta amostra, priorizar magnitudes e incerteza e escrever “não foi possível distinguir” quando cabível.

A figura custo × Q usa métricas separadas, sem nota ponderada arbitrária. Um ponto parecer dominado em médias não garante dominação estatística: mostrar incerteza e heterogeneidade das tarefas. As conclusões devem identificar configurações, projetos, versões e limites.

## 9. Exemplo contínuo recomendado para explicar à banca

Usar o exemplo fictício de frete do DOCX, explicitamente rotulado didático. C0 revela condição `peso <= 5`; C1 revela estrutura de `Cliente`; C2 revela documentação/usos; C3 acrescenta tabela de tarifas. Não afirmar que uma política é incapaz de inferir o resultado sem a informação adicional.

No exemplo, zona sul possui base 10, cada quilo acima de 1 adiciona 3 e VIP até 5 kg recebe 20% de desconto. Resultados calculados: 2 kg VIP = 10,40; 5 kg VIP = 17,60; 6 kg VIP = 25,00. Um mutante `peso < 5` é detectado pelo caso de 5 kg com verificação de 17,60. O teste `isinstance(resultado, float)` pode visitar o ramo sem perceber a alteração. Esse contraste explica cobertura e mutação melhor que três definições isoladas.

O código didático de tarifa usa indexação em dicionário: zona desconhecida lança `KeyError`, não `ValueError`. Se o exemplo documental disser apenas “zonas inválidas são rejeitadas”, não há contradição; se prometer um tipo específico, ajustar código e texto conjuntamente. Peso não positivo, por sua vez, lança `ValueError`.

## 10. Cronograma de 30 dias: 14/set.–13/out. de 2026

| Período | Entrega concreta | Critério para avançar |
|---|---|---|
| 14–16/set. | Revisão, requisitos, ambientes e inventário de candidatas | Tema delimitado, versões candidatas instaláveis |
| 17–20/set. | CLI mínima, construtor, isolamento e piloto de 32 trajetórias | Pacotes auditáveis, sentinelas bloqueadas, custo viável |
| 21–23/set. | Ajustes finais e congelamento do protocolo | Unidades, agentes, limites, mutantes e ordem registrados |
| 24–30/set. | Coleta principal e avaliação em lotes | 384 células concluídas ou ausências justificadas |
| 1–6/out. | Análise, auditoria qualitativa e resultados | Tabelas reproduzíveis e ameaças discutidas |
| 7–10/out. | Monografia integrada e apresentação | Versão completa para revisão |
| 11–13/out. | Correções, ensaio e pacote de reprodução | Entrega pronta conforme calendário institucional |

As datas finais são metas de trabalho, não calendário institucional confirmado. A janela é concentrada e depende de demonstrar viabilidade do MVP/piloto até 20/set.; a escrita começa no primeiro dia. Se o piloto não couber no orçamento, reduzir para seis unidades por projeto (288 trajetórias) antes da coleta principal, mantendo políticas e repetições. Se a infraestrutura ou revisão exigir mais tempo, uma extensão para novembro/dezembro deve ser negociada como contingência. C4, interface visual e bugs históricos são extensões dispensáveis. Não retirar tarefas porque um agente teve desempenho ruim.

## 11. Referências verificadas e alcance da verificação

Arquivo complementar `protocol_refs.bib` contém metadados dos artigos DSR, cobertura, mutação e documentação técnica. Hevner, FEDS, Inozemtseva e Just: texto original disponível e trechos pertinentes conferidos. Peffers: metadados e seis atividades conferidos no registro da própria revista. Arcuri/Briand: metadados e resumo conferidos no registro Wiley; não atribuir ao artigo parâmetros estatísticos específicos sem leitura da seção correspondente. Documentação técnica: páginas oficiais consultadas em 13/set./2026; versions e opções finais precisam ser fixadas no piloto.
