"""Render every guide page to PNG for visual inspection."""
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
RENDER = ROOT / "render"

for pdf in sorted(OUT.glob("*.pdf")):
    if pdf.name == "test.pdf":
        continue
    doc = fitz.open(pdf)
    for i, page in enumerate(doc):
        target = RENDER / f"{pdf.stem}-{i + 1:02d}.png"
        target.parent.mkdir(exist_ok=True)
        page.get_pixmap(dpi=110).save(target)
    print(f"{pdf.name}: {len(doc)} pages")
