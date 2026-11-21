# Plano de revisão do TCC — 02/11/2026

## Objetivo e limites desta etapa

Preparar a revisão da cópia destinada ao orientador em 03/11/2026, incorporando o funcionamento do ContextLab ao texto acadêmico e corrigindo ambiguidades. O plano foi aplicado após autorização do autor, com reforço da explicação dos comandos; o registro da aplicação está ao final deste documento.

A leitura abrangeu o arquivo principal, resumo e abstract, os oito capítulos, referências, documentação operacional e os componentes de preparação, geração, avaliação e relatórios do ContextLab. A base analisada é o commit `b26596e`, na branch `ajuste/protocolo-108-codex`.

O desenho permanece: **4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108 tentativas de geração**. Fava e wger são as aplicações; python-dotenv e python-stdnum são as bibliotecas. Câmbio e OrçaAPI são exemplos autorais externos à amostra.

## Diretriz de redação

- Descrever o instrumento existente no presente: “O ContextLab prepara…”, “O avaliador executa…”.
- Apresentar a realização e a análise dos experimentos no futuro, sem resultados antecipados.
- Explicar escolhas, funcionamento e limites científicos no TCC. Manter andamento, pendências, histórico de correções, comparações dos pilotos e decisões provisórias em `docs/`.
- Preservar objetivos no infinitivo. A mudança de tempo verbal depende do significado da frase, não de uma substituição automática.
- Distinguir funcionalidades da ferramenta de procedimentos conduzidos pelo pesquisador. Um procedimento previsto no protocolo não precisa ser apresentado como uma automação existente.
- Preferir frases diretas e definir cada termo antes de utilizá-lo. A formalidade deve ajudar a precisão, sem aumentar a dificuldade de leitura.

Redação proposta para abrir a parte experimental:

> A avaliação experimental será realizada com quatro projetos Python e doze funções, comparando as estratégias local, recuperada e autônoma em 108 tentativas de geração pelo Codex. Este capítulo estabelece os procedimentos de execução, os critérios de avaliação e o plano de análise dos resultados.

Essa formulação informa que a execução será futura sem transformar o capítulo em acompanhamento do projeto. A proposta é preservar o protocolo já escrito, sem acrescentar tabelas de resultados ou relatos das execuções didáticas.

## Revisão por parte do documento

| Parte | Alteração proposta | Finalidade |
| --- | --- | --- |
| Capa, folha de rosto e metadados | Atualizar o mês para novembro de 2026; conferir título, natureza do documento e assunto do PDF. | Evitar informações formais desencontradas. |
| Resumo e abstract | Apresentar o ContextLab como instrumento existente e a comparação experimental como procedimento futuro. Uniformizar as duas versões. | Resumir o trabalho sem prometer uma implementação ainda inexistente nem apresentar resultados não obtidos. |
| Introdução | Enxugar a abertura; explicar cedo função-alvo, estratégia e tentativa; manter pergunta, objetivos e matriz. | Mostrar ao leitor o que se compara e por que a comparação importa. |
| Fundamentação | Acrescentar definições curtas de agente/modelo, suíte/caso de teste e teste de função/teste HTTP. | Preparar a leitura da arquitetura e das métricas. |
| Trabalhos relacionados | Preservar os seis estudos e a delimitação das comparações; reduzir repetições entre os parágrafos e o quadro. | Evidenciar a contribuição sem alegar novidade ou superioridade não demonstradas. |
| Metodologia | Descrever a instanciação existente; manter seleção, blocos, repetições e critérios. Explicitar que os alvos das aplicações são funções internas. | Evitar que “duas aplicações” seja entendido como avaliação integral de dois backends. |
| Artefato | Renomear para **ContextLab: arquitetura e funcionamento** e reorganizar conforme o fluxo descrito abaixo. | Concentrar aqui a atualização principal. |
| Experimentos | Renomear para **Protocolo experimental**; manter execução e análise futuras; ajustar definições de aprovação, tempo e custo. | Separar o procedimento científico de resultados ainda não produzidos. |
| Viabilidade e ameaças | Concentrar o capítulo em **Ameaças à validade**; integrar os critérios do piloto à metodologia e mover o planejamento de redação/entrega para `docs/`. | Retirar gerenciamento do projeto do corpo acadêmico sem apagar limites metodológicos. |
| Considerações finais | Substituir **Expectativas e contribuição** por **Considerações finais**; sintetizar o instrumento e o propósito da avaliação futura. | Encerrar com uma contribuição técnica concreta, sem concluir qual estratégia é melhor. |

A identificação formal permanece “Projeto de Trabalho de Conclusão de Curso” até a definição do autor. A pergunta sobre mantê-la ou adotar “Trabalho de Conclusão de Curso” foi apresentada separadamente. A revisão do conteúdo não depende dessa resposta.

