# Catálogo de projetos candidatos ao experimento

Pesquisa realizada em **18/10/2026**. Este documento reúne **26 projetos Python** para avaliação e escolha pelo autor, incluindo os quatro da pesquisa inicial: python-dotenv, python-stdnum, markdown-it-py e python-frontmatter.

**Ampliação da pesquisa:** consulte também [dez aplicações com regras de negócio](APLICACOES_CANDIDATAS.md). A orientação de seleção acordada com o autor passou a ser **duas bibliotecas e duas aplicações**. Este primeiro catálogo concentra bibliotecas, frameworks e ferramentas; usar utilitários de Django ou Sphinx não equivale a avaliar regras de negócio de um backend de produto.

**Projetos escolhidos para preparação:** python-dotenv e python-stdnum como bibliotecas, junto das aplicações Fava e wger. A justificativa e as pendências estão em [STATUS.md](../STATUS.md). A escolha ainda depende de validação técnica e congelamento. O protocolo continua sendo quatro projetos, três funções por projeto, Codex, L/R/A e três repetições: **108 tentativas de geração**. Os três alvos sugeridos em cada ficha são pontos de partida para inspeção, não uma aprovação técnica nem uma lista definitiva de funções.

Os doze alvos dos quatro projetos escolhidos também estão descritos na [metodologia](../../texto/capitulos/metodologia.tex), com suas funções e versões. O TCC apresenta a seleção diretamente, enquanto este catálogo e [STATUS.md](../STATUS.md) mantêm as pendências de validação. A escrita não depende da instalação imediata; a confirmação técnica permanece necessária antes do congelamento e da coleta.

## Como a pesquisa foi feita

- Consulta aos repositórios, à documentação oficial e aos metadados das versões publicadas no PyPI.
- Download das distribuições-fonte dessas versões, conferência do SHA-256 informado pelo PyPI e inspeção estática dos arquivos e das funções indicadas.
- Verificação da presença de testes nas distribuições ou nos repositórios. Presença de testes não comprova que eles passam, cobrem os alvos ou funcionam no avaliador do TCC.
- **Não foram instalados os projetos nem executados seus testes ou o ContextLab contra eles.** Instalação reproduzível, funcionamento sem rede, recuperação de dependências, cobertura e defeitos ainda dependem de validação.

As versões abaixo são as consultadas nesta data. A página de cada versão no PyPI permite acessar sua distribuição-fonte em “Download files”. Os caminhos das funções correspondem a essa distribuição; o ramo principal do GitHub e a documentação `latest` podem mostrar outra revisão. Na seleção final será necessário registrar também o commit correspondente e os hashes dos artefatos.

As dependências listadas são de execução, resumidas; não incluem todos os requisitos de desenvolvimento, construção e testes. Python 3.12 é um ponto de partida a avaliar para um ambiente comum, pois atende às restrições declaradas dos candidatos que informam uma versão mínima. Isso não substitui a verificação de compatibilidade.

## Visão geral

O **esforço estimado** considera preparação das funções sugeridas, isolamento do ambiente e adequação ao ContextLab. É uma avaliação qualitativa desta inspeção, não uma medição nem um ranking de qualidade. “Baixo” ainda exige piloto; “alto” pode decorrer de um arquivo focal grande, mesmo quando instalar a biblioteca é simples.

