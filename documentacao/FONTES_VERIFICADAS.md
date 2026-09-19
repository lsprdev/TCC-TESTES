# Auditoria de referências acadêmicas — 13 de setembro de 2026

Escopo: revisão direcionada das referências dos dois anexos, busca de trabalhos próximos e confirmação em artigos originais, páginas editoriais e registros dos autores. Não constitui revisão sistemática exaustiva. Fontes encontradas em agregadores foram usadas como descoberta; as evidências abaixo apontam para fontes primárias. Não foram executados experimentos do TCC.

## Mudanças que precisam aparecer no novo texto

1. **TestPilot: citar a publicação de 2024**, IEEE TSE 50(1), 85–105, DOI 10.1109/TSE.2023.3334955. O preprint consultado é v4 de dezembro de 2023. Não confundir ano do DOI/online com ano do fascículo.
2. **ChatUniTest tem mudança de autores entre versões.** A versão v1 de 2023 inicia com Zhuokui Xie e tem outro subtítulo. A publicação FSE Companion 2024/v2 começa com Yinghao Chen e tem seis autores. Usar `chen2024chatunitest`.
3. **ProjectTest agora se chama MultiFileTest**. O arXiv 2502.06556v5 e a publicação oficial Findings ACL 2026 têm o novo título. O registro editorial confirma DOI 10.18653/v1/2026.findings-acl.1403, páginas 28151–28172. Oito autores; 20 projetos por linguagem, três linguagens, onze LLMs na versão atual. Não reutilizar número de modelos de versões antigas.
4. **CoverUp tem versão publicada em 2025**, título *Effective High Coverage Test Generation for Python*, DOI 10.1145/3729398; o título *Coverage-Guided LLM-Based Test Generation* é de versões anteriores. O resumo atual diz 89% na comparação global com MuTAP, enquanto o resultado de busca de versão antiga dizia 90%. Melhor omitir percentuais sem necessidade.
5. **CATGen é tratado como preprint de julho de 2026**, não como publicação revisada por pares cuja aceitação não foi confirmada. Há fonte original HTML acessível mesmo quando a página `/abs/` falha. É avaliação de pipeline composto; os ganhos não provam efeito isolado da quantidade de contexto.
6. **Galster v5 é extensão de artigo AIware 2026 com título anterior**. Não atribuir automaticamente os resultados e o título da extensão ao DOI da versão de conferência. `galster2026` registra preprint estendido. DOI conferência observado no PDF: 10.1145/3805760.3814887; artigo base chama-se *Configuring Agentic AI Coding Tools: An Exploratory Study*.
7. **VibeCheck é trabalho próximo novo em setembro de 2026**, ausente do material-base. Deve ser incluído para evitar alegação de novidade excessiva. Compara sistemas de IDE com mesmo modelo, mas não faz nossa matriz de políticas de contexto e custo.
8. Datas de Peffers, FEDS, Arcuri e Barr diferem entre publicação online e fascículo. No BibTeX seguem o fascículo: 2007, 2016, 2014 e 2015 respectivamente.
9. Hevner: página nova da MISQ exibe 75–106, mas o sumário original arquivado JSTOR lista 75–105; foi preservado o intervalo do original, usado amplamente e nos anexos.

## Evidências, utilidade e limites

### `schaefer2024` — TestPilot

