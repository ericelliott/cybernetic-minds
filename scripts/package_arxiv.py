#!/usr/bin/env python3
"""Compile a self-contained arXiv source archive in isolation."""
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
MANUSCRIPT = ROOT / "manuscript.tex"

def main():
    source = MANUSCRIPT.read_text(encoding="utf-8")
    figures = sorted(set(re.findall(r"\\OriginalFigure\{([0-9]+[a-z]?)\}", source)))
    if not figures:
        raise RuntimeError("No figure references found")
    inputs = [Path("manuscript.tex"), Path("references.tex")]
    for number in figures:
        inputs.extend(Path(f"build/figures/fig{number}.{ext}") for ext in ("pdf", "tex"))
    for path in inputs:
        if not (ROOT / path).is_file():
            raise FileNotFoundError(path)
    BUILD.mkdir(exist_ok=True)
    archive = BUILD / "arxiv-source.tar.gz"
    preview = BUILD / "arxiv-preview.pdf"
    archive.unlink(missing_ok=True)
    preview.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(prefix="arxiv-preflight-") as directory:
        stage = Path(directory)
        for path in inputs:
            target = stage / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, target)
        subprocess.run(["latexmk", "-xelatex", "-latexoption=-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", "manuscript.tex"], cwd=stage, check=True)
        log = stage / "manuscript.log"
        subprocess.run(["python3", str(ROOT / "scripts/validate_pdf.py"), str(stage / "manuscript.pdf"), str(log)], check=True)
        if re.search(r"(undefined citations|undefined references|Citation .* undefined|Reference .* undefined)", log.read_text(encoding="utf-8", errors="replace"), re.I):
            raise RuntimeError("Unresolved references in isolated build")
        with tarfile.open(archive, "w:gz") as tar:
            for path in inputs:
                tar.add(stage / path, arcname=path.as_posix())
        shutil.copy2(stage / "manuscript.pdf", preview)
    print(f"Source archive: {archive} ({archive.stat().st_size:,} bytes)")
    print(f"Preview: {preview}")

if __name__ == "__main__":
    main()