## Conteúdo proposto para o capítulo do ContextLab

### 1. Finalidade, componentes e fluxo

Abrir com a função do instrumento no estudo. Usar uma figura simples com o fluxo:

**Projeto e configuração → preparação do contexto → L/R/A → Codex → submissão preservada → avaliação em Docker → revisão humana e relatórios.**

Explicar a responsabilidade de cada etapa, sem percorrer todos os módulos Python. Destacar que a avaliação ocorre após a geração e que seus resultados não voltam ao agente para reparo.

### 2. Configuração do projeto e seleção do alvo

Explicar que `contextlab.json` associa o projeto às funções e aos parâmetros. O nome do projeto localiza a configuração; caminho e símbolo identificam a função no código. O operador seleciona o alvo, e o ContextLab extrai o material correspondente.

Um quadro curto pode relacionar `path` ao arquivo, `symbol` à função ou método, `import` à forma de importação, `conditions` às estratégias e `repetitions` às repetições. Não reproduzir um JSON completo com credenciais, limites do piloto ou parâmetros sem utilidade explicativa.

Resumir cadastro, configuração, preparação do ambiente, planejamento, execução, consulta e revisão. A referência completa dos comandos permanece na documentação. Explicar que os atalhos por projeto atendem demonstrações e pilotos; a coleta principal usa um manifesto conjunto para preservar a randomização das quatro bases.

### 3. Preparação comum e estratégias L/R/A

Manter uma tabela comparativa e um exemplo de dependência externa ao arquivo focal. Descrever o conjunto de arquivos virtuais permitidos, os limites de conteúdo e consultas e a recuperação estática de profundidade um.

Incorporar a remoção de exemplos `doctest` das docstrings e da documentação, com registro da transformação e preservação do código original usado na avaliação. Explicar que a seleção e a inspeção da documentação complementam as regras automáticas.

Registrar que L e R podem entregar o mesmo conteúdo quando não há dependência externa elegível. Isso é uma consequência das regras de composição; não constitui, por si só, falha do instrumento. A comparação deve considerar a diferença de contexto efetivamente entregue.

### 4. Geração e avaliação em ambientes separados

Explicar o adaptador Codex e as ferramentas restritas de listar, ler e buscar. Diferenciar o modelo remoto, o cliente do agente e o avaliador. Docker executa os testes gerados com dependências fixadas; não é o local onde o modelo é treinado ou hospedado.

Explicar imagem reutilizável e contêiner temporário de avaliação. O ambiente virtual pode executar o ContextLab, enquanto Docker fornece o ambiente de avaliação exigido pela coleta principal. O caminho local de desenvolvimento não deve aparecer como alternativa equivalente para a coleta científica.

### 5. Resultado automático, revisão humana e rastreabilidade

Mostrar em um quadro três situações: reprovação automática, passagem nas verificações automáticas aguardando revisão e aprovação após conferência humana. Os controles automáticos verificam execução, preservação da produção e exercício do alvo; a revisão examina verificações comportamentais e substituições indevidas da função avaliada.

Explicar que uma suíte pode ter casos aprovados e ainda ser reprovada como conjunto. Os resultados por caso ajudam a investigar a falha; não substituem a aprovação da suíte nem representam várias gerações independentes. A revisão pode executar novamente a mesma submissão, preservada, sem pedir outra resposta ao agente.

