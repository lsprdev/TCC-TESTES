# Situação e próximos marcos

Atualizado em 18/10/2026. O protocolo vigente é **4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108 tentativas de geração**. São doze funções distintas, 9 gerações por função, 27 por projeto e 36 por estratégia. Cada entrega pode conter vários casos de teste; piloto e avaliação posterior não entram nesse total.

A comparação é entre L, R e A com modelo, versão e configuração do Codex fixados. Outros agentes, como Claude Code, ficam para trabalhos futuros. As conclusões serão exploratórias, pareadas por função e limitadas à configuração avaliada. Consulte a [decisão de 18/10](REVISAO_PROTOCOLO_2026-10-18.md).

## Estado do texto e do instrumento

- Texto acadêmico, resumo/abstract e documentação seguem a matriz de 108.
- A redação usa “preparação do repositório” e explica os materiais permitidos e excluídos. Essa preparação é comum a L/R/A; em A, o Codex escolhe o que consultar na cópia preparada.
- A lista de dados por tentativa está em [REGISTRO_EXPERIMENTAL.md](REGISTRO_EXPERIMENTAL.md), como documentação operacional. O antigo Apêndice A foi retirado do PDF; os procedimentos e as métricas permanecem nos capítulos.
- A interface implementada é `python -m contextlab`; os comandos de `experimento.py` no texto são ilustrativos.
- A fase `main` valida quatro projetos, três alvos por projeto, somente Codex, L/R/A, três repetições e avaliação Docker. Sorteia os blocos de função/repetição e as estratégias dentro deles.
- O congelamento exige evidências de piloto do Codex nas três estratégias, com o mesmo modelo, limites, versão, ambiente e implementação, além de validação das referências e revisão nominal.
- A coleta principal ainda não foi executada. Os exemplos didáticos e o piloto anterior não são resultados das 108 gerações. Projetos, funções e modelo da coleta principal ainda precisam ser selecionados e congelados; Django e Sphinx não são seleções confirmadas.

## Próximos marcos

1. Selecionar quatro projetos e três funções por projeto, usando outros alvos no piloto.
2. Definir modelo e configuração do Codex; validar restrições de ferramentas, referências, defeitos e métricas no ambiente final.
3. Medir viabilidade, revisar o protocolo com o orientador e congelar versões, limites e inventário de defeitos.
4. Executar as 108 gerações, avaliar, revisar as suítes e analisar os dados reais.
5. Redigir os resultados e discutir a replicação com outros agentes como trabalho futuro.

## Evidências preservadas

O piloto Codex de 01/10 e suas seis trajetórias estão descritos em [contextlab/docs/VERIFICACAO.md](../contextlab/docs/VERIFICACAO.md). Os arquivos locais em `contextlab/runs/` permanecem fora do Git. Como a implementação mudou, o piloto antigo não libera a nova coleta: será necessário validar a versão final e gerar novos locks, sem editar os registros antigos.

As decisões anteriores e as anotações originais do orientador continuam preservadas, com indicação de que seus números foram superados. As verificações da atualização estão em [VERIFICACAO.md](VERIFICACAO.md).
