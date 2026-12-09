from pathlib import Path
import sys
import pymupdf
from pypdf import PdfWriter, PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.platypus.tableofcontents import TableOfContents

sys.path.insert(0, str(Path(__file__).parent))
import calc_data as D

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "out"
TMP = ROOT / "work" / "tmp"
FONT = r"C:\Windows\Fonts\DejaVuSans.ttf"
FONTB = r"C:\Windows\Fonts\DejaVuSans-Bold.ttf"
for name, path in (("DejaVu", FONT), ("DejaVu-Bold", FONTB)):
    pdfmetrics.registerFont(TTFont(name, path))

GUIDES = [("1a", "01-1a-cisla.pdf"), ("1b", "02-1b-algoritmy.pdf"),
          ("2a", "03-2a-datove-struktury.pdf"), ("2b", "04-2b-pole.pdf"),
          ("3a", "05-3a-logika.pdf"), ("3b", "06-3b-stromy.pdf"),
          ("4a", "09-4a-halda-huffman.pdf"), ("4b", "10-4b-parsovaci-stromy.pdf"),
          ("5a", "11-5a-grafy.pdf"), ("5b", "12-5b-modularni.pdf"),
          ("6a", "13-6a-automaty.pdf"), ("6b", "14-6b-tridy-slozitosti.pdf")]
INK = colors.HexColor("#1f2937")
MUTED = colors.HexColor("#4b5563")


def section_page(pdf, heading):
    doc = pymupdf.open(pdf)
    for i, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    if span["size"] >= 11.5 and "Bold" in span["font"] and heading.lower() == span["text"].strip().lower():
                        return i + 1
    raise ValueError(f"heading not found in {Path(pdf).name}: {heading!r}")


def toc_pdf(entries, path):
    from reportlab.platypus import Table, TableStyle
    doc = SimpleDocTemplate(str(path), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=18 * mm, bottomMargin=16 * mm,
                            title="Teorie TI – obsah")
    h = ParagraphStyle("h", fontName="DejaVu-Bold", fontSize=15, leading=18, textColor=INK)
    sst = ParagraphStyle("s", fontName="DejaVu", fontSize=8.4, leading=10.5, textColor=MUTED)
    t0 = ParagraphStyle("t0", fontName="DejaVu-Bold", fontSize=10, leading=12.6, textColor=INK)
    t1 = ParagraphStyle("t1", fontName="DejaVu", fontSize=9, leading=11.6, textColor=INK)
    pnum = ParagraphStyle("p", fontName="DejaVu", fontSize=9, leading=11.6, alignment=2)
    rows = []
    topic_rows = []
    from reportlab.pdfbase.pdfmetrics import stringWidth
    for level, text, page in entries:
        fname = "DejaVu-Bold" if level == 0 else "DejaVu"
        fsize = 10 if level == 0 else 9
        indent = 4 * level * 2.1
        if level == 0:
            label = text
            topic_rows.append(len(rows))
        else:
            avail = 150 * mm - indent - stringWidth(text, fname, fsize) - 3 * mm
            dotw = stringWidth(".", "DejaVu", fsize)
            dots = "." * max(2, int(avail / dotw))
            label = ("&nbsp;" * (4 * level)) + text + " <font color='#9ca3af'>" + dots + "</font>"
        rows.append([Paragraph(label, t0 if level == 0 else t1),
                     Paragraph(str(page), pnum)])
    story = [Paragraph("Teorie TI – všech 12 témat", h), Spacer(1, 2 * mm),
             Paragraph("Obsah s odkazy. Čísla stran jsou strany tohoto sloučeného PDF.", sst),
             Spacer(1, 1.5 * mm)]
    t = Table(rows, colWidths=[160 * mm, 14 * mm], repeatRows=0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]
    from reportlab.lib.colors import HexColor
    for r in topic_rows:
        style.append(("LINEBELOW", (0, r), (-1, r), 0.4, HexColor("#d1d5db")))
    t.setStyle(TableStyle(style))
    story.append(t)
    doc.build(story)


def build_entries(guides, pages, flat):
    entries = []
    cursor = flat
    for code, pdf in guides:
        title = next(t[1] for t in D.THEORY_TOC if t[0] == code)
        entries.append((0, f"{code} · {title}", cursor))
        sections = next(t[2] for t in D.THEORY_TOC if t[0] == code)
        for sec in sections:
            rel = section_page(pdf, sec)
            entries.append((1, sec, cursor + rel - 1))
        cursor += pages[code]
    return entries


