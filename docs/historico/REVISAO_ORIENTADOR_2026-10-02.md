# Revisão das observações do orientador

> Registro da revisão anterior. A decisão de 18/10/2026 substitui a matriz abaixo por **108 gerações, somente Codex e três repetições**. Consulte o [protocolo vigente](../REVISAO_PROTOCOLO_2026-10-18.md) e o [status](../STATUS.md). A rastreabilidade histórica foi preservada.

Base: main d5d519e7e4559c38bc83f7acc48990a1cb316e3c. Fontes: PDF comentado de 01/10/2026, imagem com tipologia de artefatos DSR e ponderações de 02/10/2026 enviadas pelo autor. Os anexos DOCX e relatório de pesquisa foram lidos como contexto histórico; a main foi a base da revisão.

## Decisão anterior sobre os agentes e contagem

Mantidos Codex e Claude Code como fator secundário. A estratégia de obtenção/disponibilização de contexto é o fator principal; os contrastes são feitos dentro de cada agente. Não se pretende isolar diferenças de modelos nem ranquear fornecedores.

| Desenho | Cálculo | Total |
|---|---|---:|
| Adotado naquela revisão (superado) | 4 projetos × 3 funções × 2 agentes × 3 estratégias × 2 repetições | 144 |
| Alternativa com um agente e duas repetições | 4 × 3 × 1 × 3 × 2 | 72 |
| Alternativa com um agente e três repetições | 4 × 3 × 1 × 3 × 3 | 108 |

Por função: 12 gerações. Por projeto: 36. Por agente: 72. Por estratégia: 48. São doze funções distintas. Piloto e avaliações posteriores não entram nessa contagem. A indicação de 108 com um agente exige três repetições, diferentemente da matriz de 144. Manter dois agentes preserva a comparação já prevista e permite observar a consistência dos contrastes; a redução para um agente pode ser discutida antes do congelamento se o piloto indicar inviabilidade.

## Rastreabilidade das correções

| Observação | Alteração |
|---|---|
| Resumo: “a preparação de”, DSR e tipo do artefato | Resumo reescrito e abstract sincronizado; instanciação e etapas de Peffers explícitas |
| JSON ausente | Incluído na lista de siglas |
| Sumário inteiramente em negrito | Seções e páginas de seções com fonte normal; capítulos mantêm hierarquia visual |
| Estrangeirismos realçados | Itálico nos termos destacados, preservando identificadores de código |
| Redação da delimitação e contagem | Totalização revisada e explicação dos casos de teste entre parênteses |
| Objetivos | Marcadores sem numeração, ponto e vírgula e “; e” antes do último |
| Situação desta versão | Removida; status em STATUS.md |
| Explicação de cobertura | Exemplo concreto e denominadores separados de aprovação e cobertura |
| DSR: tipo, avaliação, validação e responsáveis | Instanciação; autor executa piloto e coleta, orientador revisa protocolo e interpretação |
| L/R/A definidos tardiamente | Nome e significado na primeira ocorrência do resumo e introdução |
| Coluna Quantidade | Valores centralizados |
| Dois agentes | Justificativa e papel secundário no desenho; alternativas corretas acima |
| Diversidade | Quatro projetos e três funções por projeto |
| Pré-processamento, tempo, tokens e dinheiro | Parâmetros versionados, intervalos de tempo, entrada/saída e categorias de custo |
| Estratégias de contexto | L/R/A tratadas como estratégias, não escala ordinal de quantidade |
| Repositório sanitizado | Regras, exclusões, transformações, manifesto e derivação comum de L/R |
| Dependência direta em R | Definição operacional estática, escopo, categorias, ambiguidades e profundidade um |
| Referências metodológicas | March e Smith (1995), Kitchenham et al. (2002), Jedlitschka e Pfahl (2005) |

## Referências e limites da consulta

- March e Smith: tipologia de construtos, modelos, métodos e instanciações, conferida no registro editorial (DOI 10.1016/0167-9236(94)00041-2).
- Kitchenham et al.: texto disponibilizado pela UFPE consultado; planejamento, coleta, análise e relato de pesquisa empírica (DOI 10.1109/TSE.2002.1027796).
- Jedlitschka e Pfahl: registro, resumo e metadados conferidos no portal da Universidade de Lund; utilizados para organização e transparência do relato, sem alegar leitura do texto integral (DOI 10.1109/ISESE.2005.1541818).
- O trecho sobre aviação e a imagem enviada foram considerados para a escolha de instanciação. Não foi inserida uma citação direta atribuída a Vaishnavi et al. (2019): o trecho não informa página nem documento de origem e a fonte online encontrada é uma revisão posterior, com outros metadados. A classificação foi sustentada em March e Smith. Incorporar a passagem literal exige localizar a edição de 2019 e sua página.

Os realces sem texto no PDF foram tratados como indicações editoriais, especialmente de estrangeirismos; não se inventaram comentários associados a eles. O histórico anterior foi preservado em historico/ com aviso de que não representa o protocolo vigente.
