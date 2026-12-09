#!/usr/bin/env python3
"""Build the six Czech study guides from Markdown into PDFs.

Markdown subset: headings, paragraphs, bullets, numbered lists, fenced code,
pipe tables, blockquote callouts, images with a caption, inline bold/italic/
code and <sub>/<sup> markup.  No Unicode sub/superscript glyphs are used.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    Image,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    CondPageBreak,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "work"
CONTENT = WORK / "content"
FIGURES = WORK / "figures"
OUT = WORK / "out"

PRETTY = {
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

INK = colors.HexColor("#1B2A3A")
NAVY = colors.HexColor("#1F3A5F")
ACCENT = colors.HexColor("#C2410C")
MUTED = colors.HexColor("#5B6B7B")
RULE = colors.HexColor("#C9D3DD")
PAPER = colors.HexColor("#F4F6F8")
CALLOUT = colors.HexColor("#FFF4E8")
CALLOUT_EDGE = colors.HexColor("#E8A87C")
GREEN = colors.HexColor("#2F6F4E")
GREEN_BG = colors.HexColor("#EAF4EE")

PAGE_W, PAGE_H = A4
MARGIN_X = 18 * mm
MARGIN_Y = 17 * mm
FRAME_W = PAGE_W - 2 * MARGIN_X

FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("DejaVu", str(FONT_DIR / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(FONT_DIR / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Italic", str(FONT_DIR / "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-BoldItalic", str(FONT_DIR / "DejaVuSans-BoldOblique.ttf")))
pdfmetrics.registerFont(TTFont("DejaVuMono", str(FONT_DIR / "DejaVuSansMono.ttf")))
pdfmetrics.registerFontFamily(
    "DejaVu", normal="DejaVu", bold="DejaVu-Bold", italic="DejaVu-Italic", boldItalic="DejaVu-BoldItalic"
)

STYLES = getSampleStyleSheet()
BODY = ParagraphStyle(
    "Body", parent=STYLES["BodyText"], fontName="DejaVu", fontSize=9.5, leading=13.2,
    textColor=INK, spaceAfter=4.2, alignment=TA_LEFT,
)
H2 = ParagraphStyle(
    "H2", parent=BODY, fontName="DejaVu-Bold", fontSize=13, leading=16, textColor=NAVY,
    spaceBefore=9, spaceAfter=3.5, keepWithNext=True,
)
H3 = ParagraphStyle(
    "H3", parent=BODY, fontName="DejaVu-Bold", fontSize=10.2, leading=12.5, textColor=INK,
    spaceBefore=5, spaceAfter=1.5, keepWithNext=True,
)
BULLET = ParagraphStyle(
    "Bullet", parent=BODY, leftIndent=11, bulletIndent=1, spaceAfter=2.2,
)
NUMBER = ParagraphStyle(
    "Number", parent=BULLET, leftIndent=14, bulletIndent=1,
)
CODE = ParagraphStyle(
    "Code", parent=BODY, fontName="DejaVuMono", fontSize=7.6, leading=10, textColor=INK,
    backColor=PAPER, borderPadding=5, borderWidth=0, spaceBefore=3, spaceAfter=6,
    leftIndent=2, rightIndent=2,
)
CAPTION = ParagraphStyle(
    "Caption", parent=BODY, fontName="DejaVu", fontSize=7.8, leading=10.2, textColor=MUTED,
    spaceBefore=1.5, spaceAfter=7,
)
CALLOUT_STYLE = ParagraphStyle(
    "Callout", parent=BODY, fontSize=9.2, leading=12.6, spaceAfter=0,
)
TINY = ParagraphStyle(
    "Tiny", parent=BODY, fontSize=7.4, leading=9.4, textColor=MUTED, spaceAfter=0,
)
TH = ParagraphStyle("TH", parent=BODY, fontName="DejaVu-Bold", fontSize=8, leading=10,
                    textColor=colors.white, spaceAfter=0)
TD = ParagraphStyle("TD", parent=BODY, fontSize=8, leading=10, spaceAfter=0)
TDS = ParagraphStyle("TDS", parent=TD, fontSize=7.4, leading=9.2)


SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ", "0123456789-+n")
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉₋ₙ", "0123456789-n")


def normalize_powers(text: str) -> str:
    """Turn Unicode super/subscript runs into ReportLab markup (no such glyphs in the PDF)."""
    text = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+",
                  lambda m: "<super>" + m.group(0).translate(SUP) + "</super>", text)
    text = re.sub(r"[₀₁₂₃₄₅₆₇₈₉₋ₙ]+",
                  lambda m: "<sub>" + m.group(0).translate(SUB) + "</sub>", text)
    return text


def plain_powers(text: str) -> str:
    """Code blocks are Preformatted: flatten Unicode super/subscripts to ASCII instead of markup."""
    text = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+",
                  lambda m: m.group(0).translate(SUP), text)
    text = re.sub(r"[₀₁₂₃₄₅₆₇₈₉₋ₙ]+",
                  lambda m: m.group(0).translate(SUB), text)
    return text


def inline(text: str) -> str:
    """Escape XML and turn the small Markdown subset into ReportLab markup."""
    tokens: list[str] = []

    def stash(value: str) -> str:
        tokens.append(value)
        return f"\x00{len(tokens) - 1}\x01"

    def code(m: re.Match) -> str:
        body = (m.group(1).replace("&", "&amp;")
                .replace("<", "&lt;").replace(">", "&gt;"))
        body = body.replace(" ", "\u00a0")
        body = normalize_powers(body)
        return stash('<font name="DejaVuMono" size="8.4">' + body + "</font>")

    # Code spans first: their content is escaped separately and never parsed as markup.
    text = re.sub(r"`([^`]+)`", code, text)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    # Powers are literal Unicode, so they survive escaping; emit real tags afterwards.
    text = normalize_powers(text)
    text = text.replace("&lt;br/&gt;", "<br/>")
    text = re.sub(r"^> ?", "", text)
    # Single pass; each token is restored exactly once even when neighbours are adjacent.
    text = re.sub(r"\x00(\d+)\x01", lambda m: tokens[int(m.group(1))], text)
    return text


def read_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---"):
        return {}, raw
    end = raw.index("\n---", 3)
    meta: dict[str, str] = {}
    for line in raw[3:end].strip().splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"')
    return meta, raw[end + 4:].lstrip("\n")


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


class Callout(Flowable):
    """A calm box with a coloured left edge, sized to its paragraph."""

    def __init__(self, paragraph: Paragraph, bg=CALLOUT, edge=CALLOUT_EDGE):
        super().__init__()
        self.paragraph = paragraph
        self.bg = bg
        self.edge = edge

    def wrap(self, avail_width, avail_height):
        self.width = avail_width
        inner = avail_width - 9 * mm
        _, self.height = self.paragraph.wrap(inner, avail_height)
        self.height += 6 * mm
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.setStrokeColor(self.edge)
        c.setLineWidth(0)
        c.roundRect(0, 0, self.width, self.height, 1.5 * mm, stroke=0, fill=1)
        c.setFillColor(self.edge)
        c.rect(0, 0, 1.4 * mm, self.height, stroke=0, fill=1)
        self.paragraph.drawOn(c, 5 * mm, 3 * mm)


class Rule(Flowable):
    def __init__(self, width=None, color=RULE, thickness=0.7):
        super().__init__()
        self._width = width
        self.color = color
        self.thickness = thickness
        self.height = 2

    def wrap(self, avail_width, avail_height):
        self.width = self._width or avail_width
        return self.width, self.height

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, 1, self.width, 1)


def make_table(rows: list[list[str]], small=False) -> Table:
    header = [Paragraph(inline(c), TH) for c in rows[0]]
    body = []
    for row in rows[1:]:
        body.append([Paragraph(inline(c), TDS if small else TD) for c in row])
    data = [header] + body
    ncols = len(rows[0])
    widths = [FRAME_W / ncols] * ncols
    if ncols == 5:
        widths = [FRAME_W * 0.10, FRAME_W * 0.10, FRAME_W * 0.08,
                  FRAME_W * 0.36, FRAME_W * 0.36]
    elif ncols == 6:
        widths = [FRAME_W * 0.07, FRAME_W * 0.07, FRAME_W * 0.07,
                  FRAME_W * 0.06, FRAME_W * 0.33, FRAME_W * 0.40]
    elif ncols == 3:
        if rows[0][0].strip().lower() == "krok":
            widths = [FRAME_W * 0.10, FRAME_W * 0.42, FRAME_W * 0.48]
        else:
            widths = [FRAME_W / 3] * 3
    elif ncols > 4:
        widths = [FRAME_W * 0.34] + [FRAME_W * 0.66 / (ncols - 1)] * (ncols - 1)
    table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 2.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F9FB")))
    table.setStyle(TableStyle(style))
    return table


def parse_blocks(md: str):
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            i += 1
            buf = []
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            yield ("code", "\n".join(buf))
            continue
        if line.strip() in ("<details>", "</details>"):
            i += 1
            continue
        if line.startswith("<summary>"):
            yield ("h3", re.sub(r"</?summary>", "", line).strip())
            i += 1
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            yield (f"h{min(level, 3)}", line[level:].strip())
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = split_row(lines[i])
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                yield ("table", rows)
            continue
        if line.startswith("!["):
            m = re.match(r"!\[[^\]]*\]\(([^)]+)\)(?:\|(.*))?$", line.strip())
            if m:
                yield ("image", (m.group(1), (m.group(2) or "").strip()))
                i += 1
                continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].lstrip())
                i += 1
            yield ("callout", " ".join(buf))
            continue
        if line.strip() == "\\newpage":
            yield ("pagebreak", None)
            i += 1
            continue
        if line.strip() == "---":
            yield ("rule", None)
            i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            items = []
            while i < len(lines):
                if re.match(r"^\d+\.\s", lines[i]):
                    items.append(re.sub(r"^\d+\.\s+", "", lines[i]))
                    i += 1
                    continue
                if (not lines[i].strip() and i + 1 < len(lines)
                        and re.match(r"^\d+\.\s", lines[i + 1])):
                    i += 1
                    continue
                break
            yield ("ol", items)
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:])
                i += 1
            yield ("ul", items)
            continue
        buf = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(
            r"^(#|\||!\[|>|```|\d+\.\s|- |---)", lines[i]
        ):
            buf.append(lines[i])
            i += 1
        yield ("p", " ".join(buf))


class GuideDoc(BaseDocTemplate):
    def __init__(self, filename, meta, **kwargs):
        super().__init__(
            filename, pagesize=A4,
            leftMargin=MARGIN_X, rightMargin=MARGIN_X,
            topMargin=MARGIN_Y + 6 * mm, bottomMargin=MARGIN_Y + 5 * mm,
            title=f"{meta['code']} - {meta['title']}", author="TI studijní tahák",
            subject=meta.get("source", ""), **kwargs,
        )
        self.meta = meta
        frame = Frame(
            self.leftMargin, self.bottomMargin, self.width, self.height,
            id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
        )
        self.addPageTemplates(PageTemplate(id="page", frames=[frame], onPage=self.decorate))

    def decorate(self, canv, doc):
        canv.saveState()
        canv.setFont("DejaVu", 7.2)
        canv.setFillColor(MUTED)
        canv.drawString(MARGIN_X, PAGE_H - 10.5 * mm, f"TI {self.meta['code']} · {self.meta['title']}")
        canv.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 10.5 * mm, "studijní tahák")
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.4)
        canv.line(MARGIN_X, PAGE_H - 12.5 * mm, PAGE_W - MARGIN_X, PAGE_H - 12.5 * mm)
        canv.restoreState()


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont("DejaVu", 7.4)
            self.setFillColor(MUTED)
            self.drawRightString(PAGE_W - MARGIN_X, 9.5 * mm, f"strana {self._pageNumber} / {total}")
            self.drawString(MARGIN_X, 9.5 * mm, self._guide_source)
            super().showPage()
        super().save()


def fix_orphans(story):
    """Keep every heading with its rule/spacer and the first flowable of its section."""
    out = []
    i = 0
    while i < len(story):
        flow = story[i]
        if isinstance(flow, Paragraph) and flow.style in (H2, H3):
            j = i + 1
            group = [flow]
            while j < len(story) and isinstance(story[j], (Rule, Spacer)):
                group.append(story[j])
                j += 1
            if j < len(story):
                nxt = story[j]
                if not (isinstance(nxt, Paragraph) and nxt.style in (H2, H3)):
                    group.append(nxt)
                    j += 1
            out.append(KeepTogether(group))
            i = j
        else:
            out.append(flow)
            i += 1
    return out


def build_one(path: Path) -> Path:
    meta, body = read_frontmatter(path)
    code = meta["code"]
    story = []
    story.append(Paragraph(inline(meta["title"]), ParagraphStyle(
        "Title", parent=BODY, fontName="DejaVu-Bold", fontSize=21, leading=24,
        textColor=NAVY, spaceAfter=1)))
    story.append(Paragraph(inline(meta.get("promise", "")), ParagraphStyle(
        "Promise", parent=BODY, fontName="DejaVu-Italic", fontSize=10, leading=13,
        textColor=ACCENT, spaceAfter=4)))
    must = 0
    m = re.search(r"(?ms)^## Co musíš umět\n(.*?)(?=^## )", body)
    if m:
        must = len(re.findall(r"(?m)^- ", m.group(1)))
    pages = int(meta.get("pages", 0))
    page_word = "strana" if pages == 1 else "strany" if 2 <= pages <= 4 else "stran"
    badge = Table(
        [[Paragraph(f"<b>{float(meta['words'])/200 + 0.25*int(meta['figures']):.1f} min</b> čtení".replace(".", ","), TINY),
          Paragraph(f"<b>{pages} {page_word}</b>", TINY),
          Paragraph(f"<b>{must} bodů</b> must-know", TINY),
          Paragraph(meta.get("replaces", ""), TINY)]],
        colWidths=[FRAME_W * 0.2, FRAME_W * 0.14, FRAME_W * 0.2, FRAME_W * 0.46],
        hAlign="LEFT",
    )
    badge.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEF2F6")),
        ("BOX", (0, 0), (-1, -1), 0.4, RULE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(badge)
    story.append(Spacer(1, 3 * mm))

    fig_no = 0
    in_sources = False
    for kind, value in parse_blocks(body):
        if kind == "h2" and value.strip() == "Zdroje":
            in_sources = True
            story.append(Spacer(1, 3 * mm))
            continue
        if kind == "h2":
            in_sources = False
            if value.strip() == "Odpovědi" and code not in ("1a", "3a", "3b"):
                story.append(PageBreak())
            else:
                story.append(CondPageBreak(42 * mm))
            if value.strip() == "Rychlokvíz":
                story.append(CondPageBreak(85 * mm))
            if code == "2a" and value.strip() == "Rozhodovací tabulka":
                story.append(CondPageBreak(105 * mm))
            if value.strip() == "Tahák":
                story.append(CondPageBreak(70 * mm))
            story.append(Paragraph(inline(value), H2))
            story.append(Rule())
            story.append(Spacer(1, 1.4 * mm))
        elif kind == "h3":
            story.append(CondPageBreak(26 * mm))
            story.append(Paragraph(inline(value), H3))
        elif kind == "h1":
            story.append(Paragraph(inline(value), H2))
        elif kind == "p":
            if in_sources:
                story.append(Paragraph("<b>Zdroje:</b> " + inline(value), TINY))
            else:
                story.append(Paragraph(inline(value), BODY))
        elif kind == "ul":
            for item in value:
                story.append(Paragraph(inline(item), BULLET, bulletText="•"))
        elif kind == "ol":
            for n, item in enumerate(value, 1):
                story.append(Paragraph(inline(item), NUMBER, bulletText=f"{n}."))
        elif kind == "callout":
            story.append(Spacer(1, 1.2 * mm))
            story.append(Callout(Paragraph(inline(value), CALLOUT_STYLE)))
            story.append(Spacer(1, 2 * mm))
        elif kind == "code":
            story.append(Preformatted(plain_powers(value), CODE))
        elif kind == "rule":
            story.append(Spacer(1, 1 * mm))
            story.append(Rule())
            story.append(Spacer(1, 1 * mm))
        elif kind == "pagebreak":
            story.append(PageBreak())
        elif kind == "table":
            story.append(KeepTogether([
                Spacer(1, 1 * mm),
                make_table(value, small=len(value[0]) > 4),
                Spacer(1, 2.5 * mm),
            ]))
        elif kind == "image":
            rel, caption = value
            fig_no += 1
            img_path = (path.parent / rel).resolve()
            from PIL import Image as PILImage
            with PILImage.open(img_path) as im:
                w, h = im.size
            width = FRAME_W * 0.94
            height = width * h / w
            max_h = 90 * mm
            if height > max_h:
                height = max_h
                width = height * w / h
            story.append(KeepTogether([
                Image(str(img_path), width=width, height=height),
                Paragraph(f"<b>Obr. {fig_no}.</b> {inline(caption)}", CAPTION),
            ]))

    out = OUT / PRETTY.get(code, f"{code}.pdf")
    doc = GuideDoc(str(out), meta)
    doc._guide_source = meta.get("source", "")
    old_canvas = NumberedCanvas
    NumberedCanvas._guide_source = meta.get("source", "")
    doc.build(story, canvasmaker=NumberedCanvas)
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    paths = sorted(CONTENT.glob("*.md"))
    paths = [p for p in paths if not p.name.startswith("_")]
    if len(sys.argv) > 1:
        wanted = set(sys.argv[1:])
        paths = [p for p in paths if p.stem[:2] in wanted]
    if not paths:
        print("no content files")
        return 1
    for path in paths:
        out = build_one(path)
        print(f"built {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
