.PHONY: all figures pdf clean
all: pdf
figures:
	python3 scripts/render_figures.py
pdf: figures
	latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=build manuscript.tex
clean:
	rm -rf build
