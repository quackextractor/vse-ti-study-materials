"""Mechanical checks for the calculator PDF and merged theory PDF."""
from pathlib import Path
import sys

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
import calc_data as D

OUT = ROOT / "work" / "out"
BAD = set("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿˣ")


def glyphs(doc):
    text = "".join(p.get_text() for p in doc)
    return {c: text.count(c) for c in BAD if c in text}


def check_calc():
    doc = pymupdf.open(OUT / "07-kalkulacka-cviceni.pdf")
    problems = []
    toc = doc.get_toc()
    if len(toc) < 33:
        problems.append(f"TOC has only {len(toc)} entries")
    # links may span several TOC pages
    first_body = next(page for level, title, page in toc
                      if title == "Příklady a cvičení") - 1
    links = [l for i in range(1, first_body) for l in doc[i].get_links()
             if l.get("kind") == pymupdf.LINK_GOTO]
    if len(links) < 33:
        problems.append(f"TOC pages have {len(links)} goto links")
    targets = {l.get("page") for l in links if l.get("page") is not None}
    missing = [(t, pg) for t, pg in [(x[1], x[2]) for x in toc] if pg - 1 not in targets]
    if missing:
        problems.append(f"{len(missing)} TOC entries without a link, e.g. {missing[:3]}")
    if len(links) == len(toc):
        wrong = [(toc[i][1], toc[i][2], links[i].get("page", -1) + 1)
                 for i in range(len(toc)) if links[i].get("page", -2) + 1 != toc[i][2]]
        if wrong:
            problems.append(f"{len(wrong)} TOC links point elsewhere, e.g. {wrong[:3]}")
    # unique screen xref per case page
    import re
    case_pages = [i for i in range(doc.page_count)
                  if "Zadání:" in doc[i].get_text()]
    seen = {}
    for i in case_pages:
        imgs = doc[i].get_images(full=True)
        # two images per page: photo + screen; screen is the second/last
        if len(imgs) < 2:
            problems.append(f"page {i+1}: expected photo+screen, got {len(imgs)} images")
            continue
        screens = [x[0] for x in imgs
                   if doc.extract_image(x[0])["height"] < 400]
        if not screens:
            problems.append(f"page {i+1}: no screen image")
            continue
        xref = screens[0]
        if xref in seen:
            problems.append(f"page {i+1}: screen xref {xref} already used on page {seen[xref]}")
        seen[xref] = i + 1
    if len(seen) != 23:
        problems.append(f"expected 23 case pages, found {len(seen)}")
    bad = glyphs(doc)
    if bad:
        problems.append(f"forbidden glyphs: {bad}")
    practice = sum("Zkus sám" in doc[i].get_text() for i in range(doc.page_count))
    if practice != len(D.PRACTICE):
        problems.append(f"expected {len(D.PRACTICE)} practice blocks, found {practice}")
    return doc.page_count, len(toc), len(links), len(seen), bad, problems


def check_merged():
    doc = pymupdf.open(OUT / "08-teorie-vse.pdf")
    problems = []
    text = "".join(doc[i].get_text() for i in range(doc.page_count))
    # TOC pages: every page before the first guide (guides carry "PDF s." from page 3)
    toc_pages = 0
    for i in range(doc.page_count):
        if "Obsah s odkazy" in doc[i].get_text():
            toc_pages = i
    for code, title, sections in D.THEORY_TOC:
        if f"{code} · {title}" not in text:
            problems.append(f"missing TOC topic {code}")
        for sec in sections:
            if sec not in text:
                problems.append(f"missing TOC section {sec}")
    # each guide page has a PDF stamp
    for i in range(toc_pages + 1, doc.page_count):
        if f"PDF s. {i+1}" not in doc[i].get_text():
            problems.append(f"page {i+1}: missing PDF stamp")
            break
    bad = glyphs(doc)
    return doc.page_count, len(doc.get_toc()), bad, problems


if __name__ == "__main__":
    p1 = check_calc()
    p2 = check_merged()
    print("PDF1", p1[:5])
    print("PDF2", p2[:3])
    errs = p1[5] + p2[3]
    if errs:
        print("PROBLEMS")
        for e in errs[:40]:
            print("-", e)
        raise SystemExit(1)
    print("OK calculator PDFs")
