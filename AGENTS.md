# Repository Guidelines

## Project Structure & Module Organization

- `TCC-IFC.tex` assembles the thesis; edit chapters in `texto/capitulos/`, with the abstract and thesis metadata elsewhere in `texto/`.
- `bibliografia/referencias.bib` holds citations. `docs/STATUS.md` tracks current status, decisions, and next steps; concluded stages live in `docs/historico/`.
- `contextlab/src/contextlab/` contains the experiment CLI, context preparation, adapters, and evaluation. Tests live in `contextlab/tests/`; internal fixture projects and manifests live in `contextlab/tests/fixtures/`.
- `projects/cambio/` is the current teaching application, with its own `contextlab.json`. `projects/orcamentos/` is the second teaching application (FastAPI and SQLite). `vendor/` holds bundled LaTeX dependencies.
- PDFs belong in `pdf/`, build intermediates in `.build/`, and new experiment outputs in `projects/*/runs/`. Historical outputs remain in `contextlab/runs/`; generated directories are ignored.

## Build, Test, and Development Commands

From the repository root:

- `make pdf`: compile with latexmk and export `pdf/TCC-IFC.pdf`.
- `make clean`: remove LaTeX auxiliaries while retaining the exported PDF.

A TeX installation with pdfLaTeX, BibTeX, required packages, and Portuguese hyphenation is necessary. Use `make pdf` so `latexmkrc` configures dependency paths.

For ContextLab, use Python 3.11+:

```bash
cd contextlab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m pytest -q
python -m contextlab --help
python -m contextlab cambio plan
```

The last command inspects the currency demonstration plan without calling models. The named-project interface supports demo/pilot; use the manifest interface for the four-project main experiment.

## Coding Style & Naming Conventions

Use four-space Python indentation, `snake_case` functions/modules, and `PascalCase` classes. Follow neighboring type annotations and naming. No formatter or linter is configured. Preserve Portuguese thesis prose, established terminology, citation keys, and LaTeX root comments. Use tabs for Makefile recipes.

## Testing Guidelines

ContextLab uses pytest 8.4.2 and coverage 7.10.7; no minimum coverage threshold is configured. Name tests `test_*.py` and functions `test_*`. Add behavioral regression tests for code fixes, using temporary directories and fixtures. Run the ContextLab suite for code changes; compile thesis changes and inspect affected pages and citation warnings.

## Commit & Pull Request Guidelines

Use Portuguese action-oriented subjects, e.g. `Ajusta protocolo do TCC para 108 gerações com Codex`. PRs should describe changes and validation. Commit and push require explicit user requests for each action; past requests do not authorize later commits or pushes.

## Research Integrity & Configuration

Consult `docs/STATUS.md` before changing methodology. The thesis and ContextLab require 4 projects × 3 functions × Codex only × L/R/A × 3 repetitions = 108 generations. Keep the model/configuration fixed; other agents belong to future work. Main runs randomize function/repetition blocks and strategies within blocks. Verify cited sources, distinguish fixture demonstrations from experimental evidence, and preserve frozen manifests and collected results. Keep credentials and generated outputs out of Git.