def main():
    TMP.mkdir(exist_ok=True)
    guides = [(code, OUT / name) for code, name in GUIDES]
    missing = [pdf.name for _, pdf in guides if not pdf.exists()]
    if missing:
        raise SystemExit("missing guide PDFs: " + ", ".join(missing))
    pages = {code: len(pymupdf.open(pdf)) for code, pdf in guides}
    toc_pages = 1
    for _ in range(5):
        flat = 1 + toc_pages + 1  # 1-based: cover + TOC pages
        entries = build_entries(guides, pages, flat)
        toc = TMP / "theory-toc.pdf"
        toc_pdf(entries, toc)
        found = len(pymupdf.open(toc))
        if found == toc_pages:
            break
        toc_pages = found
    else:
        raise SystemExit("TOC page count did not settle")

    # cover
    total_pages = 1 + toc_pages + sum(pages.values())
    images = 0
    for _, pdf in guides:
        g = pymupdf.open(pdf)
        images += sum(len(p.get_images(full=True)) for p in g)
        g.close()
    titles = " · ".join(t[1] for t in D.THEORY_TOC)
    cover = OUT / "08-teorie-vse-cover.pdf"
    doc = SimpleDocTemplate(str(cover), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=40 * mm, bottomMargin=18 * mm)
    story = [Paragraph("Teorie TI", ParagraphStyle("c", fontName="DejaVu-Bold", fontSize=34,
                                                   leading=40, textColor=INK)),
             Spacer(1, 6 * mm),
             Paragraph("Všech 12 témat v jednom PDF", ParagraphStyle("c2", fontName="DejaVu",
                                                                   fontSize=16, textColor=MUTED)),
             Spacer(1, 10 * mm),
             Paragraph(titles, ParagraphStyle("c3", fontName="DejaVu", fontSize=9.4, leading=14)),
             Spacer(1, 8 * mm),
             Paragraph(f"{total_pages} stran včetně obsahu · {images} obrázků · 12 taháků · 9. 12. 2026",
                       ParagraphStyle("c5", fontName="DejaVu-Bold", fontSize=9, textColor=INK)),
             Spacer(1, 12 * mm),
             Paragraph("Obsah je na následujících stranách. Původní taháky zůstávají beze změny, "
                       "jen je přidán otisk strany v celku.", ParagraphStyle("c4", fontName="DejaVu",
                                                                           fontSize=9, textColor=MUTED))]
    doc.build(story)

    if len(pymupdf.open(toc)) != toc_pages:
        raise SystemExit("cover build changed TOC? re-run")

    # merge
    writer = PdfWriter()
    for pdf in (cover, toc, *[p for _, p in guides]):
        writer.append(str(pdf))
    merged = OUT / "08-teorie-vse.pdf"
    with open(merged, "wb") as f:
        writer.write(f)

    # outline + clickable TOC lines
    doc = pymupdf.open(merged)
    outline = [[1, "Teorie TI", 1]] + [[1 if lvl == 0 else 2, text, page]
                                       for lvl, text, page in entries]
    doc.set_toc(outline)
    for level, text, page in entries:
        for ti in range(1, 1 + toc_pages):
            if ti >= len(doc):
                continue
            hits = doc[ti].search_for(text)
            if hits:
                r = hits[0]
                doc[ti].insert_link({"kind": pymupdf.LINK_GOTO, "from": r,
                                     "page": page - 1, "to": pymupdf.Point(0, 0)})
                break
    for i in range(0, len(doc)):
        page = doc[i]
        page.insert_text((page.rect.width - 54, page.rect.height - 14),
                         f"PDF s. {i + 1}", fontsize=7, fontname="helv",
                         color=(0.45, 0.45, 0.45))
    tmp = merged.with_name("08-teorie-vse.tmp.pdf")
    doc.save(tmp, garbage=3)
    doc.close()
    tmp.replace(merged)
    print(f"OK {merged.name}: {len(pymupdf.open(merged))} pages, {toc_pages} TOC page(s), "
          f"{len(entries)} TOC entries")


if __name__ == "__main__":
    main()
