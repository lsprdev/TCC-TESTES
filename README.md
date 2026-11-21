# TCC — seleção de contexto na geração de testes unitários

Gabriel Lopes Pereira · Sistemas de Informação · IFC Araquari

## Onde encontrar cada coisa

Para escrever, comece por **[texto/capitulos/](texto/capitulos/)**. As referências ficam em **[bibliografia/referencias.bib](bibliografia/referencias.bib)** e o PDF gerado em **`pdf/TCC-IFC.pdf`**.

```text
TCC-IFC.tex              Arquivo principal: reúne as partes e define a formatação
texto/
  capitulos/            Introdução, fundamentação, metodologia e demais capítulos
  resumo.tex            Resumo e abstract
  definicoes.tex        Título, autor, orientador, local e data
bibliografia/           Referências em BibTeX
pdf/                    PDF gerado por make pdf (fora do Git)
docs/                   Orientações, status e histórico do trabalho
vendor/                 Dependências LaTeX, licenças e ferramentas incluídas
.build/                 Arquivos temporários e verificações locais (fora do Git)
```

Os capítulos, na ordem em que aparecem no trabalho:

| Parte | Arquivo para editar |
|---|---|
| Introdução | [introducao.tex](texto/capitulos/introducao.tex) |
| Fundamentação teórica | [referencial.tex](texto/capitulos/referencial.tex) |
| Trabalhos relacionados | [trabalhos_relacionados.tex](texto/capitulos/trabalhos_relacionados.tex) |
| Metodologia | [metodologia.tex](texto/capitulos/metodologia.tex) |
| ContextLab: arquitetura e funcionamento | [artefato.tex](texto/capitulos/artefato.tex) |
| Protocolo experimental (seções 6.1 a 6.6) | [experimentos.tex](texto/capitulos/experimentos.tex) |
| Protocolo experimental (seção 6.7, limitações e ameaças à validade) | [planejamento.tex](texto/capitulos/planejamento.tex) |
| Considerações finais | [conclusao.tex](texto/capitulos/conclusao.tex) |

`vendor/` reúne arquivos de terceiros; a escrita do TCC fica em `texto/`. A configuração de compilação está em `Makefile` e `latexmkrc`.

**Pergunta central:** preparar contexto melhora os testes ou reduz o esforço em comparação com permitir que o agente procure as informações no repositório?

## Protocolo

| Estratégia de obtenção/disponibilização de contexto | Material |
|---|---|
| Local (L) | Arquivo focal e declarações de tipos necessárias à assinatura |
| Recuperado (R) | L e definições de dependências diretas resolvidas estaticamente |
| Autônomo (A) | Visão preparada do repositório, com código de produção e documentação permitidos, consultada pelo agente por listagem, leitura e busca |

**4 projetos × 3 funções × 1 agente (Codex) × 3 estratégias × 3 repetições = 108 gerações.**

O Codex recebe as mesmas doze funções em L/R/A, com modelo e configuração fixados. São 9 gerações por função, 27 por projeto e 36 por estratégia. Uma geração pode conter vários casos de teste; 108 é o número de tentativas, não de testes coletados. Cada geração usa uma sessão nova e uma entrega, sem execução ou reparo durante a geração; a avaliação é posterior. O piloto usa alvos externos à matriz.

A pesquisa mantém DSR e caracteriza o programa como uma instanciação. O experimento controlado avalia estratégias de contexto, mantendo o agente como configuração controlada. Registra aprovação, cobertura focal, detecção de defeitos selecionados, parâmetros de pré-processamento, tempos, tokens de entrada/saída e custo monetário.

A amostra descrita no TCC reúne as aplicações **Fava** (web) e **bump-my-version** (linha de comando) e as bibliotecas **python-dotenv e python-stdnum**, com três alvos por projeto. O estado da validação técnica e as pendências estão em [docs/STATUS.md](docs/STATUS.md).

## Documentação de acompanhamento

- [Situação, decisões vigentes e próximos marcos](docs/STATUS.md)
- [Plano de avaliação das doze funções: casos, fontes e defeitos candidatos](docs/PLANO_AVALIACAO_FUNCOES.md)
- [Dados registrados no experimento](docs/REGISTRO_EXPERIMENTAL.md)
- [Análise geral de 15/11/2026: verificação do texto, das fontes e do instrumento](docs/ANALISE_2026-11-15.md)
- [Protocolo de 108 gerações, vigente desde 18/10/2026](docs/REVISAO_PROTOCOLO_2026-10-18.md)
- [Histórico](docs/historico/): seleção dos projetos, revisões do orientador, exercícios didáticos, verificações anteriores e justificativa das fontes

