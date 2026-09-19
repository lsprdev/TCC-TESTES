# Verificação técnica em 13/09/2026

Modelo LaTeX consultado pelo plugin GitHub: lsprdev/TCC, commit a650f2b8d52b4a55d77c787814eca3f455f595c4. Classe abntex2 12pt, oneside, a4paper, brazil; Latin Modern; abntex2cite autor-data; capítulos modulares. Gabriel Lopes Pereira, IFC Campus Araquari, Sistemas de Informação, orientador Prof. Dr. Fabio Longo de Moura e coorientador Prof. Dr. Paulo Cesar Fernandes de Oliveira constam do arquivo definicoes.tex. Nomes preservados como dados do projeto anterior, continuidade não verificada.

Django: SHA 2b30f6255b5ef84afbd827993643d52ef2c0963a. Inspecionados pyproject.toml (Python>=3.12), LICENSE (BSD3), django/utils/text.py, dateparse.py, html.py, encoding.py. Funções candidatas: slugify, get_valid_filename, normalize_newlines, smart_split; parse_date, parse_time, parse_datetime, parse_duration; conditional_escape, strip_tags, force_str, iri_to_uri. Presença verificada, elegibilidade experimental não confirmada.

Sphinx: SHA e44a40eb2f810558ccd9da1425421270ccb81351. Inspecionados pyproject.toml (Python>=3.12), LICENSE.rst (BSD2 default, exceções internas), sphinx/util/matching.py, docstrings.py, _uri.py, typing.py. Funções candidatas: _translate_pattern, compile_matchers, patmatch, patfilter; separate_metadata, prepare_docstring, prepare_commentdoc; encode_uri, is_url; get_type_hints, restify, stringify_annotation. Presença verificada, elegibilidade experimental não confirmada. Não contar arquivos ou LOC sem checkout completo.

Codex documentação oficial aberta: https://learn.chatgpt.com/docs/non-interactive-mode (redireciona de developers.openai.com/codex/noninteractive). Suporta codex exec, --json JSONL e métricas usage. Sandbox workspace-write limita escrita mas não prova embargo de leitura. Documento usado somente para base de integração; isolação externa será validada no piloto.

Claude Code documentação oficial aberta: https://code.claude.com/docs/en/headless. claude -p e --output-format json / stream-json (este com --verbose) suportados. Uso de allowedTools pré-aprova ferramentas e não substitui fronteira de isolamento externa. Não fixar IDs de modelo/comandos completos de segurança ainda não testados.

coverage.py https://coverage.readthedocs.io/en/latest/branch.html, mutmut https://mutmut.readthedocs.io/en/latest/ abertos. Cobertura de ramos distinta de linhas; mutação dependerá de inventário fixo, não seleção adaptativa à suíte gerada. Ferramentas/documentos não são prova de experimento executado.
