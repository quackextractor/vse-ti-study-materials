# -*- coding: utf-8 -*-
"""Shared helpers for building the final tests (4EK153) and their answer keys.

The visual model (fonts, colours, styles, footer/page numbers) comes from
``build_test.py``; the mock test builder and its outputs are not modified.

Public API used by the final-test builders:
  CONTENT_WIDTH        usable frame width in points (174 mm, A4 with 18 mm margins)
  header(...)          title block, meta line, name/group line and instructions
  mc_item(...)         compact multiple-choice item: question + options A|B / C|D
  item(...), lines(...) re-exported / ruled answer lines with configurable gap
  drawing_box(...)     full-width ruled box with exact height in millimetres
  code_box(...)        light monospace box (code, graph definition)
  grid_table(...)      ruled table with fixed row height
  truth_table(...)     prefilled x1,x2,x3 rows and blank (or filled) f column
  key_item(...)        answer-key paragraph with Odpověď / Body markers
  key_p(...), rubric(...) answer-key paragraph / point-allocation helper
  render_doc(...)      build a PDF with the mock margins, footer and page numbers
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether,
                                Preformatted, HRFlowable)

from build_test import (OUT, S, P, item, code_box as _mock_code_box,
                        NumberedCanvas, RULE, LIGHT, NAVY, GREY)

PAGE_W, PAGE_H = A4
MARGIN_L = 18 * mm
MARGIN_R = 18 * mm
MARGIN_T = 16 * mm
MARGIN_B = 17 * mm
FRAME_PADDING = 6  # default ReportLab Frame padding in points
CONTENT_WIDTH = PAGE_W - MARGIN_L - MARGIN_R - 2 * FRAME_PADDING  # 169.76 mm
CONTENT_WIDTH_MM = CONTENT_WIDTH / mm


def column_widths(weights, total_mm=None):
    """Scale relative column weights to millimetres summing to the text width."""
    total = CONTENT_WIDTH_MM if total_mm is None else total_mm
    denom = float(sum(weights))
    return [w / denom * total for w in weights]

FINAL_INSTRUCTIONS = (
    "Pokyny: Test má {task_count} úloh. Pište stručně a k věci. U výpočtů uvádějte "
    "postup, nestačí jen výsledek. Algoritmy pište v Pythonu, jiném jazyce nebo "
    "pseudokódu; syntaktické chyby se nepenalizují, ale samotný slovní popis "
    "algoritmu získá jen částečný počet bodů."
)

_MC_OPT = ParagraphStyle(
    "mcopt", fontName="DV", fontSize=9.3, leading=11.5,
    leftIndent=5 * mm, spaceAfter=0,
)


def header(test=True, title="Závěrečný test", minutes=60, maximum=60,
           task_count=7):
    """Return the header flowables for a final test or its answer key."""
    meta = (
        f"Čas: {minutes} minut &nbsp;&nbsp;|&nbsp;&nbsp; Maximum: {maximum} bodů "
        f"&nbsp;&nbsp;|&nbsp;&nbsp; Počet úloh: {task_count} &nbsp;&nbsp;|&nbsp;&nbsp; "
        "Pomůcky: propiska, kalkulačka (ne mobil)"
    )
    s = [
        P("4EK153 Teoretické základy informatiky", "meta"),
        P(title if test else title + " – řešení a bodování", "title"),
        P(meta, "meta"),
    ]
    if test:
        s += [Spacer(1, 2 * mm),
              P("Jméno a příjmení: ____________________________________ &nbsp;&nbsp; "
                "Skupina: ________", "body")]
    s += [Spacer(1, 2 * mm),
          HRFlowable(width="100%", thickness=0.6, color=NAVY,
                     spaceBefore=1, spaceAfter=4)]
    if test:
        s += [P(FINAL_INSTRUCTIONS.format(task_count=task_count), "small")]
    return s


def mc_item(label, text, options, pts=1):
    """One compact multiple-choice item: question + 4 options in two columns.

    Options are laid out as A | B on the first row and C | D on the second.
    Row heights are automatic, so a wrapping option grows its row without
    overlapping the next item.
    """
    if len(options) != 4:
        raise ValueError("MC item must have exactly four options")
    q = item(label, text, pts)

    def opt(letter, txt):
        return Paragraph(f"<b>{letter})</b> {txt}", _MC_OPT)

    rows = [
        [opt("A", options[0]), opt("B", options[1])],
        [opt("C", options[2]), opt("D", options[3])],
    ]
    half = CONTENT_WIDTH / 2.0
    tbl = Table(rows, colWidths=[half, half], hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (0, -1), 4 * mm),
        ("RIGHTPADDING", (1, 0), (1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.1 * mm),
    ]))
    return KeepTogether([q, Spacer(1, 0.6 * mm), tbl, Spacer(1, 0.7 * mm)])


def lines(n, gap=17, width="100%"):
    """Return n ruled answer lines; gap is the distance above each rule."""
    return [HRFlowable(width=width, thickness=0.45, color=RULE,
                       spaceBefore=gap, spaceAfter=0) for _ in range(n)]


def drawing_box(height_mm, label=None, width=CONTENT_WIDTH):
    """Full-width bordered answer box with exact height and inside label."""
    content = Paragraph(label, S["small"]) if label else ""
    tbl = Table([[content]], colWidths=[width], rowHeights=[height_mm * mm],
                hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.45, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return tbl


def code_box(text, width=CONTENT_WIDTH, font_size=7.4, leading=9.2):
    """Light monospace box matching the mock-test code box style."""
    if font_size == 7.4 and leading == 9.2:
        st = S["code"]
    else:
        st = ParagraphStyle("code_tmp", fontName="DVM",
                            fontSize=font_size, leading=leading)
    tbl = Table([[Preformatted(text, st)]], colWidths=[width], hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return tbl


def grid_table(data, col_widths_mm, row_height_mm=7.0, header=True,
               align="CENTER", font_size=9, spans=None, extra_style=None):
    """Ruled table with fixed row height; widths in millimetres."""
    rows = len(data)
    col_widths = [w * mm for w in col_widths_mm]
    tbl = Table(data, colWidths=col_widths,
                rowHeights=[row_height_mm * mm] * rows, hAlign="LEFT")
    style = [
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), align),
        ("FONTNAME", (0, 0), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), font_size),
    ]
    if header:
        style += [
            ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
            ("FONTNAME", (0, 0), (-1, 0), "DV-B"),
        ]
    if spans:
        style += [("SPAN", sp[0], sp[1]) for sp in spans]
    if extra_style:
        style += list(extra_style)
    tbl.setStyle(TableStyle(style))
    return tbl


def truth_table(f_values=None, row_height_mm=8.2,
                col_widths_mm=(18, 18, 18, 26)):
    """Truth table with prefilled x1,x2,x3 rows (000..111) and blank/filled f."""
    head = ["x1", "x2", "x3", "f"]
    rows = [head]
    idx = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                f = "" if f_values is None else str(f_values[idx])
                rows.append([str(a), str(b), str(c), f])
                idx += 1
    tbl = Table(rows, colWidths=[w * mm for w in col_widths_mm],
                rowHeights=[row_height_mm * mm] * len(rows), hAlign="CENTER")
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("FONTNAME", (0, 0), (-1, 0), "DV-B"),
        ("FONTNAME", (0, 1), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return tbl


def key_item(label, answer, rubric=None):
    """Answer-key item paragraph: bold label + answer (+ Body allocation)."""
    html = f"<b>{label})</b> {answer}"
    if rubric:
        html += f" <b>Body:</b> {rubric}"
    return P(html, "key")


def key_p(html):
    """Plain answer-key paragraph."""
    return P(html, "key")


def rubric(html):
    """Answer-key point-allocation paragraph starting with 'Body:'."""
    return P(f"<b>Body:</b> {html}", "key")


def render_doc(path, story, title):
    """Build a PDF with the same A4 geometry, footer and page numbers as mock."""
    doc = BaseDocTemplate(
        str(path), pagesize=A4,
        leftMargin=MARGIN_L, rightMargin=MARGIN_R,
        topMargin=MARGIN_T, bottomMargin=MARGIN_B,
        title=title, author="4EK153",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
    doc.build(story, canvasmaker=NumberedCanvas)
