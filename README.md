# TCC — seleção de contexto na geração de testes unitários

Gabriel Lopes Pereira · Sistemas de Informação · IFC Araquari

**Pergunta central:** preparar contexto melhora os testes ou reduz o esforço em comparação com permitir que o agente procure as informações no repositório?

## Protocolo

| Estratégia de obtenção/disponibilização de contexto | Material |
|---|---|
| Local (L) | Arquivo focal e declarações de tipos necessárias à assinatura |
| Recuperado (R) | L e definições de dependências diretas resolvidas estaticamente |
| Autônomo (A) | Código e documentação sanitizados, consultados pelo agente |

**4 projetos × 3 funções × 2 agentes × 3 estratégias × 2 repetições = 144 gerações.**

Codex e Claude Code recebem as mesmas doze funções. São 12 gerações por função, 36 por projeto, 72 por agente e 48 por estratégia. Cada geração usa uma sessão nova e uma entrega, sem execução ou reparo durante a geração; a avaliação é posterior. O piloto usa alvos externos à matriz.

A pesquisa mantém DSR e caracteriza o programa como uma instanciação. O experimento controlado avalia estratégias de contexto, com agente como fator secundário. Registra aprovação, cobertura focal, detecção de defeitos selecionados, parâmetros de pré-processamento, tempos, tokens de entrada/saída e custo monetário.

## Documentação de acompanhamento

- [Situação e próximos marcos](docs/STATUS.md)
- [Decisões e rastreabilidade da revisão do orientador](docs/REVISAO_ORIENTADOR_2026-10-02.md)
- [Anotações extraídas do PDF](docs/COMENTARIOS_PDF.md)
- [Verificação da revisão](docs/VERIFICACAO.md)
- [Documentação histórica](docs/historico/)

Status, pendências e histórico ficam em `/docs`, fora da monografia.

O instrumento está em [contextlab/](contextlab/README.md): CLI Python, estratégias L/R/A, adaptadores, avaliação separada e dois projetos didáticos. A interface real é `contextlab`; os comandos de `experimento.py` no texto são ilustrativos. A monografia usa a matriz de 144 gerações. A validação interna do ContextLab ainda descreve a matriz anterior de 216. O experimento principal não foi executado, e as demonstrações locais não são resultado dos agentes.

## Editar e compilar


No terminal, dentro da pasta:

```bash
make pdf
```

A saída é `TCC-IFC.pdf`; `make clean` remove auxiliares. O Makefile usa `latexmk` do sistema ou a cópia versionada. As dependências locais de compilação foram preservadas. É necessário ter os pacotes do preâmbulo e hifenização em português instalados.

No Overleaf, envie o ZIP da **branch revisada**, selecione `TCC-IFC.tex` como principal e use pdfLaTeX. Sem `latexmk`:

```bash
pdflatex TCC-IFC.tex
bibtex TCC-IFC
pdflatex TCC-IFC.tex
pdflatex TCC-IFC.tex
```

## Organização

Capítulos separados em arquivos `.tex`, entrada principal `TCC-IFC.tex` e bibliografia em `referencias.bib`. `contextlab/` contém o instrumento, os testes automatizados e os exemplos didáticos. `exemplos/loja/` contém a demonstração das métricas sem agentes. Licenças e dependências preservadas em [VENDOR.md](VENDOR.md).
