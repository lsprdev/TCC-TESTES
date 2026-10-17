LATEXMK := $(shell command -v latexmk 2>/dev/null)
ifeq ($(LATEXMK),)
LATEXMK = perl vendor/texmf/scripts/latexmk/latexmk.pl
endif

BUILD_DIR := .build/latex
PDF_DIR := pdf

.PHONY: pdf clean
pdf:
	mkdir -p "$(BUILD_DIR)" "$(PDF_DIR)"
	$(LATEXMK) -pdf -synctex=1 -interaction=nonstopmode -halt-on-error -outdir="$(BUILD_DIR)" TCC-IFC.tex
	cp "$(BUILD_DIR)/TCC-IFC.pdf" "$(PDF_DIR)/TCC-IFC.pdf"

clean:
	$(LATEXMK) -c -outdir="$(BUILD_DIR)" TCC-IFC.tex
