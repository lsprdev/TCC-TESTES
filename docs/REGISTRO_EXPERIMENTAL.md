# Dados registrados no experimento

Este guia reúne os dados que deverão ser preservados para conferir e reproduzir
o experimento. O conteúdo foi transferido do antigo Apêndice A para a documentação
operacional do projeto; os procedimentos e as métricas continuam descritos nos
capítulos de metodologia, artefato e experimentos.

O protocolo prevê **108 tentativas de geração**: quatro projetos, três funções
por projeto, Codex, três estratégias (L/R/A) e três repetições. Esta lista define
registros planejados; não apresenta resultados da coleta principal.

## Manifesto principal

Registre projetos e revisões, funções e caminhos, justificativas de seleção,
versões do ambiente, versão do Codex e identificador do modelo, estratégias,
repetições, prompt e limites congelados. Marque dados indisponíveis como tais
e mantenha credenciais fora do manifesto.

## Campos mínimos por tentativa

| Grupo | Dados a conservar |
|---|---|
| Identificação | Projeto, revisão, função, agente, modelo, condição, repetição e ordem da execução. |
| Contexto | Arquivos permitidos, hashes, trechos entregues, leituras solicitadas, caracteres e dependências não resolvidas. |
| Entrega | Arquivo gerado, hash, término normal ou motivo de interrupção. |
| Execução | Contagens coletadas, falhas, erros, aprovação no original e classificação de incidentes. |
| Qualidade | Cobertura focal com denominadores; defeitos elegíveis, detectados e inconclusivos. |
| Pré-processamento | Versões de Python/AST, preparação do repositório, resolução de nomes, profundidade, ordenação, orçamento, candidatos, exclusões, cache e reutilização. |
| Esforço | Tempos de preparação do repositório, análise, montagem, geração e avaliação; horas de preparação humana; tokens de entrada/saída, cache e raciocínio, origem e ausência da medição. |
| Custo | Moeda, modalidade, modelo, data e fonte da tarifa; custo observado ou estimado, assinaturas separadas e regra de rateio. |

Fonte: proposta deste trabalho. Registre os parâmetros do piloto antes da coleta,
sem atribuir à literatura valores que ela não recomenda.

## Referências e defeitos por alvo

O [plano de avaliação das doze funções](PLANO_AVALIACAO_FUNCOES.md) reúne as fichas
para preparar esses registros. Ele descreve casos e alterações candidatas; não
substitui a validação por execução.

Para cada caso de referência, conserve identificador, alvo e revisão, entradas,
preparação dos objetos e do ambiente, resultado esperado e justificativa. Indique
a fonte consultada ou o cálculo independente e registre dúvidas, decisões e
evidências da execução no original. Defina tolerâncias antes da coleta.

Para cada defeito, conserve identificador, alteração no corpo do alvo, revisão de
origem, teste testemunha e sua expectativa. Registre a aprovação da testemunha no
original, a falha na cópia alterada e a justificativa de que essa falha decorre do
comportamento modificado. Falhas de sintaxe, importação ou infraestrutura não
substituem essa evidência. Registre também alterações descartadas e seus motivos.

Congele o inventário elegível antes das gerações principais e mantenha-o igual
entre estratégias e repetições do mesmo alvo. Esses materiais ficam reservados ao
avaliador, fora dos contextos fornecidos ao Codex. Os testes de referência não
entram nas métricas da suíte gerada e não precisam ser reproduzidos por ela.

## Documentos relacionados

- [Situação e próximos marcos](STATUS.md)
- [Protocolo de 108 gerações](REVISAO_PROTOCOLO_2026-10-18.md)
- [Guia do ContextLab](https://github.com/lsprdev/contextlab#readme)
- [Preparação de novos projetos](https://github.com/lsprdev/contextlab/blob/main/docs/NOVOS_PROJETOS.md)