Apresentar registros por finalidade: configuração congelada, contexto e consultas, resposta e testes gerados, avaliação e revisão, síntese tabular. Um quadro de poucas linhas é suficiente; a árvore completa de arquivos permanece em [SAIDAS.md](https://github.com/lsprdev/contextlab/blob/main/docs/SAIDAS.md).

### 6. Exemplos autorais

Manter o câmbio para ilustrar uma função de cálculo que recebe valores fixos e dispensa rede. Acrescentar a OrçaAPI, com FastAPI, validação de dados e SQLite, para explicar dependências entre cálculo, desconto e frete.

Separar os dois usos da OrçaAPI: teste da função `calcular_orcamento` e teste HTTP de `criar_orcamento`. No segundo, dados controlados são inseridos em um SQLite real temporário; dados de teste não significam banco simulado. A extensão HTTP pertence aos pilotos e não altera a matriz principal de testes de funções.

Os exemplos mostram funcionamento e organização. Não inserir taxas de aprovação dos pilotos, comparação entre modelos, quantidade de casos coletados ou evidência de superioridade de L/R/A.

## Ambiguidades e divergências encontradas

| Ponto | Evidência e problema | Encaminhamento |
| --- | --- | --- |
| Instrumento futuro versus existente | Resumo, metodologia e conclusão usam “propõe-se desenvolver”, “será uma instanciação” e “espera-se entregar”; o capítulo do artefato já alterna presente e futuro. | Uniformizar o instrumento no presente e os experimentos no futuro. |
| Aplicações versus testes HTTP | A amostra inclui Fava e wger, mas seus alvos são funções internas. `manifest.py:166` restringe `main` a `test_kind=unit`. | Delimitar essa unidade de avaliação e apresentar HTTP apenas como extensão didática. |
| Aprovação versus passagem no pytest | A definição geral em `experimentos.tex` não explica suficientemente a etapa humana. `evaluation.py:360` condiciona a aprovação às decisões da revisão. | Explicar que “aguardando revisão” não significa falha nem aprovação científica concluída. |
| Custo versus tokens | O protocolo prevê custo; `reporting.py` exporta entrada/saída, mas não calcula automaticamente valores monetários. | Manter o custo como procedimento de análise, com tarifa, data, modalidade e origem. Não atribuir ao ContextLab uma automação financeira existente. |
| Tempos medidos | `experimentos.tex`, seção de recursos, menciona preparação compartilhada e reaproveitamento. `runner.py:225` mede construção do contexto por tentativa; `adapters.py:280` inclui verificações e preparação do cliente no tempo de geração. | Definir os intervalos reais. Separar preparo humano, construção de imagem e validações comuns do tempo automatizado por tentativa. Não anunciar cache de pré-processamento ou rateio automático. |
| “Cópia do repositório” | O texto pode sugerir uma pasta integral montada para exploração. `broker.py` oferece conteúdos virtuais em memória. | Usar “visão preparada do repositório” e explicar os arquivos permitidos. Distinguir essa visão da cópia usada pelo avaliador. |
| Recursos em diretórios de testes | `artefato.tex:37` promete preservar recursos de produção que compartilhem diretórios com testes. `context.py:23` bloqueia esses diretórios na visão do agente. | Retirar a promessa de exceção automática e distinguir materiais de geração de recursos necessários à avaliação. |
| Remoção de exemplos e integridade | `artefato.tex:35–37` pode ser lido como garantia de remoção de qualquer exemplo, segredo ou cópia, “sem alterar a semântica”. A transformação muda docstrings da visão de geração. | Precisar o tratamento automático de doctests, a inspeção complementar e a preservação da implementação original no avaliador. Não garantir detecção universal de conteúdo reservado. |
| Links simbólicos e configuração | O texto menciona somente links que escapem da área e metadados genéricos. O preparador bloqueia links simbólicos e aceita tipos limitados de arquivo. | Descrever as restrições efetivamente aplicadas, sem sugerir suporte irrestrito a arquivos de configuração. |
| Descendentes de contas no Fava | `experimentos.tex:32` fala em descendentes; a tabela metodológica descreve prefixo, e o código inspecionado usa `startswith`. `FoodExtra` também começa por `Food`. | Uniformizar a descrição como seleção por prefixo. Não classificar os casos ambíguos como corretos ou defeituosos sem verificar o contrato; a investigação fica nas fichas internas. |
| Zero e ausência no wger | As fichas registram comportamentos distintos envolvendo zero e `None`. O texto precisa preservar essa distinção sem pressupor uma regra matemática universal. | Manter a responsabilidade de cada função e a justificativa independente dos resultados esperados. |
| “Curadoria manual de exemplos” | A conclusão exclui a expressão genericamente, enquanto a preparação exige inspeção humana de materiais. | Distinguir curadoria dos materiais permitidos de fornecimento manual de exemplos de teste ao agente. |
| Entrega garantida | O resumo afirma que cada tentativa produzirá uma entrega, embora o protocolo admita ausência ou saída inválida. | Informar que será considerada apenas a primeira submissão e que falhas de entrega serão registradas. |
| Vocabulário | “Agente”, “modelo”, “trajetória”, “suíte”, “caso”, “coleta” e “aprovação” têm papéis diferentes. | Definir e padronizar; usar “tentativa de geração” antes de introduzir “trajetória” e distinguir coleta do pytest de coleta experimental. |

## Organização e acabamento

O PDF consultado tem **38 páginas**. `make pdf` terminou com sucesso e confirmou a compilação atualizada. A conferência das fontes não encontrou chaves bibliográficas ou rótulos referenciados ausentes. O log apresenta avisos de depreciação de `babel` e `memoir`, sem avisos de citações indefinidas ou caixas excedidas na verificação realizada.

A inspeção visual de capa, resumo, sumário e tabelas apontou prioridades:

- A capa ainda informa outubro de 2026.
- O sumário está muito denso, próximo ao limite inferior. Reavaliar sua distribuição depois da reorganização, permitindo outra página se necessário.
- A introdução termina com apenas dois itens em uma página quase vazia; os trabalhos relacionados também deixam um pequeno trecho para a página seguinte. Reduzir repetições e rever quebras depois das alterações, sem diminuir a fonte para forçar encaixe.
- As tabelas de projetos e funções estão legíveis; manter a continuação e conferir novamente os identificadores longos após a edição.
- Uniformizar títulos, legendas, siglas e termos entre resumo, abstract e capítulos. Incluir novas siglas apenas se forem necessárias na redação.

A verificação bibliográfica desta etapa foi de estrutura e coerência do texto. Não constitui uma nova leitura integral dos artigos citados. Afirmações bibliográficas alteradas ou acrescentadas na redação deverão ser confrontadas com as fontes primárias correspondentes.

## Sequência para preparar a cópia do orientador

1. **Revisar o núcleo técnico:** reescrever o capítulo do ContextLab e corrigir as divergências de escopo, preparação, aprovação, tempo e custo.
2. **Integrar o argumento:** ajustar metodologia, introdução e fundamentação; retirar planejamento administrativo do corpo; preservar ameaças à validade.
3. **Fechar a redação:** revisar o protocolo no futuro, considerações finais, resumo e abstract. Manter outros agentes nos trabalhos futuros.
4. **Preparar o PDF:** conferir metadados, compilar, revisar sumário, tabelas, figuras, quebras e citações; reler a sequência pergunta → método → instrumento → avaliação.

Para essa cópia, não é necessário executar a coleta principal, instalar os quatro projetos, refazer os pilotos, escolher o modelo definitivo ou implementar o cálculo automático de custos. Esses trabalhos continuam documentados em [STATUS.md](../STATUS.md); o texto deve explicar com precisão o procedimento aplicável.

Critério de conclusão da revisão: o orientador consegue identificar a pergunta, as três estratégias, o papel do ContextLab, a amostra, os critérios de qualidade e o plano de análise, sem encontrar resultados antecipados nem comentários sobre o andamento do projeto.

## Planejamento geral preservado fora do texto acadêmico

O quadro administrativo retirado do capítulo de viabilidade fica registrado aqui. As condições científicas de piloto e congelamento permanecem na metodologia.

| Etapa | Trabalho | Critério de conclusão |
| --- | --- | --- |
| Preparação | Preparar projetos, referências, defeitos e piloto. | Ambiente, restrições, métricas e orçamento verificados; protocolo congelado. |
| Execução | Coletar e avaliar as 108 tentativas. | Evidências preservadas e faltas justificadas. |
| Análise | Conferir medidas, comparar estratégias e discutir resultados. | Denominadores explícitos e comparações reproduzíveis. |
| Redação | Incorporar resultados e revisar com a orientação. | Texto consistente com os procedimentos e dados efetivos. |
| Entrega | Conferir o documento e o material de reprodução. | PDF e evidências organizados. |

## Aplicação da revisão

Em 02/11, o autor autorizou a aplicação e pediu que os comandos também fossem explicados no TCC. Foram revisados resumo/abstract e os oito capítulos. O capítulo do ContextLab passou a apresentar o fluxo em figura, configuração por JSON, nove comandos por projeto, etapas por manifesto, exemplo de acompanhamento de um piloto, retomada, avaliação, revisão e finalidade dos registros.

Foram explicados `--max-runs`, `--resume`, `--condition`, `--target`, `--code` e a exceção de demonstração `--trusted-local`. A sintaxe de 15 exemplos foi conferida diretamente pelos parsers, sem executar geração, avaliação ou mudanças de configuração. A tipografia de fonte monoespaçada foi ajustada para preservar os dois hífens das opções também nos quadros e no texto do PDF.

O instrumento é descrito no presente; a execução e a análise dos experimentos permanecem no futuro. Câmbio e OrçaAPI são exemplos didáticos externos à amostra. A apuração monetária é apresentada como procedimento de análise pelo pesquisador, sem atribuir ao instrumento cálculo automático inexistente. Modelo definitivo, preparação dos quatro projetos e execução da coleta permanecem como tarefas internas em `STATUS.md`.

A capa foi atualizada para novembro de 2026, preservando a identificação formal como Projeto de TCC. O sumário inclui subseções e distribui os capítulos em duas páginas. Os nomes dos capítulos foram sincronizados no README e nos links de documentação. A matriz, os projetos, os alvos e as referências bibliográficas foram preservados; não houve alteração no código do ContextLab, nos manifestos ou nas execuções coletadas.

A verificação incluiu `make pdf`, ausência de citações e referências cruzadas indefinidas, conferência dos rótulos, inspeção visual das páginas alteradas e `git diff --check`. O PDF é exportado para `pdf/TCC-IFC.pdf`, fora do Git. Permanecem apenas os avisos de depreciação já existentes de `babel` e `memoir`. Esta revisão não constitui nova leitura integral dos artigos nem execução do experimento.