Status, pendências e histórico ficam em `/docs`, fora da monografia. O texto acadêmico apresenta o estudo e seus procedimentos em redação pronta para o orientador, sem comentários sobre o andamento do trabalho. Essa [regra de redação](docs/STATUS.md#regra-de-redação-do-tcc) orienta as próximas revisões.

Para entender os resultados do instrumento, consulte o [guia dos arquivos de saída](https://github.com/lsprdev/contextlab/blob/main/docs/SAIDAS.md): ele explica cada registro, as cópias da entrega e a relação entre casos de teste e aprovação da suíte.

O segundo projeto de aprendizado é o [OrçaAPI](https://github.com/lsprdev/contextlab/blob/main/projects/orcamentos/README.md),
uma API de orçamentos com FastAPI e SQLite. Ele permite exercitar uma função
com dependências locais e uma rota HTTP. A [preparação e as verificações](docs/historico/ORCAAPI.md)
estão no histórico; esse exercício permanece fora da amostra principal.

O instrumento fica em repositório próprio, [lsprdev/contextlab](https://github.com/lsprdev/contextlab), com licença MIT: CLI Python, estratégias L/R/A, adaptadores, avaliação separada e os projetos didáticos. Este repositório guarda só a monografia e o acompanhamento. Para usar o ContextLab, clone-o ao lado deste (`~/Code/contextlab`) e siga o README de lá. Comece pela aplicação [cambio](https://github.com/lsprdev/contextlab/blob/main/projects/cambio/README.md) e pelo [guia da primeira execução](https://github.com/lsprdev/contextlab/blob/main/docs/PRIMEIRO_PROJETO.md). A [referência de comandos](https://github.com/lsprdev/contextlab/blob/main/docs/COMANDOS.md) reúne todas as opções, exemplos e formas de uso. A interface permite consultar `contextlab cambio plan` e `contextlab cambio runs`; cada aplicação tem seu `contextlab.json`. Loja e Agenda são fixtures internas dos testes do instrumento.

A monografia e a validação do ContextLab usam a matriz de 108 gerações, reunida em um manifesto com os quatro projetos. Na coleta principal, os blocos de função e repetição e as três estratégias dentro deles são sorteados com semente registrada. A avaliação de outros agentes fica para trabalhos futuros; o adaptador Claude permanece disponível para extensões do instrumento, fora da matriz atual. O experimento principal não foi executado. Câmbio é um exercício autoral externo à amostra, e suas demonstrações com testes fixos não são resultado do agente.

## Editar e compilar

No terminal, na raiz do projeto:

```bash
make pdf
```

A saída para abrir ou compartilhar é **`pdf/TCC-IFC.pdf`**. Os auxiliares (`.aux`, `.log`, `.bbl` etc.) ficam em `.build/latex/`; `make clean` remove esses auxiliares e conserva o PDF. O Makefile usa `latexmk` do sistema ou a cópia incluída em `vendor/texmf/`. É necessário ter pdfLaTeX, BibTeX, os pacotes do preâmbulo e hifenização em português instalados.

No VS Code com [LaTeX Workshop](https://github.com/James-Yu/LaTeX-Workshop/wiki/Compile), a receita **TCC: make pdf** usa o mesmo comando. Os arquivos em `texto/` indicam o arquivo principal para permitir compilar enquanto você edita um capítulo. O explorador oculta `.build/` e os metadados locais de TeX; o PDF continua visível em `pdf/`.

No Overleaf, envie `TCC-IFC.tex`, `latexmkrc` e as pastas `texto/`, `bibliografia/` e `vendor/`, mantendo a estrutura. Selecione `TCC-IFC.tex` como principal e use pdfLaTeX. O `latexmkrc` configura a busca das dependências nas subpastas, conforme a [documentação do Overleaf](https://docs.overleaf.com/managing-projects-and-files/the-latexmkrc-file). O PDF do Overleaf é baixado pela interface do serviço; `pdf/` é o destino da compilação local.

Para compilar localmente, use `make pdf`: executar `pdflatex` sozinho não carrega os caminhos configurados no `latexmkrc`.

As dependências e suas licenças estão documentadas em [vendor/README.md](vendor/README.md).
