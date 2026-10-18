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

## Documentos relacionados

- [Situação e próximos marcos](STATUS.md)
- [Protocolo de 108 gerações](REVISAO_PROTOCOLO_2026-10-18.md)
- [Guia do ContextLab](../contextlab/README.md)
- [Preparação de novos projetos](../contextlab/docs/NOVOS_PROJETOS.md)