| Nº | Projeto e ficha | Domínio | Versão consultada | Esforço estimado |
|---|---|---|---|---|
| 01 | [python-dotenv](#01-python-dotenv) | Configuração e interpolação | 1.2.4 | Baixo |
| 02 | [python-stdnum](#02-python-stdnum) | Validação de identificadores | 2.2 | Baixo |
| 03 | [markdown-it-py](#03-markdown-it-py) | Análise de Markdown | 4.2.0 | Moderado |
| 04 | [python-frontmatter](#04-python-frontmatter) | Metadados em documentos | 1.3.0 | Moderado |
| 05 | [pathspec](#05-pathspec) | Caminhos e padrões de arquivos | 1.1.1 | Moderado |
| 06 | [boltons](#06-boltons) | Utilitários e coleções | 26.2.0 | Moderado |
| 07 | [more-itertools](#07-more-itertools) | Iteradores | 11.2.1 | Alto |
| 08 | [toolz](#08-toolz) | Transformações funcionais | 1.2.0 | Baixo |
| 09 | [packaging](#09-packaging) | Nomes, versões e pacotes | 26.3 | Baixo |
| 10 | [python-slugify](#10-python-slugify) | Normalização de texto | 9.1.3 | Moderado |
| 11 | [humanize](#11-humanize) | Formatação legível de valores | 4.16.0 | Moderado |
| 12 | [Babel](#12-babel) | Internacionalização | 2.18.0 | Alto |
| 13 | [python-dateutil](#13-python-dateutil) | Datas e calendários | 2.9.0.post0 | Moderado |
| 14 | [isodate](#14-isodate) | Datas e durações ISO 8601 | 0.7.2 | Baixo |
| 15 | [validators](#15-validators) | Validação de strings | 0.36.0 | Moderado |
| 16 | [w3lib](#16-w3lib) | URLs e HTML | 2.5.0 | Baixo |
| 17 | [furl](#17-furl) | Manipulação de URLs | 2.1.4 | Moderado |
| 18 | [NetworkX](#18-networkx) | Algoritmos de grafos | 3.7 | Alto |
| 19 | [Jinja2](#19-jinja2) | Templates e filtros | 3.1.6 | Moderado |
| 20 | [Mistune](#20-mistune) | Markdown e tratamento de texto | 3.3.4 | Moderado |
| 21 | [sqlparse](#21-sqlparse) | Análise e formatação de SQL | 0.6.0 | Moderado |
| 22 | [TOMLKit](#22-tomlkit) | Documentos TOML | 0.15.2 | Moderado |
| 23 | [Dictdiffer](#23-dictdiffer) | Comparação de estruturas | 0.10.0 | Moderado |
| 24 | [glom](#24-glom) | Acesso e transformação de dados | 25.12.0 | Alto |
| 25 | [Django](#25-django) | Utilitários de um framework web | 6.1.2 | Moderado |
| 26 | [Sphinx](#26-sphinx) | Documentação e processamento de texto | 9.1.0 | Moderado |

## Fichas para avaliação

### 01. python-dotenv

[Repositório e guia](https://github.com/theskumar/python-dotenv) · [Versão 1.2.4 e fontes](https://pypi.org/project/python-dotenv/1.2.4/)

Lê arquivos `.env` e resolve variáveis. Permite comparar análise de strings com resolução que envolve outros módulos e o ambiente do processo.

**Ambiente:** Python ≥ 3.10; sem dependências obrigatórias de execução. Testes encontrados em `tests/` na distribuição-fonte.

**Funções para inspecionar:**

- `src/dotenv/parser.py::parse_value`
- `src/dotenv/variables.py::parse_variables`
- `src/dotenv/main.py::resolve_variables`

**Atenção:** fixar e restaurar variáveis de ambiente; passar entradas controladas, evitando descoberta automática de arquivos do computador. `parse_value` recebe um objeto de leitura interno, não apenas uma string. O interesse para R está nas definições realmente externas ao arquivo focal.

### 02. python-stdnum

[Repositório](https://github.com/arthurdejong/python-stdnum/) · [Documentação](https://arthurdejong.org/python-stdnum/doc/) · [Versão 2.2 e fontes](https://pypi.org/project/python-stdnum/2.2/)

Valida e normaliza identificadores, incluindo CPF, ISBN e documentos fiscais. Oferece regras explícitas, entradas inválidas e dependências entre validadores.

**Ambiente:** Python ≥ 3.8; sem dependências obrigatórias. A distribuição contém testes, com uso importante de doctests, além de exemplos nas docstrings.

**Funções para inspecionar:**

- `stdnum/br/cpf.py::validate`
- `stdnum/isbn.py::validate`
- `stdnum/es/nif.py::validate`

**Atenção:** reservar os testes e retirar exemplos de teste do contexto conforme o protocolo; excluir apenas `tests/` não basta. Os alvos sugeridos são validadores locais. Evitar serviços de consulta remota e validar a distinção entre retornos normalizados e diferentes exceções.

### 03. markdown-it-py

[Repositório](https://github.com/executablebooks/markdown-it-py) · [Documentação](https://markdown-it-py.readthedocs.io/) · [Versão 4.2.0 e fontes](https://pypi.org/project/markdown-it-py/4.2.0/)

Implementa um analisador de Markdown modular. Combina funções auxiliares relativamente pequenas com regras que dependem do estado do analisador.

**Ambiente:** Python ≥ 3.10; dependência `mdurl`. Os testes estão em `tests/` no repositório, mas não vieram na distribuição-fonte consultada.

**Funções para inspecionar:**

- `markdown_it/helpers/parse_link_destination.py::parseLinkDestination`
- `markdown_it/helpers/parse_link_title.py::parseLinkTitle`
- `markdown_it/rules_block/heading.py::heading`

**Atenção:** `heading` precisa de estado e objetos internos coerentes. É uma alternativa interessante para dependências locais, mas requer preparar fixtures sem fornecer ao agente testes existentes ou respostas esperadas. Fixar plugins e opções utilizados.

### 04. python-frontmatter

[Repositório](https://github.com/eyeseast/python-frontmatter) · [Documentação](https://python-frontmatter.readthedocs.io/) · [Versão 1.3.0 e fontes](https://pypi.org/project/python-frontmatter/1.3.0/)

Separa metadados iniciais e conteúdo de documentos. Tem um domínio fácil de explicar no TCC e interação com tratadores de formatos.

**Ambiente:** Python ≥ 3.10; dependência PyYAML. Há testes em `tests/` no repositório; eles não vieram na distribuição-fonte consultada.

**Funções para inspecionar:**

- `frontmatter/__init__.py::parse`
- `frontmatter/__init__.py::dump`
- `frontmatter/__init__.py::detect_format`

**Atenção:** os três alvos compartilham arquivo; isso pode reduzir a diferença entre L e R. A seleção dinâmica de tratadores também pode limitar a recuperação estática. Começar por formatos e tratadores fixos; `dump` exige um destino controlado, como um buffer ou arquivo temporário.

### 05. pathspec

[Repositório](https://github.com/cpburnz/python-pathspec) · [Documentação](https://python-path-specification.readthedocs.io/en/latest/) · [Versão 1.1.1 e fontes](https://pypi.org/project/pathspec/1.1.1/)

Trabalha com padrões de caminhos, incluindo regras semelhantes a `.gitignore`. Permite explorar precedência de padrões e operações sobre caminhos locais.

**Ambiente:** Python ≥ 3.9; sem dependências obrigatórias na instalação básica. Existem mecanismos opcionais de correspondência com bibliotecas externas. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `pathspec/util.py::normalize_file`
- `pathspec/util.py::check_match_file`
- `pathspec/util.py::iter_tree_files`

**Atenção:** fixar separadores e sistema operacional. A travessia de diretórios exige uma árvore temporária e controle de links simbólicos. Os alvos compartilham módulo; verificar se objetos de padrões introduzem dependências novas em R e evitar extras desnecessários.

### 06. boltons

[Repositório](https://github.com/mahmoud/boltons) · [Documentação](https://boltons.readthedocs.io/) · [Versão 26.2.0 e fontes](https://pypi.org/project/boltons/26.2.0/)

Coleção de utilitários para iteráveis, strings e estruturas aninhadas. Oferece operações com casos de borda claros e sem serviços externos aparentes nos alvos.

**Ambiente:** Python ≥ 3.7; sem dependências obrigatórias. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `boltons/iterutils.py::chunked_iter`
- `boltons/iterutils.py::remap`
- `boltons/strutils.py::parse_int_list`

**Atenção:** a organização favorece módulos independentes; pode servir ao grupo de funções autocontidas, mas acrescentar pouco em R. Os arquivos sugeridos têm aproximadamente 59 mil e 47 mil caracteres brutos. `remap` envolve estruturas aninhadas, ciclos e callbacks: exige referências cuidadosas.

### 07. more-itertools

[Repositório](https://github.com/more-itertools/more-itertools) · [Documentação](https://more-itertools.readthedocs.io/en/stable/) · [Versão 11.2.1 e fontes](https://pypi.org/project/more-itertools/11.2.1/)

Implementa operações sobre iteradores, úteis para testar limites, consumo parcial e agrupamento.

**Ambiente:** Python ≥ 3.11; sem dependências obrigatórias. Testes em `tests/test_more.py` e `tests/test_recipes.py` na distribuição.

**Funções para inspecionar:**

- `more_itertools/more.py::chunked`
- `more_itertools/more.py::windowed`
- `more_itertools/more.py::split_when`

**Atenção:** `more.py` tem aproximadamente **175 mil caracteres brutos**. Como L inclui o arquivo focal inteiro, o tamanho pode inviabilizar esses alvos no limite escolhido. Não resolver isso truncando L ou extraindo funções artificialmente. Consumo de geradores e predicados também precisam de controle.

### 08. toolz

[Repositório](https://github.com/pytoolz/toolz) · [Documentação](https://toolz.readthedocs.io/en/latest/) · [Versão 1.2.0 e fontes](https://pypi.org/project/toolz/1.2.0/)

Utilitários funcionais para coleções e dicionários. Entradas pequenas permitem testar ausência de chaves, caminhos aninhados e transformação de valores.

**Ambiente:** Python ≥ 3.9; sem dependências obrigatórias. Testes em `toolz/tests/` na distribuição.

**Funções para inspecionar:**

- `toolz/dicttoolz.py::get_in`
- `toolz/dicttoolz.py::update_in`
- `toolz/itertoolz.py::groupby`

**Atenção:** usar funções e callbacks determinísticos, verificando mutação e preservação das entradas. Parte dos auxiliares está no próprio arquivo, portanto é necessário conferir se há diferença efetiva entre L e R. Avaliar a implementação Python `toolz`, mantendo `cytoolz` fora da configuração.

### 09. packaging

[Repositório](https://github.com/pypa/packaging) · [Documentação](https://packaging.pypa.io/) · [Versão 26.3 e fontes](https://pypi.org/project/packaging/26.3/)

Trata nomes, versões e formatos de distribuição Python. Tem regras documentadas e uma combinação de normalização e análise de estruturas.

**Ambiente:** Python ≥ 3.9; sem dependências obrigatórias. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/packaging/utils.py::canonicalize_name`
- `src/packaging/utils.py::parse_wheel_filename`
- `src/packaging/utils.py::parse_sdist_filename`

**Atenção:** distinguir nomes inválidos, versões e tags de plataforma. Os tipos necessários à assinatura já podem ser incluídos em L, reduzindo o ganho de informação em R. A biblioteca também aparece como dependência de outros candidatos; considerar essa relação ao compor a amostra.

### 10. python-slugify

[Repositório e guia](https://github.com/un33k/python-slugify) · [Versão 9.1.3 e fontes](https://pypi.org/project/python-slugify/9.1.3/)

Converte texto em identificadores próprios para URLs. Unicode, substituições, separadores e limites de tamanho geram comportamentos verificáveis.

**Ambiente:** Python ≥ 3.10; dependência `text-unidecode`. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `slugify/slugify.py::slugify`
- `slugify/slugify.py::_modern_truncate`
- `slugify/_legacy.py::smart_truncate`

**Atenção:** nesta versão, `slugify` seleciona entre implementações legada e moderna; `_modern_truncate` é uma função interna. Fixar algoritmo e mecanismo de transliteração, pois bibliotecas opcionais instaladas podem alterar a escolha automática. Os dois truncadores têm comportamentos diferentes e podem tornar a seleção redundante; são alternativas a revisar, não três escolhas já aprovadas.

### 11. humanize

[Repositório](https://github.com/python-humanize/humanize) · [Documentação](https://humanize.readthedocs.io/) · [Versão 4.16.0 e fontes](https://pypi.org/project/humanize/4.16.0/)

Apresenta números, tamanhos e durações em formato legível. Permite discutir arredondamento, limiares de unidades e dependência de tradução.

**Ambiente:** Python ≥ 3.10; sem dependências obrigatórias. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/humanize/filesize.py::naturalsize`
- `src/humanize/number.py::intcomma`
- `src/humanize/time.py::naturaldelta`

**Atenção:** fixar idioma e restaurar o estado de internacionalização entre testes. Usar durações explícitas; não basear expectativas no relógio atual. Casos nas fronteiras das unidades são mais informativos que apenas exemplos usuais. Verificar quais funções de tradução são recuperadas estaticamente.

### 12. Babel

[Repositório](https://github.com/python-babel/babel) · [Documentação](https://babel.pocoo.org/) · [Versão 2.18.0 e fontes](https://pypi.org/project/Babel/2.18.0/)

Implementa formatação e interpretação de números, moedas e datas conforme localidades. Tem bastante informação contextual em regras e dados locais.

**Ambiente:** Python ≥ 3.8; `pytz` é exigido apenas em Python < 3.9. A distribuição inclui dados de localidades e testes em `tests/`.

**Funções para inspecionar:**

- `babel/numbers.py::parse_decimal`
- `babel/numbers.py::format_currency`
- `babel/dates.py::format_datetime`

**Atenção:** definir localidade, fuso, moeda e valores explícitos. Os módulos têm aproximadamente 63 mil e 76 mil caracteres brutos; verificar o limite de L. Definir a disponibilização dos dados de localidades na preparação, pois o código isolado não descreve todos os resultados possíveis.

### 13. python-dateutil

[Repositório](https://github.com/dateutil/dateutil) · [Documentação](https://dateutil.readthedocs.io/en/stable/) · [Versão 2.9.0.post0 e fontes](https://pypi.org/project/python-dateutil/2.9.0.post0/)

Fornece operações de datas e calendários. Há funções compactas e uma interface de análise de datas com dependências e regras mais amplas.

**Ambiente:** metadados aceitam Python ≥ 2.7, excluindo 3.0–3.2; a compatibilidade com o Python moderno escolhido precisa ser testada. Dependência `six`; testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/dateutil/easter.py::easter`
- `src/dateutil/utils.py::within_delta`
- `src/dateutil/parser/_parser.py::parse`

**Atenção:** `within_delta` é bastante simples; `parse` delega o processamento a um objeto e seu arquivo tem aproximadamente 59 mil caracteres. Passar valores padrão e fusos explícitos, evitando completar datas com informações do momento da execução. Avaliar se a cobertura focal de `parse` é informativa.

### 14. isodate

[Repositório e documentação](https://github.com/gweis/isodate/) · [Versão 0.7.2 e fontes](https://pypi.org/project/isodate/0.7.2/)

Analisa datas, horários e durações ISO 8601. Oferece módulos separados e regras com entradas válidas, inválidas e casos de fronteira.

**Ambiente:** Python ≥ 3.7; sem dependências obrigatórias. A distribuição inclui testes de datas, horários e durações em `tests/`.

**Funções para inspecionar:**

- `src/isodate/isodates.py::parse_date`
- `src/isodate/isotime.py::parse_time`
- `src/isodate/isoduration.py::parse_duration`

**Atenção:** definir o comportamento documentado pela biblioteca, sem presumir suporte a toda variação do padrão. Meses e anos não equivalem a quantidades fixas de segundos; verificar os diferentes tipos de retorno. É uma alternativa para comparar análise de strings com dependências locais de calendário e duração.

### 15. validators

[Repositório](https://github.com/python-validators/validators) · [Documentação](https://python-validators.github.io/validators/) · [Versão 0.36.0 e fontes](https://pypi.org/project/validators/0.36.0/)

Valida strings, incluindo domínios, e-mails e URLs. Os módulos são separados e utilizam um mecanismo comum de validação.

**Ambiente:** Python ≥ 3.11; sem dependências obrigatórias na instalação básica. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/validators/domain.py::domain`
- `src/validators/email.py::email`
- `src/validators/url.py::url`

**Atenção:** os decoradores fazem parte do comportamento observado: não presumir retorno estritamente booleano, pois pode haver `ValidationError`. Fixar opções de validação e verificar no piloto que os caminhos escolhidos permanecem locais. Documentação e versão publicada precisam ser confrontadas para evitar usar assinaturas antigas.

### 16. w3lib

[Repositório](https://github.com/scrapy/w3lib) · [Documentação](https://w3lib.readthedocs.io/en/latest/) · [Versão 2.5.0 e fontes](https://pypi.org/project/w3lib/2.5.0/)

Reúne utilitários de URLs, HTML e codificação. Os alvos operam sobre strings, sem exigir uma execução completa do Scrapy.

**Ambiente:** Python ≥ 3.10; sem dependências obrigatórias. Testes em `tests/`, incluindo módulos específicos de URLs e HTML, na distribuição.

**Funções para inspecionar:**

- `w3lib/url.py::canonicalize_url`
- `w3lib/url.py::add_or_replace_parameters`
- `w3lib/html.py::remove_tags`

**Atenção:** controlar codificação, parâmetros repetidos, fragmentos e ordenação. Manipular uma URL não implica fazer uma requisição HTTP. Verificar o quanto das dependências já está no arquivo focal; a biblioteca pode fornecer tanto funções autocontidas quanto chamadas a outros módulos.

### 17. furl

[Repositório e documentação](https://github.com/gruns/furl) · [Versão 2.1.4 e fontes](https://pypi.org/project/furl/2.1.4/)

Manipula URLs e seus componentes. Seus auxiliares permitem testar junção de caminhos, segmentos vazios e identificação de esquema.

**Ambiente:** a versão não informa `Requires-Python` nos metadados consultados; compatibilidade precisa de piloto. Dependências `six` e `orderedmultidict`. Testes em `tests/test_furl.py` e `tests/test_omdict1D.py` na distribuição.

**Funções para inspecionar:**

- `furl/furl.py::join_path_segments`
- `furl/furl.py::remove_path_segments`
- `furl/furl.py::get_scheme`

**Atenção:** o arquivo comum tem aproximadamente 64 mil caracteres brutos. Esses auxiliares podem ser autocontidos e `get_scheme` é pequeno; conferir tanto o orçamento de L quanto a variedade de comportamentos. As classes principais oferecem mais estado, mas exigiriam uma nova seleção de alvos.

### 18. NetworkX

[Repositório](https://github.com/networkx/networkx) · [Documentação](https://networkx.org/documentation/stable/) · [Versão 3.7 e fontes](https://pypi.org/project/networkx/3.7/)

Implementa algoritmos de grafos. Acrescenta um domínio diferente dos analisadores de texto, com objetos, invariantes e pré-condições relevantes.

**Ambiente:** Python ≥ 3.12, excluindo 3.14.1; instalação básica sem dependências obrigatórias. Extras acrescentam pacotes científicos. Testes distribuídos nos subpacotes `networkx/**/tests/`.

**Funções para inspecionar:**

- `networkx/algorithms/components/connected.py::is_connected`
- `networkx/algorithms/dag.py::topological_sort`
- `networkx/algorithms/shortest_paths/weighted.py::dijkstra_path`

**Atenção:** controlar grafos, pesos, ordem e mecanismos de despacho. Os arquivos dos dois últimos alvos têm aproximadamente 47 mil e 84 mil caracteres. Parte do trabalho é delegada a outros algoritmos: verificar recuperação estática e cobertura focal. Usar grafos locais pequenos, sem datasets externos.

### 19. Jinja2

[Repositório](https://github.com/pallets/jinja/) · [Documentação](https://jinja.palletsprojects.com/) · [Versão 3.1.6 e fontes](https://pypi.org/project/Jinja2/3.1.6/)

Motor de templates com filtros e funções de texto. Permite estudar contexto de configuração, escape e comportamento de tipos próprios.

**Ambiente:** Python ≥ 3.7; dependência MarkupSafe. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/jinja2/filters.py::do_truncate`
- `src/jinja2/filters.py::do_wordwrap`
- `src/jinja2/utils.py::urlize`

**Atenção:** fornecer um `Environment` coerente aos filtros que o exigem e fixar suas políticas. `filters.py` tem aproximadamente 55 mil caracteres brutos. Diferenciar texto simples e conteúdo marcado como seguro; avaliar os decoradores na identificação do alvo e na recuperação de dependências.

### 20. Mistune

[Repositório](https://github.com/lepture/mistune) · [Documentação](https://mistune.lepture.com/) · [Versão 3.3.4 e fontes](https://pypi.org/project/mistune/3.3.4/)

Analisador de Markdown com auxiliares de texto e parsing de links. É uma alternativa ao markdown-it-py para avaliar outra organização interna.

**Ambiente:** Python ≥ 3.8; `typing-extensions` apenas em Python < 3.11. Testes e fixtures em `tests/` na distribuição.

**Funções para inspecionar:**

- `src/mistune/_inline/links.py::parse_link`
- `src/mistune/util.py::escape_url`
- `src/mistune/util.py::strip_end`

**Atenção:** `parse_link` está em um módulo interno; existe também uma função homônima delegadora em `helpers.py`, que não é o alvo acima. Os auxiliares são mais simples que o parser. Se escolhido junto de markdown-it-py, justificar a repetição do domínio Markdown na amostra de apenas quatro projetos.

### 21. sqlparse

[Repositório](https://github.com/andialbrecht/sqlparse) · [Documentação](https://sqlparse.readthedocs.io/) · [Versão 0.6.0 e fontes](https://pypi.org/project/sqlparse/0.6.0/)

Analisa e formata texto SQL sem executar consultas. Oferece validação de opções, tratamento de strings e tokenização.

**Ambiente:** Python ≥ 3.10; sem dependências obrigatórias. Testes em `tests/` na distribuição. Os alvos sugeridos não exigem servidor de banco de dados.

**Funções para inspecionar:**

- `sqlparse/formatter.py::validate_options`
- `sqlparse/utils.py::split_unquoted_newlines`
- `sqlparse/lexer.py::tokenize`

**Atenção:** `tokenize` delega a um objeto `Lexer`; obter cobertura alta dessa função pode dizer pouco sobre a análise efetiva. Controlar configuração do lexer e esgotar geradores quando necessário. Escolher casos pela documentação da biblioteca, sem tratar sua análise como validação completa de todos os dialetos SQL.

### 22. TOMLKit

[Repositório e guia](https://github.com/python-poetry/tomlkit) · [Versão 0.15.2 e fontes](https://pypi.org/project/tomlkit/0.15.2/)

Analisa e preserva a estrutura de documentos TOML. Tem utilitários de datas e escape, além da interface para o parser.

**Ambiente:** Python ≥ 3.9; sem dependências obrigatórias. Testes e arquivos de exemplo em `tests/` na distribuição.

**Funções para inspecionar:**

- `tomlkit/_utils.py::parse_rfc3339`
- `tomlkit/_utils.py::escape_string`
- `tomlkit/api.py::parse`

**Atenção:** os dois primeiros alvos pertencem a módulo interno; `escape_string` contém função auxiliar aninhada, e `parse` delega a uma classe. Conferir a interpretação da cobertura focal. Outra opção, `items.py::item`, exige cuidado adicional: há múltiplas declarações `overload` e um arquivo grande; não tratá-la como substituição automática.

### 23. Dictdiffer

[Repositório](https://github.com/inveniosoftware/dictdiffer) · [Documentação](https://dictdiffer.readthedocs.io/en/latest/) · [Versão 0.10.0 e fontes](https://pypi.org/project/dictdiffer/0.10.0/)

Calcula e aplica diferenças entre estruturas Python. Permite explorar listas, conjuntos, dicionários, tolerância numérica e reversão de alterações.

**Ambiente:** Python ≥ 3.7; sem dependências obrigatórias. Foram encontrados [testes no repositório](https://github.com/inveniosoftware/dictdiffer/tree/master/tests), ausentes da distribuição-fonte consultada.

**Funções para inspecionar:**

- `dictdiffer/__init__.py::diff`
- `dictdiffer/__init__.py::patch`
- `dictdiffer/__init__.py::swap`

**Atenção:** `diff` contém lógica em função aninhada, relevante para o recorte da cobertura focal. Os três alvos compartilham arquivo. A documentação consultada exibe uma identificação antiga de versão: confrontar detalhes com o código publicado. Verificar cópia versus mutação e consumo dos iteradores.

### 24. glom

[Repositório](https://github.com/mahmoud/glom) · [Documentação](https://glom.readthedocs.io/en/latest/) · [Versão 25.12.0 e fontes](https://pypi.org/project/glom/25.12.0/)

Transforma estruturas aninhadas por meio de especificações. Oferece contexto sobre caminhos, escopos, tipos e tratamento de erros.

**Ambiente:** metadados consultados sem `Requires-Python`; validar a versão do interpretador. Dependências `boltons`, `attrs` e `face`. Testes em `glom/test/` na distribuição.

**Funções para inspecionar:**

- `glom/core.py::glom`
- `glom/mutation.py::assign`
- `glom/mutation.py::delete`

**Atenção:** despacho dinâmico e especificações complexas dificultam a recuperação estática e a preparação de referências. `core.py` tem aproximadamente 90 mil caracteres brutos. `assign` e `delete` delegam parte do trabalho. Selecionar glom e boltons juntos introduziria uma relação direta de dependência entre projetos da amostra.

### 25. Django

[Repositório](https://github.com/django/django) · [Documentação](https://docs.djangoproject.com/) · [Versão 6.1.2 e fontes](https://pypi.org/project/Django/6.1.2/)

Framework web grande, com utilitários que podem ser avaliados separadamente. Permite investigar funções dentro de um repositório amplo sem selecionar uma aplicação web completa.

**Ambiente:** Python ≥ 3.12; dependências `asgiref`, `sqlparse` e, no Windows, `tzdata`. A distribuição inclui a suíte em `tests/`.

**Funções para inspecionar:**

- `django/utils/text.py::slugify`
- `django/utils/dateparse.py::parse_duration`
- `django/utils/http.py::url_has_allowed_host_and_scheme`

**Atenção:** os alvos propostos evitam ORM e servidor; ainda será necessário conferir imports e configuração no avaliador. A suíte completa usa infraestrutura própria e não equivale a uma referência pronta para ContextLab. Se a escolha ficar restrita a utilitários, as conclusões serão sobre esse recorte, não sobre Django inteiro.

### 26. Sphinx

[Repositório](https://github.com/sphinx-doc/sphinx) · [Documentação](https://www.sphinx-doc.org/) · [Versão 9.1.0 e fontes](https://pypi.org/project/Sphinx/9.1.0/)

Gerador de documentação com utilitários de docstrings e caminhos. Oferece um repositório amplo com alvos que não exigem construir um site inteiro.

**Ambiente:** Python ≥ 3.12; várias dependências, incluindo Docutils, Jinja2, Babel, Pygments e extensões `sphinxcontrib`. Testes em `tests/` na distribuição.

**Funções para inspecionar:**

- `sphinx/util/docstrings.py::prepare_docstring`
- `sphinx/util/docstrings.py::separate_metadata`
- `sphinx/util/osutil.py::relative_uri`

**Atenção:** congelar também as dependências e evitar extensões que busquem recursos externos. Os dois primeiros alvos compartilham arquivo e podem oferecer pouco contraste L/R. O custo maior está na preparação do pacote; não é necessário usar a compilação completa de documentação como tarefa experimental.

## O que mais pesa na escolha para este TCC

1. **Contraste real de contexto.** L já recebe o arquivo focal inteiro e os tipos necessários à assinatura. Uma função com muitos auxiliares no mesmo arquivo pode receber praticamente a mesma informação em L e R. Confirmar isso nos pacotes produzidos pelo ContextLab, incluindo dependências não resolvidas; não inferir apenas pelo número de imports.
2. **Arquivo focal e limite de entrada.** Os tamanhos acima são caracteres do fonte bruto, incluindo comentários e docstrings, não tokens. Medir o material efetivamente preparado. Se os componentes obrigatórios não couberem, escolher outro alvo ou revisar os limites antes do congelamento; não truncar L para acomodar uma escolha.
3. **Cobertura com significado.** Funções que apenas delegam a classes ou funções internas podem alcançar cobertura focal alta sem testar boa parte do comportamento. Funções auxiliares aninhadas também exigem atenção ao recorte implementado. Esse ponto afeta especialmente alguns alvos de dateutil, NetworkX, sqlparse, TOMLKit, Dictdiffer e glom.
4. **Diversidade sem redundância.** Comparar domínios e organização modular, incluindo funções autocontidas e funções com dependências locais externas ao arquivo. Markdown-it-py/Mistune, w3lib/furl e dateutil/isodate são alternativas do mesmo domínio; escolhê-las juntas exige uma justificativa.
5. **Reprodutibilidade.** Instalar em imagem fixa, guardar dependências e testar sem rede. Fixar localidade, fuso, relógio quando aplicável, estado global, arquivos temporários e bibliotecas opcionais. Ausência de dependências obrigatórias no PyPI não significa ausência de requisitos de construção e testes.
6. **Referências e documentação separadas.** Usar testes existentes para verificar o avaliador e construir referências reservadas, conforme o protocolo. Revisar doctests, exemplos com respostas e arquivos de dados; não presumir que remover a pasta `tests/` prepara todo o repositório.

## Projetos conhecidos e possível conhecimento prévio do modelo

**Ser conhecido não elimina um candidato, mas o possível contato do modelo com o código é uma ameaça à validade.** Esta pesquisa não permite afirmar quais desses projetos integraram o treinamento do modelo que será fixado. Tampouco poucos usuários, poucas estrelas ou uma versão recente demonstram ausência de exposição: uma versão nova pode conter funções antigas.

Riddell, Ni e Cohan encontraram sobreposição entre benchmarks de geração de código e corpora públicos, associada a melhor desempenho nos subconjuntos com soluções semelhantes vistas no treinamento. Isso fundamenta a preocupação, sem provar contaminação de um candidato ou do Codex nesta configuração. Fonte: [Quantifying Contamination in Evaluating Code Generation Capabilities of Language Models](https://arxiv.org/abs/2403.04811).

Renomear símbolos ou escolher código posterior a uma data também não é uma garantia. Cao, Zhang e Cheung observaram efeitos variados dessas contramedidas na avaliação de modelos de código. Além disso, renomear altera as pistas semânticas disponíveis para a tarefa. Fonte: [Concerned with Data Contamination? Assessing Countermeasures in Code Language Model](https://arxiv.org/abs/2403.16898).

**Encaminhamento recomendado:** registrar versão do modelo, commits, histórico dos alvos e justificativas; manter os mesmos alvos nas três estratégias; impedir acesso aos testes reservados durante a geração; discutir familiaridade prévia como limitação. O pareamento melhora a comparação, mas não elimina uma possível interação entre conhecimento prévio e contexto. Não se propõe ampliar as 108 gerações nem criar outra condição experimental nesta etapa.

## Como passar do catálogo à seleção final

1. A escolha para preparação foi definida: Fava, wger, python-dotenv e python-stdnum. Os demais candidatos permanecem como alternativas caso surjam impedimentos técnicos documentados.
2. Para cada projeto escolhido, conferir documentação, histórico e três ou mais funções possíveis. Os nomes das fichas servem para começar essa inspeção.
3. Validar tecnicamente instalação, referências, isolamento sem rede, preparação de L/R/A, tamanho do contexto e cobertura focal. Consultar o [guia de novos projetos do ContextLab](https://github.com/lsprdev/contextlab/blob/main/docs/NOVOS_PROJETOS.md).
4. Fechar a tabela de quatro projetos — duas bibliotecas e duas aplicações — e doze funções com commits, dependências, características e justificativas. A seleção não deve usar o desempenho observado do Codex como critério.
5. Fazer o piloto de geração com **outros alvos**, revisar com o orientador e congelar a configuração antes das 108 tentativas principais.

O acompanhamento da decisão permanece em [STATUS.md](../STATUS.md). Este catálogo registra opções e pendências de validação; não apresenta resultados experimentais.
