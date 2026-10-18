# Repository Guidelines

## Project Structure & Module Organization

- `TCC-IFC.tex` assembles the thesis; edit chapters in `texto/capitulos/`, with front matter and appendices elsewhere in `texto/`.
- `bibliografia/referencias.bib` holds citations. `docs/` tracks decisions, status, and historical reviews.
- `contextlab/src/contextlab/` contains the Python experiment CLI, context preparation, adapters, and evaluation. Tests live in `contextlab/tests/`; fixture projects and manifests live in `contextlab/examples/`.
- `exemplos/loja/` provides a separate teaching demonstration. `vendor/` contains bundled LaTeX dependencies and licenses.
- Generated PDFs belong in `pdf/`, build intermediates in `.build/`, and experiment outputs in `contextlab/runs/`; these directories are ignored.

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
python -m contextlab plan examples/demo.json
```

The last command inspects the fixture demonstration plan without calling models.

## Coding Style & Naming Conventions

Use four-space Python indentation, `snake_case` functions/modules, and `PascalCase` classes. Follow neighboring type annotations and naming. No formatter or linter is configured. Preserve Portuguese thesis prose, established terminology, citation keys, and LaTeX root comments. Use tabs for Makefile recipes.

## Testing Guidelines

ContextLab uses pytest 8.4.2 and coverage 7.10.7; no minimum coverage threshold is configured. Name tests `test_*.py` and functions `test_*`. Add behavioral regression tests for code fixes, using temporary directories and fixtures. Run the ContextLab suite for code changes; compile thesis changes and inspect affected pages and citation warnings.

## Commit & Pull Request Guidelines

Use Portuguese action-oriented subjects, following history: `Organiza texto, bibliografia e dependências LaTeX em pastas`. Keep commits focused. PR descriptions should explain the change, relevant validation, and related issues when applicable; attach page comparisons for layout changes.

## Research Integrity & Configuration

Consult `docs/STATUS.md` before changing methodology. The thesis and ContextLab require 4 projects × 3 functions × Codex only × L/R/A × 3 repetitions = 108 generations. Keep the model/configuration fixed; other agents belong to future work. Main runs randomize function/repetition blocks and strategies within blocks. Verify cited sources, distinguish fixture demonstrations from experimental evidence, and preserve frozen manifests and collected results. Keep credentials and generated outputs out of Git.