Fonte: [artigo completo e metadados arXiv v4](https://arxiv.org/abs/2302.06527v4); [registro IEEE](https://www.computer.org/csdl/journal/ts/2024/01/10329992/1SrOoQORr2w); [artefato dos autores](https://figshare.com/articles/dataset/An_Empirical_Evaluation_of_Using_Large_Language_Models_for_Automated_Unit_Test_Generation/23653371).

Fornece assinatura, implementação e exemplos de documentação; tenta reparar testes com mensagens de erro. Avaliação em 25 pacotes npm e 1.684 funções de API. Medianas de 70,2% de statements e 52,8% de branches correspondem à configuração principal com gpt-3.5-turbo. Também verifica similaridade com testes existentes. Sustenta contexto focal e reparo, mas não isolamento de CLI agentivo nem comparação direta com Codex/Claude Code de 2026. Não usar baixa similaridade textual como prova de ausência de contaminação de treinamento.

### `chen2024chatunitest` — ChatUniTest

Fonte: [preprint v2](https://arxiv.org/abs/2305.04764v2), [FSE 2024 oficial](https://2024.esec-fse.org/details/fse-2024-demonstrations/6/ChatUniTest-A-Framework-for-LLM-based-Test-Generation), [repositório dos autores](https://github.com/ZJU-ACES-ISE/ChatUniTest).

Contexto focal adaptativo e mecanismo geração–validação–reparo. Usar como antecedente do contexto estruturado e do reparo limitado. A versão publicada é demonstração de ferramenta; não atribuir evidência universal ao seu escopo. Nosso C3 se inspira em seleção estrutural, mas não é reprodução integral desse algoritmo.

### `yang2024` — fatores do prompt

Fonte: [artigo original v2](https://arxiv.org/html/2406.18181v2), especialmente seções 2.3, 3.1 e 3.3; DOI 10.1145/3691620.3695529.

Estuda cinco modelos abertos, 17 projetos Java. Informação sobre outros métodos da classe ajuda aspectos de compilação, mas pode prejudicar efetividade global devido ao comprimento; portanto evitar a simplificação de que todo contexto adicional prejudicou todas as métricas. A recuperação de exemplos implementada pelos autores reduziu cobertura de linhas e ramos nos cinco modelos; eles relacionam isso às diferenças entre exemplos recuperados e testes gerados e às limitações da base de recuperação. Não demonstra que toda forma de RAG ou análise de dependências é prejudicial. Nosso C3 usa recuperação estrutural e outro regime experimental.

### `pizzorno2025` — CoverUp

Fonte: [v4 e DOI relacionado](https://arxiv.org/abs/2403.16218v4), [FSE 2025 oficial](https://conf.researchr.org/details/fse-2025/fse-2025-research-papers/112/CoverUp-Effective-High-Coverage-Test-Generation-for-Python), [replicação dos autores](https://github.com/plasma-umass/coverup-eval).

Gera regressão Python com análise de cobertura, contexto e feedback. Demonstra utilidade da arquitetura iterativa e das ablações. Não comparar cobertura de benchmarks diferentes como ranking comum. No TCC, cobertura e mutação finais devem ser medidas após congelar a saída, evitando transformar avaliações finais em pistas desiguais para geração.

### `dakhel2024` — MuTAP

Fonte: [artigo editorial](https://www.sciencedirect.com/science/article/pii/S0950584924000739), [preprint dos autores](https://arxiv.org/abs/2308.16557), [registro institucional](https://publications.polymtl.ca/58494/).

MuTAP acrescenta mutantes sobreviventes ao prompt para fortalecer testes. Apoia a avaliação de força além da cobertura. Diferenciar geração guiada por mutação (MuTAP) e avaliação posterior por mutação (TCC). O escore de 93,57% no resumo é específico de código defeituoso sintético do estudo, não previsão de desempenho para Django/Sphinx ou outros projetos.

### `inozemtseva2014` — cobertura versus efetividade

Fonte: [resumo e registro institucional original UBC](https://www.cs.ubc.ca/award/2014/06/acm-sigsoft-distinguished-paper-award-icse), [publicações do coautor](https://www.cs.ubc.ca/~rtholmes/publications.html), DOI 10.1145/2568225.2568271.

Avalia 31 mil suítes em cinco sistemas Java; a relação entre cobertura e efetividade é baixa a moderada quando se controla número de testes. Sustenta complementar cobertura com outras medidas. Não implica que cobertura é inútil, nem que mutação equivale a correção de requisitos.

### `wang2026multifiletest` — contexto entre arquivos

Fonte: [publicação ACL com BibTeX oficial](https://aclanthology.org/2026.findings-acl.1403/), [versões arXiv](https://arxiv.org/abs/2502.06556).

Benchmark em Python, Java e JavaScript, com erros de execução e em cascata como dificuldades. Justifica selecionar unidades reais dependentes de outros arquivos. Não impõe usar três linguagens nem testar projeto inteiro. A escolha de uma linguagem no TCC reduz fatores concorrentes.

### `chen2026catgen` — contexto e confiabilidade prática

Fonte: [artigo original HTML](https://arxiv.org/html/2607.19682v1). Título inclui `(Experience Paper)` no próprio manuscrito; busca abstract não inclui o sufixo.

Relata experiência industrial com Java e Defects4J. Combina recuperação estruturada, esqueleto determinístico e pós-processamento estático. Seção 4.2 inclui ablações, e seção 5 compara mutação. Os ganhos de custo resultam também de geração única e ausência de chamadas a LLM no pós-processamento; não podem ser atribuídos apenas ao contexto. Usar como evidência recente de suporte de engenharia; preservar rótulo preprint.

### `galster2026` — harness

Fonte: [versão v5](https://arxiv.org/html/2602.14690v5), [metadados e histórico](https://arxiv.org/abs/2602.14690).

Define contexto como entrada completa por chamada; harness monta contexto, expõe ferramentas e mantém estado. Estuda configurações de cinco ferramentas e 2.853 repositórios. Sustenta que sistema agentivo inclui elementos além do modelo. É estudo de configuração e adoção, não experimento causal sobre qualidade de testes ou efeito isolado de AGENTS.md.

### `tabassum2026` — VibeCheck

Fonte: [manuscrito original v1](https://arxiv.org/html/2609.05978v1), 5 set. 2026. Autores confirmados na primeira página: Anika Tabassum, Mushahid Intesum, Md. Fahim Arefin e Tarannum Shaila Zaman.

Avalia Kiro, Antigravity e Cursor com Claude Sonnet 4.5 e baseline standalone, em 15 repositórios estudantis Python/JS/TS. Rubrica considera executabilidade, assertivas, comportamento, isolamento e manutenção, com avaliação cruzada por agentes e obrigações comportamentais. É antecedente direto da comparação de sistemas. Diferenças do TCC: unidades focais pareadas, políticas de acesso explicitamente manipuladas, conjunto fixo de mutantes, avaliação executável independente e custo. Limites: repositórios originais não são liberados e o julgamento por agentes é sujeito a viés. Não apresentar as notas da rubrica como medida objetiva equivalente à mutação. Tratar como preprint consultado, sem inventar status editorial.

### Fundamentos metodológicos

- `hevner2004`: [sumário original](https://www.jstor.org/stable/i25148619), DOI 10.2307/25148625. Fundamenta artefato útil e avaliação rigorosa. Não basta renomear um script como DSR: explicitar requisitos, decisões, avaliação e conhecimento produzido.
- `peffers2007`: [revista original](https://www.jmis-web.org/articles/765). Confirma seis atividades e ano 2007; fascículo Winter 2007–8. Não determina número de tarefas/repetições.
- `venable2016`: [Springer/editor](https://link.springer.com/article/10.1057/ejis.2014.36). Planejamento da avaliação; sustenta distinção formativa/somativa e artificial/naturalística. Piloto e experimento controlado são a aplicação proposta pelo aluno.
- `arcuri2014`: [Wiley/editor](https://onlinelibrary.wiley.com/doi/10.1002/stvr.1486). Fundamenta considerar aleatoriedade, testes estatísticos e magnitude do efeito. Três repetições constituem compromisso de prazo, não número recomendado como suficiente universalmente.
- `barr2015`: [IEEE original](https://ieeexplore.ieee.org/document/6963470), DOI 10.1109/TSE.2014.2372785. Fundamenta problema de decidir comportamento esperado. Teste que passa sobre implementação existente pode reproduzir erro existente.
- `jia2011`: [IEEE original](https://www.computer.org/csdl/journal/ts/2011/05/tts2011050649/13rRUyogGBV), DOI 10.1109/TSE.2010.62. Fundamenta mutação e limites de custo/equivalência. Separar inválidos, equivalentes confirmados, sobreviventes e timeouts.

## Onde termina a literatura e começa a proposta

São decisões deste TCC, sujeitas ao piloto e congelamento: taxonomia C0–C4; conjunto de 16 unidades; três repetições; teto de três validações; 384 trajetórias; pacotes em caracteres; seleção determinística por AST/imports/callers; pesos da heurística; até 40 mutantes por unidade; análise pareada com agregação por unidade; orçamento e cronograma. Nenhum artigo consultado prescreve conjuntamente esses parâmetros. Sua justificação vem do problema, controle experimental, custo e escopo de graduação.

Não afirmar que: C3 vencerá; mais contexto ajuda monotonamente; dois projetos identificam causalmente efeito de tamanho; comparação Codex/Claude Code isola modelo base; teste que passa é semanticamente correto; mutação mede defeitos reais de maneira completa; API custa o mesmo que assinatura; ausência de acesso a teste original elimina memorização prévia; revisão direcionada comprova inexistência absoluta de trabalho semelhante.

Bibliografia editável completa em `research_refs.bib` (16 entradas). As documentações operacionais e fontes dos repositórios cabem ao protocolo técnico e não foram inventariadas novamente nesta auditoria.
