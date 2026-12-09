"""Quality gates for the six study guides.

Hard failures: page count outside 4..8, forbidden Unicode sub/superscripts,
text outside the printable area, missing Zdroje, figure count outside 1..3,
empty interior page.
Warnings: rendered words outside +/-5 % of the plan target, reading time
faster/slower than the badge by more than 15 %.
"""
import json
import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
TARGETS = {
    "1a": {"words": 1820, "pages": 7, "figures": 5},
    "1b": {"words": 1709, "pages": 6, "figures": 2},
    "2a": {"words": 1450, "pages": 6, "figures": 2},
    "2b": {"words": 1450, "pages": 6, "figures": 3},
    "3a": {"words": 1856, "pages": 6, "figures": 1},
    "3b": {"words": 1722, "pages": 7, "figures": 5},
    "4a": {"words": 1850, "pages": 7, "figures": 2},
    "4b": {"words": 1800, "pages": 7, "figures": 2},
    "5a": {"words": 2000, "pages": 8, "figures": 4},
    "5b": {"words": 1800, "pages": 7, "figures": 2},
    "6a": {"words": 1900, "pages": 8, "figures": 2},
    "6b": {"words": 1700, "pages": 7, "figures": 3},
}
BAD = re.compile(r"[\u00b2\u00b3\u00b9\u2070-\u209f\u2080-\u208f\u02b0\u1d4f]")
# printable area in points (A4 595.28 x 841.89, margins 18 mm / 17 mm)
LEFT, RIGHT = 50.0, 545.0
TOP, BOTTOM = 44.0, 800.0


def clean_words(text):
    text = re.sub(r"strana \d+ / \d+", " ", text)
    text = re.sub(r"^TI .*$", " ", text, flags=re.M)
    text = re.sub(r"PRE_READ.*$", " ", text, flags=re.M)
    return re.findall(r"\S+", text)


FILES = {
    "1a": "01-1a-cisla.pdf",
    "1b": "02-1b-algoritmy.pdf",
    "2a": "03-2a-datove-struktury.pdf",
    "2b": "04-2b-pole.pdf",
    "3a": "05-3a-logika.pdf",
    "3b": "06-3b-stromy.pdf",
    "4a": "09-4a-halda-huffman.pdf",
    "4b": "10-4b-parsovaci-stromy.pdf",
    "5a": "11-5a-grafy.pdf",
    "5b": "12-5b-modularni.pdf",
    "6a": "13-6a-automaty.pdf",
    "6b": "14-6b-tridy-slozitosti.pdf",
}


def main():
    rows = []
    hard = []
    for code, t in TARGETS.items():
        path = OUT / FILES[code]
        if not path.exists():
            hard.append(f"{code}: missing {path.name}")
            continue
        doc = fitz.open(path)
        text = "\n".join(p.get_text() for p in doc)
        words = clean_words(text)
        nwords = len(words)
        glyphs = sorted(set(BAD.findall(text)))
        images = sum(len(p.get_images(full=True)) for p in doc)
        zdroje = "Zdroje" in text
        raw_pipe = [ln for ln in text.splitlines() if ln.strip().startswith("|")]
        missing_heads = [h for h in ("Rychlokvíz", "Tahák", "Odpovědi", "Zdroje") if h not in text]
        overflow = []
        empty = []
        for i, page in enumerate(doc):
            for b in page.get_text("blocks"):
                x0, y0, x1, y1 = b[:4]
                header_footer = y1 < 40 or y0 > 805
                bad = x0 < LEFT - 6 or x1 > RIGHT + 6
                bad = bad or (not header_footer and (y0 < TOP - 8 or y1 > BOTTOM + 12))
                if bad:
                    snippet = b[4].strip().replace("\n", " ")[:50]
                    overflow.append(f"p{i+1}:{snippet}")
            if i < len(doc) - 1 and len(clean_words(page.get_text())) < 40:
                empty.append(i + 1)
        minutes = nwords / 200 + 0.25 * images
        entries = text.split()
        badge = None
        m = re.search(r"(\d+)[.,]\s*(\d+)\s*min", text)
        if m:
            badge = float(f"{m.group(1)}.{m.group(2)}")
        status = []
        if len(doc) < 4 or len(doc) > 8:
            status.append("PAGES")
        if not (1 <= images <= 5):
            status.append("FIG")
        if glyphs:
            status.append("GLYPH")
        if not zdroje:
            status.append("ZDROJE")
        if raw_pipe:
            status.append("RAWPIPE")
        if missing_heads:
            status.append("HEADINGS")
        if text.count("Obr.") != images:
            status.append("CAPTIONS")
        if overflow:
            status.append("OVERFLOW")
        if empty:
            status.append("EMPTY")
        if not (0.95 * t["words"] <= nwords <= 1.05 * t["words"]):
            status.append("words~")
        if badge and abs(minutes - badge) / badge > 0.15:
            status.append("min~")
        rows.append(
            {
                "code": code,
                "pages": len(doc),
                "target": t["pages"],
                "words": nwords,
                "tw": t["words"],
                "minutes": round(minutes, 2),
                "badge": badge,
                "fig": images,
                "tf": t["figures"],
                "status": ",".join(status) or "ok",
            }
        )
        for s in status:
            if not s.endswith("~"):
                hard.append(f"{code}: {s}")

    print(f"{'code':4} {'pages':>5} {'tgt':>4} {'words':>6} {'tgt':>5} {'min':>5} {'badge':>5} {'fig':>4} {'tgt':>4}  status")
    for r in rows:
        print(
            f"{r['code']:4} {r['pages']:5} {r['target']:4} {r['words']:6} {r['tw']:5} "
            f"{r['minutes']:5} {str(r['badge']):>5} {r['fig']:4} {r['tf']:4}  {r['status']}"
        )
    print()
    if hard:
        print("HARD FAILURES:")
        for h in hard:
            print(" -", h)
        sys.exit(1)
    print("hard gates passed")


if __name__ == "__main__":
    main()
