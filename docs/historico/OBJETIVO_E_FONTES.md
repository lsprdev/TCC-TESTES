> Registro histórico, com decisões e verificações da época. O protocolo vigente desde 18/10/2026 prevê **108 gerações, somente Codex e três repetições**; consulte [a revisão atual](../REVISAO_PROTOCOLO_2026-10-18.md) e [STATUS.md](../STATUS.md).

# Objetivo do TCC e justificativa das fontes

Revisão de 27 de setembro de 2026. Este documento explica o recorte adotado e registra a revisão das **25 fontes da versão anterior**, mais **duas documentações complementares**: **27 fontes examinadas, 19 mantidas e 8 retiradas do texto principal**. O grau de acesso está indicado em cada entrada. A revisão não equivale à reprodução dos estudos publicados nem à leitura integral de todas as fontes.

## 1. Qual é a ideia central?

**Investigar se preparar o contexto de um agente de programação melhora a utilidade dos testes gerados ou reduz os recursos necessários, em comparação com deixar o próprio agente procurar as informações no projeto.**

Em termos diretos: para gerar testes de uma função, compensa entregar um conjunto de informações já selecionado ou deixar o agente escolher o que ler?

“Compensa” será observado por medidas separadas: quantas entregas podem ser executadas, quantas passam na versão de referência, qual cobertura alcançam, quais defeitos previamente definidos detectam e quanto tempo e uso do modelo consomem. Uma política pode ganhar em uma medida e perder em outra. Não se pressupõe um vencedor.

O objetivo é comparar **estratégias de obtenção de contexto**. Codex e Claude Code participam para observar se o comportamento se mantém nos dois agentes; estabelecer um ranking universal entre eles não é o objetivo principal.

## 2. O que será construído?

O artefato será um programa Python que organiza um experimento reproduzível:

1. Recebe o projeto, a função alvo, o agente, a condição e a repetição.
2. Prepara o material permitido e registra exatamente o que disponibilizou.
3. Inicia uma sessão nova do agente, com ferramentas de leitura e busca controladas.
4. Recolhe uma única entrega de testes pela resposta final.
5. Executa e avalia esses testes em outro ambiente, com o projeto completo.
6. Salva resultados, tempos, informações de uso e arquivos necessários para auditoria.

O programa não precisa descobrir sozinho a melhor política. A conclusão virá da análise dos resultados. A contribuição em Design Science Research (DSR) reúne o instrumento implementado, a demonstração de funcionamento e a avaliação de sua utilidade para essa comparação.

**Estado atual:** o artefato está especificado e o protocolo foi revisado; as 216 gerações não foram executadas. Um exemplo didático de teste não substitui a implementação do instrumento nem constitui resultado do experimento principal.

## 3. Quais condições serão comparadas?

Os nomes abaixo substituem os antigos C0–C4, cuja organização acumulava etapas desnecessárias.

| Condição | Material e escolha de leitura | Pergunta que ajuda a responder |
|---|---|---|
| **L — Local** | Arquivo da função e declarações de tipos diretamente necessárias, segundo regras fixas. | Qual é o desempenho com uma preparação local simples? |
| **R — Recuperado** | L mais definições de dependências diretas identificáveis por análise sintática e resolução restrita de imports explícitos. | Acrescentar dependências selecionadas automaticamente traz benefício? |
| **A — Autônomo** | Código de produção e documentação do repositório sanitizado, para o agente escolher o que consultar. | Como a seleção feita pelo agente se compara aos pacotes preparados? |

Todas recebem as mesmas informações operacionais indispensáveis: identificação da função, caminho de importação, linguagem, framework de testes e formato de saída. Os testes reservados para avaliação, históricos de execuções anteriores e material excluído pelo protocolo não entram em nenhuma condição.

Em A, “sem política de preparação” significa **sem seleção externa dos trechos que o agente deve ler**. Ainda existem controles comuns de ferramentas, rede, tempo e acesso. Portanto, A não representa a CLI irrestrita usada livremente por um desenvolvedor. Durante a geração, nenhuma condição recebe o resultado da execução no avaliador.

R não exige banco de grafos, embeddings nem busca recursiva. As relações podem ser entendidas como um grafo dirigido de dependências, mas o recorte implementa apenas a vizinhança direta. A biblioteca `ast` reconhece sintaxe; resolver nomes e imports é trabalho do artefato. Relações dinâmicas ou ambíguas serão registradas como não resolvidas.

## 4. Por que 216 gerações?

| Fator | Quantidade |
|---|---:|
| Projetos Python | 2 |
| Funções distintas por projeto | 6 |
| Agentes | 2 |
| Condições | 3 |
| Repetições por combinação | 3 |
| **Total** | **2 × 6 × 2 × 3 × 3 = 216** |

