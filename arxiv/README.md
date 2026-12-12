# arXiv preflight

- Primary category proposal: cs.AI; cross-list cs.MA if appropriate.
- Select XeLaTeX, TeX Live 2025. The selected font filenames are listed in https://info.arxiv.org/help/faq/font-info-tl2025.html.
- Run make arxiv locally; upload build/arxiv-source.tar.gz only after the checks below pass. Compare the arXiv-generated PDF to build/arxiv-preview.pdf. No Python, Chromium, network or shell escape should be needed on arXiv.
- Review the consolidated bibliography against publisher metadata, complete abbreviated entries, remove duplicate works and confirm each source supports its claim. The initial index derives from the manuscript's existing hyperlinks, not independently verified metadata.
- Recover and publish the original HiddenBench analysis files in research/hiddenbench/coverage and research/hiddenbench/vote-information. Verify input hashes, rerun both pipelines, compare archived tables, and update the data/code availability section. See research/hiddenbench/README.md.
- Independently verify mathematical proofs, assumptions, and empirical claims. No new experiments are asserted by this packaging change.
- Author: approve AI-use disclosure, confirm author information and endorsement, select distribution license, enter title/abstract and categories.
- Do not submit a draft with outstanding scientific or bibliographic checks.

Official documentation: https://info.arxiv.org/help/submit_tex.html and https://info.arxiv.org/help/faq/texlive.html.
