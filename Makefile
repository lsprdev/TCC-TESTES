LATEXMK := $(shell command -v latexmk 2>/dev/null)
ifeq ($(LATEXMK),)
LATEXMK = perl .texmf/scripts/latexmk/latexmk.pl
endif

export TEXINPUTS := $(CURDIR)/.texmf/tex//:$(TEXINPUTS)

.PHONY: pdf clean
pdf:
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error TCC-IFC.tex

clean:
	$(LATEXMK) -c TCC-IFC.tex
