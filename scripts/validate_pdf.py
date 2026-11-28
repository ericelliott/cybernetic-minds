#!/usr/bin/env python3
"""Validate a compiled manuscript before it can be published."""
import re
import sys
from pathlib import Path

import fitz

pdf_path, log_path = map(Path, sys.argv[1:3])
log = log_path.read_text(encoding="utf-8", errors="replace")
if re.search(r"Missing character:|Overfull \\[hv]box", log):
    raise SystemExit("Typesetting errors detected. See " + str(log_path))

with fitz.open(pdf_path) as document:
    if len(document) == 0 or "On Cybernetic Minds" not in document[0].get_text():
        raise SystemExit("Invalid manuscript PDF.")
    print(f"Validated manuscript PDF: {len(document)} pages.")
