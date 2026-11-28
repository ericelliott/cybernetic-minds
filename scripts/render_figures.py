#!/usr/bin/env python3
"""Render original editable HTML/SVG figure panels as vector PDFs for LaTeX."""
import os
import shutil
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'build' / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
CSS = '''@page { size: 6.8in 8.45in; margin: 0; }
html { color-scheme: light !important; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body { margin: 0 !important; background: white !important; color: #17232d !important; }
svg { max-width: 100% !important; height: auto !important; display: block !important; break-inside: avoid; }
svg text { font-family: "Noto Sans", "DejaVu Sans", sans-serif; }
h2, h3, .label { break-after: avoid; break-inside: avoid; }
.eq, .formula, .legend { break-inside: avoid; }
p, .desc { orphans: 2; widows: 2; }
'''

with sync_playwright() as pw:
    executable = os.environ.get('CHROMIUM') or shutil.which('chromium') or shutil.which('chromium-browser')
    browser = pw.chromium.launch(executable_path=executable, headless=True,
                                 args=['--no-sandbox', '--disable-dev-shm-usage'])
    for source in sorted((ROOT / 'figures').glob('fig*.html')):
        page = browser.new_page(viewport={'width': 652, 'height': 811}, color_scheme='light')
        page.set_content(source.read_text(encoding='utf-8'), wait_until='load')
        page.add_style_tag(content=CSS)
        page.emulate_media(media='print')
        page.evaluate('document.fonts.ready')
        width = page.evaluate('document.documentElement.scrollWidth')
        if width > 654:
            raise RuntimeError(f'{source.name}: content overflows page ({width}px)')
        temp = OUT / (source.stem + '.uncropped.pdf')
        pdf = OUT / (source.stem + '.pdf')
        page.pdf(path=str(temp), prefer_css_page_size=True, print_background=True)
        page.close()
        subprocess.run(['pdfcrop', '--margins', '5', str(temp), str(pdf)], check=True,
                       stdout=subprocess.DEVNULL)
        temp.unlink()
        with fitz.open(pdf) as doc:
            if not len(doc):
                raise RuntimeError(f'{source.name}: no rendered pages')
            snippets = []
            for i, pg in enumerate(doc, 1):
                if not pg.get_text().strip() and not pg.get_drawings() and not pg.get_images():
                    raise RuntimeError(f'{source.name}: blank page {i}')
                snippets.append(r'\par\noindent\begin{center}' + '\n' +
                                rf'\includegraphics[width=\linewidth,height=.86\textheight,keepaspectratio,page={i}]{{build/figures/{source.stem}.pdf}}' + '\n' +
                                r'\end{center}\par')
            (OUT / (source.stem + '.tex')).write_text('\n'.join(snippets) + '\n', encoding='utf-8')
            print(f'{source.name}: {len(doc)} panel page(s)')
    browser.close()
