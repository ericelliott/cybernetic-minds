# On Cybernetic Minds

**A Theory of Distributed Intelligence and Cooperative Alignment**

Eric Elliott

This is a research manuscript in active development. `manuscript.tex` is the canonical editable text; `figures/` contains the original editable diagram and equation-panel assets. Do not maintain a parallel Markdown or HTML manuscript. The PDF is a generated artifact.

## Build

Install LuaLaTeX, latexmk, pdfcrop, Ghostscript, and the Noto Serif, Noto Sans and DejaVu fonts. On Debian/Ubuntu:

```sh
sudo apt-get install texlive-luatex texlive-latex-extra texlive-fonts-recommended texlive-extra-utils latexmk ghostscript fonts-noto-core fonts-dejavu
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps chromium
make pdf
```

The build renders the original figure panels to vector PDF and compiles the LaTeX directly. Output: `build/manuscript.pdf`. To edit an equation or passage, edit `manuscript.tex`; to edit a figure, edit its HTML/SVG source.

## Provenance

Initial migration from research manuscript v0.29 (27 November 2026, live page revision 54), with the author-approved new title. Version and migration data are kept in Git and `audit/migration-v0.29.json`, not in the paper text. The manuscript's embedded reference links are retained as hyperlinks. The original figures are retained byte-for-byte. The initial migration does not assert that the manuscript's scientific claims or references have been independently validated.