Há **12 funções distintas no total**. **Os dois agentes trabalham sobre as mesmas 12 funções, em todas as condições.** As funções não são divididas entre Codex e Claude. Para cada função haverá 18 gerações: 2 agentes × 3 condições × 3 repetições. Cada condição terá 72; cada projeto, 108.

“Geração” é uma trajetória que termina em uma entrega; essa entrega pode conter vários casos de teste. Logo, 216 gerações não significa 216 casos de teste nem 216 chamadas individuais ao modelo. A avaliação dos testes e das versões defeituosas acrescenta execuções computacionais, sem aumentar o número de gerações.

Essa matriz é uma **escolha de viabilidade**, compatível com um estudo exploratório delimitado. Seis funções por projeto permitem observar mais de uma tarefa; três repetições permitem registrar alguma variação entre saídas. **Nenhuma fonte revisada prova que esses números são suficientes para determinado poder estatístico.** As repetições não transformam os dados em 216 funções independentes. A comparação preservará o pareamento pela função e mostrará os resultados por agente e projeto.

O piloto fica fora das 216 gerações e deve demonstrar integração, isolamento, coleta e avaliação antes da coleta principal. Os projetos e seus commits ainda precisam ser selecionados e congelados. Django e Sphinx eram candidatos, não objetos experimentais já validados.

## 5. O que foi cortado e por quê?

| Corte | Motivo |
|---|---|
| C0 com somente a função | Reduz uma condição sem retirar a comparação central entre preparação e exploração. |
| C2 com usos, documentos e testes vizinhos curados manualmente | Evita uma etapa adicional de curadoria e critérios difíceis de uniformizar. |
| Recuperação recursiva e busca lexical adicional | Mantém R implementável e explicável por dependências diretas. |
| Reparos após retorno do avaliador | Isola a geração inicial e reduz custo, ciclos de execução e risco de vazamento. |
| Campanha ampla e comparação de ferramentas de mutação | Usa um pequeno inventário fixo de defeitos, suficiente para uma avaliação limitada e claramente declarada. |
| Rubricas avaliadas por outros agentes e análises estatísticas extensas | Mantém medidas observáveis e análise exploratória pareada, sem outra camada de avaliação. |
| Novas linguagens, interface gráfica e uma plataforma geral | Não são necessárias para responder à pergunta do TCC. |
| Antigos tetos de 12.000, 30.000, +15.000 e 60.000 caracteres | Eram propostas preliminares sem origem bibliográfica ou calibração demonstrada. |

Diminuir apenas as execuções não resolveria a complexidade de implementação. Os cortes reduzem componentes que precisariam ser construídos, validados e defendidos.

O orçamento de contexto e o timeout não serão apresentados como valores consagrados pela literatura. O piloto deve registrar tamanhos dos pacotes, limites das versões utilizadas, duração e disponibilidade de recursos; a escolha resultante precisa ser explicada e fixada **antes da coleta principal**. Não se ajusta o orçamento depois de observar qual condição ganhou. Quando houver seleção por orçamento, a regra deve preservar trechos completos e registrar exclusões. Caracteres iguais também não implicam tokens ou custo iguais entre modelos.

## 6. O que o estudo poderá concluir — e quais são seus limites?

O estudo poderá indicar, **para os projetos, funções, versões e recursos observados**, como as três estratégias se comportaram em execução, aprovação, cobertura, detecção de defeitos do inventário e recursos consumidos. Falhas na geração ou na execução também são resultados; não serão removidas para comparar apenas os casos bem-sucedidos. Medidas condicionadas a testes aprovados devem informar seu denominador.

Não poderá provar que uma política sempre é melhor, que um agente é universalmente superior, que o tamanho do repositório causou determinada diferença ou que cobertura alta garante bons testes. Também não isola apenas o efeito da teoria dos grafos: as condições diferem no material disponível e em quem o seleciona. O inventário de defeitos não representa todos os bugs possíveis.

Não se prometerá economia monetária se a telemetria só permitir medir tempo e tokens. O esforço e o tempo de preparar ou recuperar contexto precisam ser considerados na interpretação de “compensa”. Falha de infraestrutura deve ser distinguida de teste inválido; uma falha de asserção pode exigir triagem para separar expectativa incorreta de possível defeito real.

## 7. Como ler o mapa de fontes

Cada entrada registra seu papel, o lugar previsto no LaTeX, os limites da afirmação, o acesso obtido e a decisão editorial. Os arquivos indicados são os capítulos do projeto, não posições de paginação. Fontes retiradas permanecem neste mapa para tornar a redução rastreável.

