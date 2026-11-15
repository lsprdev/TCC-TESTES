# Revisão do protocolo — 18/10/2026

## Decisão e motivação

Por decisão do autor, o TCC passa a avaliar somente o Codex e aumenta de duas para três as repetições por função e estratégia. A mudança concentra o trabalho na pergunta principal — contexto preparado versus exploração autônoma — e reduz a coleta de 144 para 108 gerações. Não decorre de resultados da matriz principal, que ainda não foi executada, nem pressupõe aprovação do orientador ou cálculo de poder estatístico.

| Dimensão | Protocolo vigente |
| --- | --- |
| Projetos Python | 4 |
| Funções por projeto | 3, totalizando 12 funções distintas |
| Agente | 1: Codex, com versão, modelo e configuração fixados |
| Estratégias | 3: local (L), recuperado (R) e autônomo (A) |
| Repetições | 3 sessões novas por função e estratégia |
| Total | 4 × 3 × 1 × 3 × 3 = **108 gerações** |
| Distribuição | 9 por função; 27 por projeto; 36 por estratégia |

A tentativa termina com uma entrega ou falha registrada. Uma entrega pode conter vários casos de teste. Piloto, execução das suítes, avaliação de defeitos e chamadas intermediárias ao modelo não aumentam o número planejado de gerações. Resultados ruins não autorizam regeneração.

## Desenho e interpretação

A estratégia de contexto é o fator comparado; o agente é uma configuração controlada. Todas as estratégias recebem os mesmos alvos e critérios de avaliação. Cada combinação de função e repetição constitui um bloco de três estratégias. A ordem dos blocos e a ordem interna são sorteadas com semente e plano preservados.

Os contrastes principais continuam L–A e R–A; R–L examina o acréscimo de dependências. A análise permanece exploratória, pareada por função e separada por projeto, com peso igual para as funções na síntese. As 108 gerações não são 108 casos independentes. Três repetições permitem observar variação, sem garantir poder estatístico ou generalização para outros agentes.

## Trabalhos futuros

Replicar o experimento com outros agentes, como Claude Code, mantendo alvos, estratégias e critérios de avaliação, permitirá investigar a consistência dos contrastes em diferentes sistemas. Modelos, versões e ferramentas precisarão ser explicitados, com novo piloto e protocolo congelado. O adaptador Claude e seus testes técnicos são preservados como capacidade do instrumento, sem integrar a coleta atual.

## Alinhamento da implementação

A validação de `main` passa da antiga matriz de 216 para a matriz vigente de 108 e continua exigindo Docker. As evidências do piloto passam a exigir Codex em L/R/A, sem exigir Claude. O manifesto genérico de piloto e o modelo de evidências também passam a conter apenas Codex; pilotos podem usar menos alvos e repetições, pois ficam fora da matriz principal.

O sorteio da coleta principal passa a respeitar os blocos descritos na metodologia. Demonstrações e pilotos preservam seu sorteio global. A mudança do código invalida o uso de locks antigos com a nova implementação; os registros existentes devem ser conservados, e novas execuções devem usar diretórios e locks novos após validação.

## Rastreabilidade

A [revisão anterior](historico/REVISAO_ORIENTADOR_2026-10-02.md) registrava 144 gerações e já enumerava a alternativa de 108. Os documentos em `historico/` registram etapas ainda anteriores, incluindo 216. Esses registros e os comentários originais do orientador não são reescritos como se o novo recorte já vigorasse naquela época.

Estado operacional: [STATUS.md](STATUS.md). Verificações: [VERIFICACAO.md](historico/VERIFICACAO.md).
