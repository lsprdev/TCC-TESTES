# Substituição do wger pelo bump-my-version (20/11/2026)

## Decisão

O autor retirou o wger da amostra e escolheu uma aplicação de linha de comando
para o lugar dele. A amostra passa a ser Fava (aplicação web), bump-my-version
(aplicação de linha de comando), python-dotenv e python-stdnum (bibliotecas). A
matriz continua com 4 projetos × 3 funções × Codex × L/R/A × 3 repetições = 108
gerações.

## Motivos para retirar o wger

- `wger/__init__.py` importa `wger.celery_configuration`: importar qualquer módulo
  exige Celery e, provavelmente, Django configurado na imagem de avaliação.
- Só um dos três alvos (`IngredientData.sanity_checks`) tinha R diferente de L.
  Nos outros dois, os pacotes coincidiam
  ([ANALISE_2026-11-15.md](ANALISE_2026-11-15.md)).
- Das funções com dependências em outros arquivos, quase todas importam modelos
  Django e banco de dados, o que impedia trocar só os alvos.
- Com `wger/**/*.py`, a visão de A tinha 556 arquivos e 1,85 milhão de caracteres.

## Triagem das aplicações de linha de comando

**Método.** As distribuições-fonte foram baixadas do PyPI e conferidas com o SHA-256
publicado. A inspeção foi só estática: nada foi instalado nem executado.

**Candidatos examinados (14).**
- commitizen 4.19.4
- td-watson 2.1.0
- bump-my-version 1.8.1
- pelican 4.12.0
- mkdocs 1.6.1
- httpie 3.2.4
- isort 9.0.2
- cookiecutter 2.7.1
- khal 0.14.1
- todoman 4.7.0
- beancount 3.2.3
- csvkit 2.2.0
- pre-commit 4.7.0
- thefuck 3.32

**Critérios.**
- Funções com regras próprias.
- Dependências diretas em outros arquivos do projeto, para que R difira de L.
- Execução sem rede, sem Git, sem relógio e sem leitura de arquivos.
- Arquivo focal compatível com o limite de 30.000 caracteres.

**Motivos dos descartes.**
- **commitizen:** os alvos interessantes chamam métodos da própria classe. Fica como
  reserva.
- **td-watson:** sem versão desde 2022, e a lógica está concentrada em
  `Watson.report`.
- **isort:** a configuração (`settings.py`) tem 35 mil caracteres.
- **pre-commit, cookiecutter e httpie:** os alvos dependem de subprocessos,
  prompts ou rede.
- **khal:** as funções de datas só dependem de exceções de outros arquivos.
- **mkdocs e pelican:** os alvos dependem de leitura de arquivos e de plugins.

## bump-my-version 1.8.1

| Item | Valor |
|---|---|
| Repositório | <https://github.com/callowayproject/bump-my-version> |
| Tag 1.8.1 | commit `22dbc5c88dba0ce5552078b48278d96467264b6d`, de 01/11/2026 |
| Distribuição-fonte | `bump_my_version-1.8.1.tar.gz`, SHA-256 `6457f2a1b964df60ff7d532e61d41422f19dbf936c9752bdff25d79f63768069` |
| Licença | MIT |
| Python | ≥ 3.10; cabe na imagem com Python 3.12 |
| Dependências de execução | pydantic, pydantic-settings, questionary, rich-click, rich, tomlkit, wcmatch, httpx2, click |

`bumpversion/scm/models.py` da distribuição é idêntico ao arquivo da tag no GitHub.

### Medição com o ContextLab

Medido com `build_context` sobre a distribuição, com
`include = ["bumpversion/**/*.py"]` e limite de 30.000 caracteres:

| Alvo | L | R | O que R acrescenta |
|---|---:|---:|---|
| `VersionConfig.parse` | 7.417 | 9.256 | `parse_version` (serialization.py) e `BumpVersionError` |
| `serialize` | 8.499 | 8.954 | `labels_for_format` (utils.py) e `FormattingError` |
| `SCMConfig.get_version_from_tag` | 10.000 | 10.547 | `extract_regex_flags` (utils.py) |

**R diferente de L.** Os três alvos têm R diferente de L. A amostra passa de 8 para
10 dos 12 alvos nessa condição: Fava 3, bump-my-version 3, python-dotenv 1 e
python-stdnum 3.

**Alvos descartados na medição.** `Version.bump`, `VersionComponent.bump`,
`NumericFunction.bump` e `labels_for_format` têm R igual a L, porque as
dependências passam por `self.atributo` ou ficam no próprio arquivo.
`CalVerFunction.bump` depende do relógio.

**Tamanho da visão de A.** Com esse `include`, a visão de A tem 40 arquivos e
190 mil caracteres. O manifesto principal deve restringir `include` aos pacotes
pertinentes, como já previsto para os demais projetos.

## O que foi atualizado

- **TCC:**
  - Metodologia: tabela de dimensões, composição da amostra, Tabela de projetos,
    Tabela de funções, conexões de R e preparação.
  - Planejamento: domínios e limite de generalização.
  - Experimentos: subseção do projeto e exemplo de defeito controlado.
  - Bibliografia: `wger2026` substituída por `bumpMyVersion2026`.
- **Documentação:**
  - [PLANO_AVALIACAO_FUNCOES.md](PLANO_AVALIACAO_FUNCOES.md): fichas BMV-01 a BMV-03.
  - [STATUS.md](STATUS.md).
  - READMEs e `contextlab/docs/USO_POR_MANIFESTO.md`.
- **Registros datados mantidos como estavam:**
  - `docs/historico/`
  - `ANALISE_2026-11-15.md`
  - `contextlab/docs/VERIFICACAO.md`
