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
          ("3a", "05-3a-logika.pdf"), ("3b", "06-3b-stromy.pdf")]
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
    return 1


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
    from reportlab.pdfbase.pdfmetrics import stringWidth
    for level, text, page in entries:
        fname = "DejaVu-Bold" if level == 0 else "DejaVu"
        fsize = 10 if level == 0 else 9
        indent = 4 * level * 2.1
        avail = 164 * mm - indent - stringWidth(text, fname, fsize) - 2 * mm
        dotw = stringWidth(".", "DejaVu", fsize)
        dots = "." * max(2, int(avail / dotw))
        label = ("&nbsp;" * (4 * level)) + text + " <font color='#9ca3af'>" + dots + "</font>"
        rows.append([Paragraph(label, t0 if level == 0 else t1),
                     Paragraph(str(page), pnum)])
    story = [Paragraph("Teorie TI – všech 6 témat", h), Spacer(1, 2 * mm),
             Paragraph("Obsah s odkazy. Čísla stran jsou strany tohoto sloučeného PDF.", sst),
             Spacer(1, 1.5 * mm)]
    t = Table(rows, colWidths=[166 * mm, 8 * mm], repeatRows=0)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]))
    story.append(t)
    doc.build(story)


def main():
    TMP.mkdir(exist_ok=True)
    guides = [(code, OUT / name) for code, name in GUIDES]
    pages = {code: len(pymupdf.open(pdf)) for code, pdf in guides}
    flat = 1 + 1 + 1  # 1-based: cover + 1 TOC page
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

    # cover
    cover = OUT / "08-teorie-vse-cover.pdf"
    doc = SimpleDocTemplate(str(cover), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=40 * mm, bottomMargin=18 * mm)
    story = [Paragraph("Teorie TI", ParagraphStyle("c", fontName="DejaVu-Bold", fontSize=34,
                                                   leading=40, textColor=INK)),
             Spacer(1, 6 * mm),
             Paragraph("Všech 6 témat v jednom PDF", ParagraphStyle("c2", fontName="DejaVu",
                                                                   fontSize=16, textColor=MUTED)),
             Spacer(1, 10 * mm),
             Paragraph("Čísla a numerické datové typy · Algoritmy a výpočetní složitost · "
                       "Datové struktury · Pole a operace na něm · Výroková logika · Stromy I",
                       ParagraphStyle("c3", fontName="DejaVu", fontSize=10, leading=15)),
             Spacer(1, 8 * mm),
             Paragraph("37 stran včetně obsahu · 15 obrázků · 6 taháků · 30. 11. 2026",
                       ParagraphStyle("c5", fontName="DejaVu-Bold", fontSize=9, textColor=INK)),
             Spacer(1, 12 * mm),
             Paragraph("Obsah je na následující straně. Původní taháky zůstávají beze změny, "
                       "jen je přidán otisk strany v celku.", ParagraphStyle("c4", fontName="DejaVu",
                                                                           fontSize=9, textColor=MUTED))]
    doc.build(story)

    toc = TMP / "theory-toc.pdf"
    toc_pdf(entries, toc)

    # merge
    writer = PdfWriter()
    for pdf in (cover, toc, *[p for _, p in guides]):
        writer.append(str(pdf))
    merged = OUT / "08-teorie-vse.pdf"
    with open(merged, "wb") as f:
        writer.write(f)

    # outline + clickable TOC lines
    doc = pymupdf.open(merged)
    drag = 2  # cover + toc
    outline = [[1, "Teorie TI", 1]]
    for code, pdf in guides:
        title = next(t[1] for t in D.THEORY_TOC if t[0] == code)
        base = next(i + 1 for i, p in enumerate(doc) if False) if False else None
        # compute absolute first page by cumulative sizes
        pass
    # simpler: derive absolute pages from entries (already absolute)
    for level, text, page in entries:
        outline.append([level + 2 if level else 1, text, page])
    # de-duplicate top-level guides: keep flat outline
    outline = [[1, "Teorie TI", 1]] + [[1 if lvl == 0 else 2, text, page]
                                       for lvl, text, page in entries]
    doc.set_toc(outline)
    # links on TOC page: search each section title, link to entry page
    for level, text, page in entries:
        for ti in (1, 2):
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
    print(f"OK {merged.name}: {len(pymupdf.open(merged))} pages, {len(entries)} TOC entries")


if __name__ == "__main__":
    main()
