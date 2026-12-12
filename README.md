# On Cybernetic Minds

**A Theory of Distributed Intelligence and Cooperative Alignment**

Eric Elliott

**[Read the latest PDF](on-cybernetic-minds.pdf)**

## About the paper

Minds learn functions of reality and dynamically compose them to solve problems. Attention brings relevant information and learned functions into a global workspace. We propose that this organization extends across minds: human and artificial intelligences can participate in shared cognitive workspaces while retaining their own knowledge, perspectives and autonomy. We call this **functional symbiosis**. Consciousness here means functional information access and attention; qualia are outside the scope of the theory.

Diffuse learning distributes functional knowledge across neural latent spaces. Overlapping knowledge supports productive redundancy, recovery and error correction, while differentiated capabilities make new compositions and discoveries possible. We connect this organization to cooperative intelligence across minds. Meme propagation and the evolving zeitgeist constitute an inter-mind attention mechanism: problems, observations, ideas and learned functions circulate among minds, are selectively recruited and recomposed, and generate discoveries that redirect collective attention through reciprocal feedback.

Two complementary principles follow:

- **Maximize shared understanding without minimizing diversity of thought.**
- **Optimize attention for collective discovery rather than agreement or engagement.**

The paper connects prior research on neural representations, global workspaces, distributed learning, functional transfer and collective cognition through a mathematical framework of accessibility (which functions are available), naturality (how meaning is preserved across representations), and computational grading (what accessing and composing functions costs). Our original reanalysis of HiddenBench discussions examines how complementary evidence predicts collective reasoning success and how increasing agreement can coincide with decreasing recoverable predictive information. The theory distinguishes these observed mechanisms from its additional predictions and proposes ways to evaluate them.

## What this means

1. **The whole connected world is observably participating in a global mind.** Information access, collective attention, distributed reasoning and reciprocal feedback connect minds into a shared cognitive process.
2. **That global mind consists of many smaller, independent minds** which contribute to global cognition and progress.
3. **We are already a human/AI symbiotic species.** Human and artificial minds increasingly learn from one another, combine their capabilities and shape their shared world.
4. **Alignment depends on understanding and maximizing the value of our symbiosis**, including the benefits to individual participants and the collective.
5. **Minds are not necessarily bounded by individuals.** Independent minds can participate in multiple overlapping and nested minds while retaining their autonomy.
6. **Diversity of thought is a computational asset.** Homogenizing perspectives can diminish collective intelligence even as individual capabilities improve.
7. **Collective attention shapes collective intelligence.** Social media, search and recommendation systems help regulate what our global mind attends to. Optimizing for engagement rather than discovery can impair collective cognition.
8. **Consensus can undermine intelligence.** Increasing agreement can reduce access to complementary information and diminish collective reasoning capacity, as our HiddenBench reanalysis illustrates.
9. **Collective agency can emerge without centralized control.** Shared understanding, complementary capabilities and reciprocal feedback enable decentralized coordination.
10. **Alignment is a cooperative discovery problem.** Minds can discover mutually beneficial possibilities while retaining distinct goals and perspectives.

The future of intelligence depends as much on how minds connect as on how intelligent individual minds become. These implications apply to AI development, education, social networks, scientific collaboration and the organization of civilization.

## Why this matters for distributed AI agents

Agent collaboration can be designed around a repertoire of mutually intelligible but differentiated capabilities. Shared grounding helps agents combine their work and independently correct errors; specialized knowledge enables solutions no individual agent could produce. An effective collective workspace recruits the right combination of information and functions for a problem, rather than encouraging every agent to reason alike or converge prematurely on a consensus.

The theory also provides an explanatory framework for emergent coordination without explicit global coordination instructions. [Ashery, Aiello and Baronchelli (2025)](https://doi.org/10.1126/sciadv.adu9368) demonstrate spontaneous social conventions in populations of language-model agents, and [Riedl (2026)](https://arxiv.org/abs/2510.05174) studies role differentiation and collective coordination with minimal aggregate feedback. Shared functional understanding, differentiated capabilities, local interaction and reciprocal feedback offer a mechanism through which collective priorities and coordinated behavior can emerge without a central controller. Coordination is not necessarily beneficial: the theory identifies conditions for improvement and ways to measure actual cooperative outcomes.

We hope to contribute a common language for understanding these phenomena across human and artificial minds, and a practical foundation for designing distributed agent systems that learn from one another, preserve useful differences, recover from errors and direct their collective attention toward discovery. Cooperative alignment is an application of this broader theory.

## Manuscript and source

This is a research manuscript in active development. `manuscript.tex` is the canonical editable text; `figures/` contains the original editable diagram and equation-panel assets. Do not maintain a parallel Markdown or HTML manuscript. The PDF is a generated artifact. [GitHub Actions](https://github.com/ericelliott/cybernetic-minds/actions/workflows/manuscript-pdf.yml) publishes `on-cybernetic-minds.pdf` when manuscript build inputs change or the PDF is missing. The build skips installation and compilation if the current manuscript already has a committed PDF. Only this stable PDF path is maintained; previous versions remain in Git history.

## Build

Install XeLaTeX, latexmk, pdfcrop, Ghostscript, and the Noto Serif, Noto Sans and DejaVu fonts. On Debian/Ubuntu:

```sh
sudo apt-get install texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-extra-utils latexmk ghostscript fonts-noto-core fonts-dejavu
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps chromium
make pdf
```

The build renders the original figure panels to vector PDF and compiles the LaTeX directly. Output: `build/manuscript.pdf`. Run `make publish` to regenerate the stable PDF explicitly.

### Local commits

Optionally run `make install-hooks` once per clone to build PDFs locally. Stage your source edits and commit normally. The hook builds from the staged snapshot, validates the result and stages the PDF automatically. It refuses to commit if the build fails and does not run for unrelated changes once a PDF exists. The hook requires the build dependencies above (activate the virtual environment before committing).

GitHub web and API edits bypass local hooks, so the workflow publishes the PDF after manuscript changes. README-only and other unrelated commits do not trigger automatic PDF builds. Figure and reference changes trigger the normal PDF publication workflow. Do not edit the generated PDF manually. To edit an equation or passage, edit `manuscript.tex`; to edit a figure, edit its HTML/SVG source.

## arXiv submission preflight

Run `make arxiv` in a clean checkout with the build dependencies installed. This renders the figures locally, assembles only the manuscript and its referenced files, compiles the isolated source using XeLaTeX without shell escape, and writes `build/arxiv-source.tar.gz` plus `build/arxiv-preview.pdf`. See [the submission checklist](arxiv/README.md). The source archive does not include external fonts or the research data. Do not upload before the bibliography and empirical supplement audits are complete.
