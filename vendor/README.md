# Dependências LaTeX incluídas

O projeto conserva a classe `abntex2` usada no TCC anterior. As dependências abaixo são incluídas para facilitar a compilação em instalações reduzidas de TeX Live; os cabeçalhos e avisos de licença foram preservados.

## abnTeX2 1.9.7

- Origem: https://github.com/abntex/abntex2/tree/2018-11-24-v1.9.7-ctan
- Arquivos em [abntex2/](abntex2/): `abntex2.cls`, `abntex2cite.sty`, `abntex2abrev.sty`, `abntex2-alf.bst`, `abntex2-num.bst`, `abntex2-options.bib`.
- Licença: LaTeX Project Public License (LPPL) 1.3 ou posterior; cópia em [LICENSE-abntex2.txt](abntex2/LICENSE-abntex2.txt).
- Preparação: os marcadores de distribuição `<VERSION>`, `<COPYRIGHT_YEAR>` e `<CURRENT_DATE>` do código-fonte foram substituídos por `1.9.7`, `2018` e `2018/11/24`, respectivamente. A lógica da classe e dos estilos não foi alterada.

## Babel — português 1.2t

- Projeto: Babel; autores e manutenção identificados nos cabeçalhos originais.
- Fonte distribuída do pacote, versão de 2021-07-09, obtida em: https://github.com/tbfraga/publishing/tree/74dda8a8c9f1940dc35ea3340d25e7504113eac3/accepted/CONEM2024/FCPCOM/portuges
- Arquivos em [babel-portuges/](babel-portuges/): `portuges.ldf`, `portuguese.ldf`, `brazil.ldf`, `brazilian.ldf`, fontes `portuges.dtx`, `portuges.ins` e documentação.
- Licença: LPPL 1.3 ou posterior. Avisos preservados; arquivos não modificados.

## Ferramentas e pacotes locais de TeX

A antiga pasta `.texmf/` foi transferida integralmente para [texmf/](texmf/). Ela contém a cópia de `latexmk` em `scripts/latexmk/latexmk.pl` e os pacotes `needspace` e `xurl` em `tex/latex/`. Os cabeçalhos e avisos de licença dos arquivos foram preservados. Metadados locais em `tlpkg/`, `web2c/` e `ls-R` ficam fora do Git.

O [latexmkrc](../latexmkrc) da raiz configura `TEXINPUTS`, `BSTINPUTS` e `BIBINPUTS` para localizar as dependências em `vendor/`. O [Makefile](../Makefile) usa a cópia local de `latexmk` quando não há uma instalada no sistema.

## Dependências fornecidas pela distribuição TeX

O restante é fornecido por TeX Live/MiKTeX ou Overleaf: `memoir`, Babel, Latin Modern, `hyperref`, `bookmark`, `enumitem`, BibTeX e demais pacotes declarados no preâmbulo. Para hifenização correta, a instalação local deve conter os padrões de português (no Debian/Ubuntu, normalmente o pacote `texlive-lang-portuguese`). A presença dos arquivos `.ldf` sozinha não carrega padrões de hifenização no formato pdfLaTeX.

Os arquivos de terceiros não alteram a autoria do texto acadêmico. A inclusão da classe conserva o padrão técnico do projeto anterior e não constitui certificação de conformidade com a versão mais recente de normas institucionais ou ABNT.