Para artigos, a identificação usa o ano editorial quando confirmado; preprints permanecem identificados como preprints. Para documentação online, a data desta revisão não substitui a versão da ferramenta que será congelada no piloto. Acesso ao artigo ou à documentação não comprova a reprodução dos resultados nem o funcionamento da integração local.

### 7.1 `hevner2004` — mantida

**Hevner, March, Park e Ram.** *Design Science in Information Systems Research*. MIS Quarterly, 28(1), 2004. [DOI 10.2307/25148625](https://doi.org/10.2307/25148625).

- **Papel e por quê:** fundamenta construir e avaliar um artefato que contribua para resolver um problema em Sistemas de Informação; ter um programa, sozinho, não basta.
- **No TCC:** introdução e metodologia (`introducao.tex`, `metodologia.tex`).
- **Limites:** não estabelece tamanho da amostra, orçamento de contexto ou superioridade de qualquer política.
- **Acesso e correção:** texto integral em [cópia acadêmica da VUB](https://wise.vub.ac.be/sites/default/files/thesis_info/design_science.pdf); página editorial bloqueada. O PDF estampa e termina em **75–105**; o portal editorial indexou **75–106**. Adota-se a paginação do artigo, registrando a divergência.
- **Decisão:** manter como fundamento de DSR.

### 7.2 `peffers2007` — mantida

**Peffers, Tuunanen, Rothenberger e Chatterjee.** *A Design Science Research Methodology for Information Systems Research*. JMIS, 24(3), 45–77, 2007. [Página oficial](https://www.jmis-web.org/articles/765); [DOI 10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302).

- **Papel e por quê:** organiza problema, objetivos, desenvolvimento, demonstração, avaliação e comunicação em um processo de pesquisa.
- **No TCC:** metodologia (`metodologia.tex`).
- **Limites:** não determina quantos projetos, funções, agentes ou repetições usar.
- **Acesso e correção:** metadados e resumo oficiais consultados; não houve acesso integral por esse caminho. A JMIS informa 2007 para a edição de inverno 2007–2008; preservar essa distinção.
- **Decisão:** manter como estrutura metodológica principal.

### 7.3 `venable2016` — mantida

**Venable, Pries-Heje e Baskerville.** *FEDS: a Framework for Evaluation in Design Science Research*. EJIS, 25, 77–89, 2016. [Texto editorial e DOI 10.1057/ejis.2014.36](https://link.springer.com/article/10.1057/ejis.2014.36).

- **Papel e por quê:** ajuda a distinguir o piloto usado para melhorar o instrumento da avaliação final; permite descrever a natureza artificial e controlada do experimento.
- **No TCC:** metodologia e viabilidade (`metodologia.tex`, `planejamento.tex`).
- **Limites:** avaliar em laboratório não demonstra benefícios em uso organizacional; o framework não exige um tamanho fixo de piloto.
- **Acesso e correção:** texto integral editorial consultado. Ano do volume: 2016; publicação antecipada: 11/11/2014.
- **Decisão:** manter com explicação breve, sem criar etapas extras obrigatórias.

### 7.4 `schaefer2024` — mantida

**Schäfer, Nadi, Eghbali e Tip.** *An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation*. IEEE TSE, 50(1), 85–105, 2024. [Artigo público v4](https://arxiv.org/html/2302.06527v4); [DOI 10.1109/TSE.2023.3334955](https://doi.org/10.1109/TSE.2023.3334955).

- **Papel e por quê:** apresenta o TestPilot como precedente de geração baseada em assinatura, implementação e exemplos de uso.
- **No TCC:** fundamentação e trabalhos relacionados (`trabalhos_relacionados.tex`).
- **Limites:** foi avaliado em JavaScript e utiliza reparo com feedback; seus resultados não antecipam este estudo em Python sem reparos.
- **Acesso e correção:** texto integral público e metadados editoriais no Crossref consultados. Manter publicação de 2024 distinta do preprint de 2023.
- **Decisão:** manter como precedente, em apresentação curta.

### 7.5 `chen2024chatunitest` — mantida

**Chen, Hu, Zhi, Han, Deng e Yin.** *ChatUniTest: A Framework for LLM-Based Test Generation*. FSE Companion 2024, 572–576. [Texto público v2](https://arxiv.org/html/2305.04764v2); [DOI 10.1145/3663529.3663801](https://doi.org/10.1145/3663529.3663801).

- **Papel e por quê:** referência direta para selecionar informação por dependências e acomodar contexto a um orçamento que preserve espaço para a resposta.
- **No TCC:** trabalhos relacionados e especificação de R (`trabalhos_relacionados.tex`, `artefato.tex`).
- **Limites:** inclui construção de esqueleto, validação e reparo em Java. R é uma adaptação restrita, não reprodução do sistema. O artigo não determina os antigos tetos de caracteres nem uma profundidade obrigatória.
- **Acesso e correção:** texto integral público e registro Crossref consultados; metadados confirmados.
- **Decisão:** manter como fonte central do preparador de contexto.

### 7.6 `yang2024` — mantida

**Yang et al.** *On the Evaluation of Large Language Models in Unit Test Generation*. ASE 2024, 1607–1619. [Texto público v2](https://arxiv.org/html/2406.18181v2); [DOI 10.1145/3691620.3695529](https://doi.org/10.1145/3691620.3695529).

- **Papel e por quê:** relaciona escolhas de informação a validade, cobertura e detecção de defeitos; sustenta avaliar essas dimensões separadamente.
- **No TCC:** introdução, fundamentação e métricas (`introducao.tex`, `trabalhos_relacionados.tex`, `experimentos.tex`).
- **Limites:** estudo em projetos Java e configurações específicas; não compara as versões atuais de Codex e Claude nem justifica esta amostra.
- **Acesso e correção:** texto integral público e registro Crossref consultados. Usar o título final indicado, evitando confundi-lo com título anterior presente em algumas bibliografias.
- **Decisão:** manter como fundamento do problema e da avaliação.

### 7.7 `pizzorno2025` — mantida

**Juan Altmayer Pizzorno e Emery D. Berger.** *CoverUp: Effective High Coverage Test Generation for Python*. PACMSE, 2(FSE), artigo FSE128, 2897–2919, 2025. [Texto público v4](https://arxiv.org/html/2403.16218v4); [DOI 10.1145/3729398](https://doi.org/10.1145/3729398).

- **Papel e por quê:** precedente em Python que recupera informação de símbolos e segue imports sob demanda; aproxima a discussão do ambiente escolhido para o TCC.
- **No TCC:** fundamentação e comparação com trabalhos relacionados (`trabalhos_relacionados.tex`).
- **Limites:** combina contexto, feedback de cobertura e correções iterativas. O trabalho inclui ablações, inclusive de contexto; elas não equivalem à comparação L/R/A sem feedback. Seus resultados não serão transferidos automaticamente ao nosso protocolo.
- **Acesso e correção:** texto integral público e registro Crossref consultados. Preservar o sobrenome composto **Altmayer Pizzorno** e o ano editorial 2025.
- **Decisão:** manter pela proximidade com Python e leitura sob demanda.

### 7.8 `dakhel2024` — retirada

**Dakhel, Nikanjam, Majdinasab, Khomh e Desmarais.** *Effective test generation using pre-trained Large Language Models and mutation testing*. IST, 171, 107468, 2024. [Texto público MuTAP](https://arxiv.org/html/2308.16557v1); [DOI 10.1016/j.infsof.2024.107468](https://doi.org/10.1016/j.infsof.2024.107468).

- **Papel anterior:** usar mutação para melhorar os testes durante a geração.
- **No TCC revisado:** não citada no LaTeX; registrada aqui como leitura complementar.
- **Limites:** o sistema realimenta o gerador com mutantes sobreviventes e emprega reparos; o inventário deste TCC serve apenas à avaliação posterior.
- **Acesso e correção:** texto integral do preprint, registro Crossref e depósito institucional consultados; versão editorial integral não acessível. Distinguir preprint de 2023 e publicação de 2024.
- **Decisão e por quê:** retirar porque não haverá geração guiada por mutação; a motivação do avaliador já é sustentada por Just e Inozemtseva.

### 7.9 `inozemtseva2014` — mantida

**Laura Inozemtseva e Reid Holmes.** *Coverage Is Not Strongly Correlated with Test Suite Effectiveness*. ICSE 2014, 435–445. [PDF do coautor](https://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf); [DOI 10.1145/2568225.2568271](https://doi.org/10.1145/2568225.2568271).

- **Papel e por quê:** ao controlar tamanho da suíte, o estudo encontra correlação baixa a moderada entre cobertura e efetividade; fundamenta não usar cobertura como única medida de qualidade.
- **No TCC:** fundamentação e avaliação (`referencial.tex`, `experimentos.tex`).
- **Limites:** não demonstra que cobertura é inútil nem antecipa resultados em Python. Registrar tamanho da suíte ajuda a interpretar as medidas.
- **Acesso e correção:** PDF integral autoral consultado. DOI e paginação final foram preservados do registro anterior; não foram reconfirmados diretamente na página editorial, que estava bloqueada.
- **Decisão:** manter para justificar a avaliação de detecção além da cobertura.

### 7.10 `wang2026multifiletest` — mantida

**Wang, Xia, Zhao, Du, Miao, Deng, Yu e Xing.** *MultiFileTest: A Multi-File-Level LLM Unit Test Generation Benchmark and Impact of Error Fixing Mechanisms*. Findings ACL 2026, 28151–28172. [Registro e PDF oficiais](https://aclanthology.org/2026.findings-acl.1403/); [DOI 10.18653/v1/2026.findings-acl.1403](https://doi.org/10.18653/v1/2026.findings-acl.1403).

- **Papel e por quê:** aproxima a avaliação de funções que dependem de outros arquivos e evidencia falhas de imports ou símbolos que impedem executar os testes.
- **No TCC:** fundamentação e classificação de resultados (`trabalhos_relacionados.tex`, `experimentos.tex`).
- **Limites:** cobre três linguagens e mecanismos de correção. Não será reproduzido integralmente nem fornece cotas universais de contexto ou amostra.
- **Acesso e correção:** registro oficial e PDF integral consultados; metadados confirmados.
- **Decisão:** manter para justificar dependências entre arquivos e contabilização de falhas de execução.

### 7.11 `chen2026catgen` — mantida

**Junjie Chen et al.** *Context Matters: Improving the Practical Reliability of LLM-Based Unit Test Generation (Experience Paper)*. [arXiv:2607.19682v1](https://arxiv.org/html/2607.19682v1), 22/07/2026, **preprint**.

- **Papel e por quê:** trabalho próximo que organiza dependências e configuração para reduzir problemas práticos de geração; ajuda a delimitar uma contribuição modesta frente à literatura recente.
- **No TCC:** fundamentação e delimitação da contribuição (`trabalhos_relacionados.tex`, `introducao.tex`).
- **Limites:** combina recuperação, esqueletos e pós-processamento; apresenta ablações, mas não compara a nossa política de recuperação com exploração autônoma. Explicita não fazer comparação direta com Codex/Claude Code.
- **Acesso e correção:** texto integral dos autores consultado. Não foi confirmada publicação editorial revisada por pares para essa versão; manter o status de preprint.
- **Decisão:** manter como trabalho recente diretamente relacionado, sem incorporar seus demais componentes ao artefato.

### 7.12 `galster2026` — retirada

**Galster, Mohsenimofidi, Lulla, Abubakar, Treude e Baltes.** *Harness Engineering for Agentic AI Coding Tools: An Exploratory Study*. [arXiv:2602.14690v5](https://arxiv.org/html/2602.14690v5), 30/06/2026; [DOI 10.48550/arXiv.2602.14690](https://doi.org/10.48550/arXiv.2602.14690).

- **Papel anterior:** discutir configurações, instruções e infraestrutura que influenciam agentes.
- **No TCC revisado:** não citada no LaTeX; histórico de revisão neste mapa.
- **Limites:** estudo observacional de adoção e configuração, sem estimar causalmente o benefício de preparar contexto para testes.
- **Acesso e correção:** registro e texto integral v5 consultados. É extensão de outro artigo no AIware 2026; não intercambiar título ou DOI das duas versões.
- **Decisão e por quê:** retirar para não transformar engenharia geral de agentes em outro objetivo. Os controles necessários serão descritos diretamente, com documentação técnica pertinente.

### 7.13 `arcuri2014` — mantida

**Andrea Arcuri e Lionel Briand.** *A Hitchhiker's Guide to Statistical Tests for Assessing Randomized Algorithms in Software Engineering*. STVR, 24(3), 219–250, 2014. [Página editorial e DOI 10.1002/stvr.1486](https://onlinelibrary.wiley.com/doi/10.1002/stvr.1486).

- **Papel e por quê:** fundamenta reconhecer a variação de saídas aleatorizadas e evitar conclusões baseadas em uma única execução.
- **No TCC:** metodologia e limites da análise (`metodologia.tex`, `experimentos.tex`).
- **Limites:** não demonstra suficiência de três repetições; não autoriza tratar todas as gerações como unidades independentes ou prometer poder estatístico. Não atribuir procedimentos detalhados a trechos não consultados.
- **Acesso e correção:** resumo e metadados editoriais; texto integral não recuperado. Ano do volume: 2014; publicação antecipada: 06/11/2012.
- **Decisão:** manter com uso restrito à variabilidade e à prudência metodológica.

### 7.14 `barr2015` — mantida

**Barr, Harman, McMinn, Shahbaz e Yoo.** *The Oracle Problem in Software Testing: A Survey*. IEEE TSE, 41(5), 507–525, 2015. [Manuscrito do autor](https://earlbarr.com/publications/testoracles.pdf); [DOI 10.1109/TSE.2014.2372785](https://doi.org/10.1109/TSE.2014.2372785).

- **Papel e por quê:** explica o problema de decidir se um comportamento é correto; sustenta distinguir execução, aprovação e verificações úteis.
- **No TCC:** fundamentação e classificação de resultados (`referencial.tex`, `experimentos.tex`).
- **Limites:** passar na versão de referência não demonstra correção completa; falhar uma asserção pode exigir análise de um possível defeito real.
- **Acesso e correção:** manuscrito integral na página do autor; registro IEEE com conteúdo limitado e metadados corroborados em repositório acadêmico. Preservar 2015 como ano do volume, embora o DOI contenha 2014.
- **Decisão:** manter para explicar o papel das asserções e os limites do código de referência.

### 7.15 `jia2011` — retirada

**Yue Jia e Mark Harman.** *An Analysis and Survey of the Development of Mutation Testing*. IEEE TSE, 37(5), 649–678, 2011. [DOI 10.1109/TSE.2010.62](https://doi.org/10.1109/TSE.2010.62); [registro acadêmico](https://mutationtesting.uni.lu/search_author.php?name=Mark+Harman).

- **Papel anterior:** revisão geral dos fundamentos de mutação.
- **No TCC revisado:** não citada no LaTeX; permanece documentada nesta auditoria.
- **Limites:** não valida um inventário manual pequeno como avaliação exaustiva; sobrevivência não demonstra equivalência.
- **Acesso e correção:** metadados conferidos no repositório acadêmico. A cópia CREST apareceu indexada com título, autores e DOI, mas o PDF não foi recuperado. **Conteúdo integral não revalidado nesta revisão.**
- **Decisão e por quê:** retirar do núcleo porque a revisão extensa de mutação deixou de ser necessária; Just e Inozemtseva sustentam o uso limitado previsto e foram recuperados integralmente.

### 7.16 `tabassum2026` — retirada

**Tabassum, Intesum, Arefin e Zaman.** *VibeCheck: Assessing the Quality of LLM-Generated Unit Tests: A Multi-agent Empirical Study across Heterogeneous Repositories*. [arXiv:2609.05978v2](https://arxiv.org/html/2609.05978v2), 14/09/2026.

- **Papel anterior:** distinguir possibilidade de execução e adequação das verificações.
- **No TCC revisado:** não citada no LaTeX; leitura complementar registrada aqui.
- **Limites:** utiliza rubricas, avaliação por agentes e ciclos de execução durante a geração. Seu julgamento de provável executabilidade não equivale à taxa observada de aprovação no nosso avaliador.
- **Acesso e correção:** registro e texto integral v2 consultados. A entrada anterior citava v1 de 05/09; a revisão encontrou v2 de 14/09 e informação de aceite POVC 2026, cujo evento ainda não ocorreu nesta data. Não inventar paginação editorial.
- **Decisão e por quê:** retirar para evitar uma avaliação subjetiva adicional e manter foco nas medidas observadas.

### 7.17 `just2014` — mantida

**Just, Jalali, Inozemtseva, Ernst, Holmes e Fraser.** *Are Mutants a Valid Substitute for Real Faults in Software Testing?* FSE 2014, 654–665. [Página dos autores](https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014-abstract.html); [DOI 10.1145/2635868.2635929](https://doi.org/10.1145/2635868.2635929).

- **Papel e por quê:** apresenta evidência da relação entre detecção de mutantes e defeitos reais, além de limites; fundamenta verificar detecção de alterações defeituosas junto da cobertura.
- **No TCC:** fundamentação e avaliação (`referencial.tex`, `experimentos.tex`).
- **Limites:** não garante que qualquer alteração represente bugs reais, nem que o inventário do TCC seja representativo de todos os defeitos. A taxa vale para o conjunto declarado.
- **Acesso e correção:** página, BibTeX e PDF integral dos autores consultados; página editorial ACM não recuperada nesta consulta. Autoria, título, evento, ano e páginas conferidos.
- **Decisão:** manter como fundamento da avaliação limitada de detecção.

### 7.18 `pythonAST` — mantida

**Python Software Foundation.** *ast — Abstract syntax trees*. [Documentação oficial](https://docs.python.org/3/library/ast.html).

- **Papel e por quê:** documenta extração sintática de definições, chamadas, imports e aliases sem importar ou executar o projeto.
- **No TCC:** especificação de R (`artefato.tex`).
- **Limites:** `ast.parse` não resolve escopos nem fornece um grafo completo de chamadas. Resolver imports explícitos é tarefa do artefato; relações dinâmicas e ambíguas podem permanecer desconhecidas. Não fundamenta busca recursiva ou limites numéricos.
- **Acesso e correção:** documentação oficial consultada, apresentada como Python 3.14.7. Isso não escolhe a versão experimental: a versão compatível com os projetos será congelada no piloto.
- **Decisão:** manter como documentação de implementação, sem atribuir à biblioteca capacidades que ela não oferece.

### 7.19 `coverageBranch` — mantida

**Coverage.py.** *Branch coverage measurement*. [Documentação oficial](https://coverage.readthedocs.io/en/latest/branch.html).

- **Papel e por quê:** explica cobertura de ramificações e relatórios utilizados na avaliação das funções.
- **No TCC:** medição de cobertura (`experimentos.tex`).
- **Limites:** `--branch` não filtra sozinho a função alvo; o instrumento precisa delimitar suas linhas e ramos. A percentagem geral de arquivo não deve ser chamada automaticamente de cobertura de ramos da função. Cobertura não valida o oráculo.
- **Acesso e correção:** documentação oficial consultada, apresentada como versão 7.16.2. Fixar a versão usada no piloto e registrar a forma de extração da unidade focal.
- **Decisão:** manter como referência operacional da medida.

### 7.20 `mutmutDocs` — retirada

**Projeto Mutmut.** *mutmut — Python mutation tester*. [Documentação oficial](https://mutmut.readthedocs.io/en/latest/).

- **Papel anterior:** opção para automatizar uma campanha de mutação.
- **No TCC revisado:** não citada no LaTeX e não é dependência obrigatória.
- **Limites:** seleção de testes e configurações como profundidade de pilha podem mudar os resultados; a existência da ferramenta não torna comparáveis inventários diferentes nem valida todos os mutantes.
- **Acesso e correção:** documentação oficial consultada, incluindo seleção de testes e `max_stack_depth`; não foi realizada integração experimental.
- **Decisão e por quê:** retirar porque o estudo usa inventário pequeno e fixo de alterações, revisado antes das gerações. A seleção e validação desse inventário serão descritas diretamente.

### 7.21 `cosmicrayDocs` — retirada

**Sixty North AS / projeto Cosmic Ray.** *Cosmic Ray: mutation testing for Python*. [Documentação oficial](https://cosmic-ray.readthedocs.io/en/latest/).

- **Papel anterior:** segunda alternativa de ferramenta automática de mutação.
- **No TCC revisado:** não citada no LaTeX e não é dependência obrigatória.
- **Limites:** executar testes sobre alterações de código não resolve equivalência nem representatividade dos defeitos; documentação de ferramenta não substitui a fundamentação dessas medidas.
- **Acesso e correção:** página oficial e descrição de funcionamento consultadas; não houve integração operacional.
- **Decisão e por quê:** retirar para não criar trabalho de comparação ou manutenção de ferramentas que não responde à pergunta central sobre contexto.

### 7.22 `codexdocs2026` — mantida

**OpenAI.** *Non-interactive mode*. [Documentação oficial](https://learn.chatgpt.com/docs/non-interactive-mode).

- **Papel e por quê:** documenta chamada programática, eventos estruturados, autenticação reutilizável e recolhimento da resposta final.
- **No TCC:** integração e separação de geração/avaliação (`artefato.tex`).
- **Limites:** iniciar uma nova sessão não exige necessariamente novo login, mas é preciso impedir reutilização de histórico. Sandbox de leitura não significa ausência de execução de comandos. A documentação não prova isolamento nem qualidade dos testes.
- **Acesso e correção:** documentação oficial consultada; CLI não disponível no ambiente desta revisão para confirmação operacional. Fixar versões, credenciais e telemetria no piloto.
- **Decisão:** manter como referência de integração, complementada pela configuração abaixo.

### 7.23 `claudedocs2026` — mantida

**Anthropic.** *Run Claude Code programmatically*. [Documentação oficial](https://code.claude.com/docs/en/headless).

- **Papel e por quê:** documenta operação não interativa e saídas estruturadas do segundo agente.
- **No TCC:** integração e separação de geração/avaliação (`artefato.tex`).
- **Limites:** `--allowedTools` controla autoaprovação, não define sozinho todas as ferramentas disponíveis. Configurações de projeto precisam de controle. O modo `--bare` tem exigências próprias de autenticação; não é atalho universal para usar uma assinatura.
- **Acesso e correção:** documentação oficial consultada; CLI não disponível nesta revisão para confirmação operacional. As repetições não devem reutilizar conversas com `--continue` ou `--resume`.
- **Decisão:** manter como referência de automação, com validação no piloto.

### 7.24 `django2026` — retirada como objeto fixo

**Django Software Foundation e colaboradores.** [Snapshot `2b30f6255b5ef84afbd827993643d52ef2c0963a`](https://github.com/django/django/tree/2b30f6255b5ef84afbd827993643d52ef2c0963a).

- **Papel anterior:** candidato a projeto de avaliação.
- **No TCC revisado:** não citado como objeto selecionado; histórico de candidatura preservado aqui.
- **Limites:** existência de commit e requisitos declarados não demonstra instalação, isolamento ou disponibilidade de seis funções elegíveis. Não sustenta comparação causal de tamanho de projetos.
- **Acesso e correção:** commit confirmado pela API GitHub, com integração em 08/09/2026; `pyproject.toml` consultado. Essa revisão declara Python ≥3.12, licença BSD-3-Clause e estado pre-alpha. A suíte não foi validada para o experimento.
- **Decisão e por quê:** retirar a seleção presumida; só poderá ser escolhido após atender aos critérios e ao piloto. Não é necessário usar esse snapshot por ter sido citado antes.

### 7.25 `sphinx2026` — retirada como objeto fixo

**Equipe Sphinx.** [Snapshot `e44a40eb2f810558ccd9da1425421270ccb81351`](https://github.com/sphinx-doc/sphinx/tree/e44a40eb2f810558ccd9da1425421270ccb81351).

- **Papel anterior:** segundo candidato a projeto de avaliação.
- **No TCC revisado:** não citado como objeto selecionado; histórico preservado neste mapa.
- **Limites:** manifesto e commit não demonstram execução independente das unidades nem adequação ao protocolo. Os dois projetos finais ainda dependem da seleção.
- **Acesso e correção:** commit de 07/08/2026 confirmado pela API GitHub e `pyproject.toml` consultado; declara Python ≥3.12, licença BSD-2-Clause e dependências como Docutils/Jinja2. Não houve validação experimental da instalação.
- **Decisão e por quê:** retirar a seleção presumida e condicionar eventual escolha ao piloto, reduzindo compromissos prematuros com ambientes complexos.

### 7.26 `codexConfig` — nova fonte complementar, mantida

**OpenAI.** *Configuration Reference*. [Documentação oficial](https://learn.chatgpt.com/docs/config-file/config-reference).

- **Papel e por quê:** documenta opções de ferramentas de execução, integrações e ferramentas MCP, necessárias para especificar um conjunto controlado de leitura e busca.
- **No TCC:** seção de separação entre geração e avaliação (`artefato.tex`), sem ampliar a fundamentação teórica.
- **Limites:** desligar uma ferramenta não prova que todas as rotas de execução ou acesso externo foram removidas. A lista efetiva de ferramentas precisa ser inspecionada e testada; o projeto completo também deve permanecer inacessível em L e R.
- **Acesso e correção:** documentação oficial consultada; implementação candidata ainda não validada no ambiente experimental. O endereço antigo em `developers.openai.com` redireciona ao endereço indicado.
- **Decisão:** adicionar porque detalhes de configuração não devem ser atribuídos apenas à página de modo não interativo.

### 7.27 `claudeCLI` — nova fonte complementar, mantida

**Anthropic.** *CLI reference*. [Documentação oficial](https://code.claude.com/docs/en/cli-reference).

- **Papel e por quê:** documenta restrição de ferramentas nativas e opções de execução necessárias para oferecer capacidades equivalentes às do outro agente.
- **No TCC:** seção de separação entre geração e avaliação (`artefato.tex`).
- **Limites:** `--tools` e `--disallowedTools` têm papéis diferentes de autoaprovação; ferramentas MCP exigem controle próprio. A existência de um modo restrito não dispensa verificar a versão, as ferramentas expostas e as tentativas de acesso proibidas.
- **Acesso e correção:** documentação oficial consultada, incluindo descrição de `--restricted` a partir de 2.1.248; nenhuma versão experimental foi escolhida ou testada nesta revisão.
- **Decisão:** adicionar como referência técnica específica, mantendo os detalhes fora do núcleo científico.

## 8. Conferência das decisões editoriais

| Grupo | Mantidas | Retiradas | Total examinado |
|---|---:|---:|---:|
| DSR, avaliação e fundamentos de testes | 7 | 1 | 8 |
| Estudos de LLMs e geração de testes | 6 | 3 | 9 |
| Documentação técnica e projetos da versão anterior | 4 | 4 | 8 |
| Documentações complementares novas | 2 | 0 | 2 |
| **Total** | **19** | **8** | **27** |

O conjunto mantido sustenta o problema, a metodologia, as medidas e a implementação proposta. As decisões locais — tamanho da matriz, uma única entrega, dependências diretas e inventário limitado de defeitos — são apresentadas como escolhas do protocolo, com suas razões e limitações. Uma referência não será usada para emprestar autoridade a um número que ela não propôs.

