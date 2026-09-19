# Projeto de TCC — políticas de contexto e testes unitários

Autor: Gabriel Lopes Pereira. IFC, Campus Araquari, Sistemas de Informação.
Versão de projeto e protocolo experimental, setembro de 2026.

## Como editar e compilar

No terminal, dentro da pasta do projeto, execute `make pdf`. O arquivo gerado
é `TCC-IFC.pdf`. Use `make clean` para remover os arquivos auxiliares.
O Makefile usa o `latexmk` do sistema quando disponível; neste ambiente,
há uma cópia local em `.texmf/`, junto com os pacotes `xurl` e `needspace`.
Essa pasta deve ser preservada para compilar com o BasicTeX instalado no Mac.

1. Extraia o ZIP inteiro.
2. Abra TCC-IFC.tex como arquivo principal.
3. No Overleaf, use New Project / Upload Project, envie o ZIP e selecione o compilador pdfLaTeX.
4. Em TeX Live/MiKTeX com português instalado, execute:

    latexmk -pdf -interaction=nonstopmode -halt-on-error TCC-IFC.tex

Sem latexmk, execute pdfLaTeX, BibTeX e pdfLaTeX duas vezes:

    pdflatex TCC-IFC.tex
    bibtex TCC-IFC
    pdflatex TCC-IFC.tex
    pdflatex TCC-IFC.tex

Instale os pacotes declarados no preâmbulo e os padrões de hifenização portugueses.
No Debian/Ubuntu, estes pertencem normalmente a texlive-lang-portuguese.
As dependências abnTeX2/Babel incluídas mantêm seus avisos de licença. Veja VENDOR.md.

## Versionamento

O Git inclui os fontes LaTeX, referências, documentação, exemplos e dependências
de compilação, inclusive os scripts e pacotes em `.texmf/`. O relatório
`exemplos/loja/resultado_demonstracao.json` é mantido como registro da execução
descrita na documentação do exemplo.

O `.gitignore` exclui o PDF gerado (`TCC-IFC.pdf`), os auxiliares do LaTeX,
`.build/`, metadados locais do TeX Live, ambientes e caches Python, arquivos
temporários e o comando de sessão local em `codex.txt`. Esses arquivos continuam
disponíveis localmente; o PDF pode ser recriado com `make pdf`.

## Organização

| Arquivo | Conteúdo |
|---|---|
| definicoes.tex | Título, autor, local, data e orientação |
| resumo.tex | Resumo em português e abstract |
| introducao.tex | Tema, delimitação, problema, justificativa e objetivos |
| referencial.tex | Fundamentos e trabalhos relacionados |
| metodologia.tex | DSR, matriz, amostragem e critérios do artefato |
| artefato.tex | CLI, políticas, algoritmo C3 e exemplo contínuo |
| experimentos.tex | Isolamento, ciclo, métricas, mutação e análise |
| planejamento.tex | Recursos, cronograma e ameaças |
| conclusao.tex | Contribuições e conclusão esperadas |
| apendices.tex | Manifestos, candidatas e rastreabilidade |
| referencias.bib | 25 referências verificadas e citadas |
| documentacao/ | Auditoria de fontes e justificativas técnicas |
| exemplos/loja/ | Demonstração executável e testes didáticos |

## Situação do trabalho e decisões pendentes

- O estudo principal **ainda não foi executado**. Não há resultados de Codex/Claude Code neste pacote.
- A matriz proposta é 384 trajetórias: 2 projetos × 8 unidades × 2 agentes × 4 políticas × 3 repetições.
- Há piloto separado de 32 trajetórias. C4 é opcional, acrescentando 96 à matriz principal.
- C0 contém implementação focal. C1 acrescenta estrutura local. C2 acrescenta usos e convenções. C3 acrescenta recuperação determinística.
- Django e Sphinx são candidatos com arquivos inspecionados. Ambiente, elegibilidade e revisões finais dependem do piloto.
- O harness está **especificado**, não implementado integralmente. Os comandos com tcc_harness descrevem a interface proposta.
- O exemplo loja é código autoral executável, sem agentes, com resultado local identificado. Ele não substitui o piloto.
- O cronograma de 14/set a 13/out é uma atualização da janela de um mês dos anexos, não uma data institucional confirmada.
- Os nomes de orientador e coorientador foram preservados de lsprdev/TCC. Confirmar continuidade antes da submissão.
- Confirmar com a orientação título, prazo, orçamento, versões/modelos, unidades, limites, critérios de mutação e plano de análise.

## Padrão do modelo anterior

A estrutura deriva do repositório https://github.com/lsprdev/TCC, revisão
a650f2b8d52b4a55d77c787814eca3f455f595c4: abnTeX2, A4, 12pt, impressão em um lado, Latin Modern, capítulos separados e citações autor-data.
O tema de correção de provas foi substituído pelo novo tema.
Ficha catalográfica, aprovação e dedicatória foram omitidas nesta versão de projeto para não apresentar documentação final ainda inexistente.
A aparência mantém o padrão anterior, mas não constitui certificação das normas institucionais ou ABNT mais recentes.

## Referências

As 25 entradas foram verificadas em fontes originais/editoriais e documentação oficial em 13/09/2026. A revisão é direcionada, não sistemática exaustiva.
O registro em documentacao/FONTES_VERIFICADAS.md explica correções de ano, título, autores e status de preprints.
Decisões como 3 repetições, 60 mil caracteres e 40 mutantes são escolhas propostas para o piloto, não valores prescritos pelos artigos.
