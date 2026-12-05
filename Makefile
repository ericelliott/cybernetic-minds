.PHONY: all figures pdf publish install-hooks clean arxiv
all: pdf
figures:
	python3 scripts/render_figures.py
pdf: figures
	latexmk -xelatex -latexoption=-no-shell-escape -interaction=nonstopmode -halt-on-error -outdir=build manuscript.tex
	python3 scripts/validate_pdf.py build/manuscript.pdf build/manuscript.log
publish: pdf
	cp build/manuscript.pdf on-cybernetic-minds.pdf
install-hooks:
	git config --local core.hooksPath .githooks
arxiv: figures
	python3 scripts/package_arxiv.py
clean:
	rm -rf build
