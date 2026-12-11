from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Image, Table, TableStyle, PageBreak,
                                KeepTogether, NextPageTemplate, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfgen import canvas
import sys

sys.path.insert(0, str(Path(__file__).parent))
import calc_data as D

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "out"
FIG = ROOT / "work" / "calc-fig"
FONT = r"C:\Windows\Fonts\DejaVuSans.ttf"
FONTB = r"C:\Windows\Fonts\DejaVuSans-Bold.ttf"
FONTI = r"C:\Windows\Fonts\DejaVuSans-Oblique.ttf"
MONO = r"C:\Windows\Fonts\DejaVuSansMono.ttf"
MONOB = r"C:\Windows\Fonts\DejaVuSansMono-Bold.ttf"
for name, path in (("DejaVu", FONT), ("DejaVu-Bold", FONTB), ("DejaVu-Oblique", FONTI),
                   ("Mono", MONO), ("Mono-Bold", MONOB)):
    pdfmetrics.registerFont(TTFont(name, path))

ORANGE = colors.HexColor("#d97706")
INK = colors.HexColor("#1f2937")
MUTED = colors.HexColor("#4b5563")
LIGHT = colors.HexColor("#f3f4f6")
GREEN = colors.HexColor("#14532d")

styles = {
    "body": ParagraphStyle("body", fontName="DejaVu", fontSize=9.5, leading=13.2,
                           textColor=INK, spaceAfter=4),
    "small": ParagraphStyle("small", fontName="DejaVu", fontSize=8, leading=10.5,
                            textColor=MUTED),
    "h1": ParagraphStyle("h1", fontName="DejaVu-Bold", fontSize=22, leading=26,
                         textColor=INK, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="DejaVu-Bold", fontSize=14, leading=17,
                         textColor=INK, spaceBefore=10, spaceAfter=5, keepWithNext=True),
    "h3": ParagraphStyle("h3", fontName="DejaVu-Bold", fontSize=11, leading=14,
                         textColor=INK, spaceBefore=8, spaceAfter=3, keepWithNext=True),
    "lead": ParagraphStyle("lead", fontName="DejaVu", fontSize=11, leading=15,
                           textColor=MUTED, spaceAfter=10),
    "cap": ParagraphStyle("cap", fontName="DejaVu-Oblique", fontSize=8, leading=10.5,
                          textColor=MUTED, alignment=TA_CENTER, spaceBefore=2, spaceAfter=6),
    "cell": ParagraphStyle("cell", fontName="DejaVu", fontSize=8, leading=10.5, textColor=INK),
    "cellb": ParagraphStyle("cellb", fontName="DejaVu-Bold", fontSize=8, leading=10.5, textColor=INK),
    "mono": ParagraphStyle("mono", fontName="Mono", fontSize=8, leading=10.5, textColor=INK),
}

SUBS = str.maketrans({"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4",
                      "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9",
                      "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4",
                      "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",
                      "⁻": "-", "⁺": "+", "ⁿ": "n", "ˣ": "x"})


def plain(text):
    for a, b in (("₁₀", "_10"), ("₁₆", "_16"), ("₈", "_8"), ("₂", "_2")):
        text = text.replace(a, b)
    return text.translate(SUBS)


KEY_LABEL = {
    "MENU": "MENU", "SHIFT": "SHIFT", "ALPHA": "ALPHA", "ON": "ON",
    "OPTN": "OPTN", "CALC": "CALC",
    "x2": "x^2", "xbox": "x□", "log": "log", "ln": "ln",
    "minus": "(−) A", "dms": "°' \" B", "inv": "x^-1 C", "sin": "sin D",
    "cos": "cos E", "tan": "tan F", "0": "0", "1": "1", "2": "2", "3": "3",
    "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9",
    "dot": ".", "e10": "×10^x", "ans": "Ans", "mul": "×", "div": "÷",
    "add": "+", "sub": "−", "eq": "=", "ac": "AC", "DEL": "DEL",
    "lparen": "(", "rparen": ")", "sd": "S⇔D", "mplus": "M+",
}


def key_text(keys):
    return " → ".join(KEY_LABEL.get(k, k) for k in keys)


class Heading(Paragraph):
    def __init__(self, text, level, style):
        self.toc_level = level
        self.toc_text = plain(text)
        text = plain(text)
        self.bookmark = text
        super().__init__(text, style)


class Doc(BaseDocTemplate):
    def __init__(self, path, **kw):
        super().__init__(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                         topMargin=17 * mm, bottomMargin=16 * mm,
                         title="Kalkulačka ve cvičeních – Casio fx-991EX",
                         author="VŠE TI", **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="body")
        self.addPageTemplates([PageTemplate(id="body", frames=[frame], onPage=self.decorate)])
        self.toc = TableOfContents()
        self.toc.levelStyles = [
            ParagraphStyle("toc1", fontName="DejaVu-Bold", fontSize=10, leading=14,
                           leftIndent=0, firstLineIndent=0, spaceBefore=4),
            ParagraphStyle("toc2", fontName="DejaVu", fontSize=9, leading=12,
                           leftIndent=12, firstLineIndent=0),
        ]
        self.toc.dotsMinLevel = 0

    def decorate(self, canv, doc):
        canv.saveState()
        canv.setFont("DejaVu", 7.5)
        canv.setFillColor(MUTED)
        canv.drawString(18 * mm, A4[1] - 10 * mm, "Kalkulačka ve cvičeních · Casio fx-991EX ClassWiz")
        canv.drawRightString(A4[0] - 18 * mm, 8 * mm, f"strana {doc.page}")
        canv.setStrokeColor(colors.HexColor("#d1d5db"))
        canv.line(18 * mm, A4[1] - 12 * mm, A4[0] - 18 * mm, A4[1] - 12 * mm)
        canv.restoreState()

    def afterFlowable(self, flowable):
        if isinstance(flowable, Heading):
            self.notify("TOCEntry", (flowable.toc_level, flowable.toc_text, self.canv.getPageNumber()))
            key = f"h{abs(hash((flowable.toc_text, self.page)))}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.toc_text, key, level=flowable.toc_level - 1, closed=False)


def photo(code, idx):
    return Image(str(FIG / f"{code}-{idx}-photo.jpg"), width=68 * mm, height=127 * mm)


def screen(code, idx):
    return Image(str(FIG / f"{code}-{idx}-screen.png"), width=80 * mm, height=31.6 * mm)


HOWTO = {
    "1": "převést číslo mezi soustavami. Vstupní soustavu zvol klávesou DEC/HEX/BIN/OCT, číslo zadej a pak přepni výstup.",
    "2": "sečíst dvě čísla ve zvolené soustavě. Oba vstupy musí být ve stejné soustavě, výsledek zůstane v ní.",
    "3": "zapsat záporné číslo jako 32bitový dvojkový doplněk. Kalkulačka v Base-N vždy pracuje s 32 bity; osmibitový bajt je posledních 8 bitů.",
    "4": "spočítat velkou mocninu nebo faktoriál. Mocnina je x□, faktoriál SHIFT + x^-1; displej přejde na vědecký zápis.",
    "5": "převést počet elementárních operací na čas. 1 µs = 1e-6 s; n² µs převedeš na dny dělením 86400×1e6.",
    "6": "spočítat adresu prvku. Adresa = b + index·s; row-major b + (i·m + j)·s, column-major b + (j·r + i)·s. b = adresa A[0][0], i řádek, j sloupec, m počet sloupců, r počet řádků, s velikost prvku v bajtech (32bitový int = 4 B).",
    "7": "určit průnik množin. Množinu ulož jako bitové číslo; průnik je bitový AND, sjednocení OR.",
    "8": "z počtu uzlů n určit výšku h a počet listů. Pro dokonale vyvážený strom platí n = 2^(h+1) − 1, listy = 2^h, h = log2(n+1) − 1.",
    "9": "převést desetinný zlomek na binární. Base-N pracuje jen s celými čísly: vynásob zlomek 2^n, převeď celek a posuň binární čárku o n míst doleva.",
    "10": "spočítat průměrnou délku kódu a entropii. Průměr je vážený součet p×d; entropie je −Σ p·log2 p, tedy součet záporných logaritmů přepsaný na kladné číslo.",
    "11": "najít zbytek po dělení bez klávesy mod. Vyděl, odečti celou část a desetinnou část vynásob modulem; u malých čísel můžeš odečíst násobek rovnou.",
}


BASE_NAME = {
    "Hex": "hexadecimální (Hex)",
    "Dec": "desítková (Dec)",
    "Bin": "dvojková (Bin)",
    "Oct": "osmičková (Oct)",
}


def base_note(ex, case):
    """One explicit line: which base goes in and which comes out."""
    tag = case.tag.strip()
    if "→" in tag:
        a, b = [x.strip() for x in tag.split("→", 1)]
        left = BASE_NAME.get(a, a)
        if "_8" in plain(case.answer) and "_16" in plain(case.answer):
            right = "osmičková (Oct) a hexadecimální (Hex)"
        else:
            right = BASE_NAME.get(b, b)
        return f"vstup: {left} → výstup: {right}"
    if ex.mode == "Base-N":
        if ex.code == "2":
            return "vstup i výstup: dvojková (Bin)"
        if ex.code == "3":
            return "vstup: desítková (Dec) → výstup: hexadecimální (Hex), dolní bajt"
        if ex.code == "7":
            return "vstup i výstup: dvojková (Bin); výsledek zapiš i hexadecimálně"
    return ""


def step_table(case):
    data = [[Paragraph("Krok", styles["cellb"]), Paragraph("Klávesy", styles["cellb"]),
             Paragraph("Displej / režim", styles["cellb"]), Paragraph("Proč", styles["cellb"])]]
    for i, s in enumerate(case.steps, 1):
        data.append([Paragraph(str(i), styles["cell"]),
                     Paragraph(key_text(s.keys), styles["mono"]),
                     Paragraph(plain(s.screen).replace("\n", "<br/>"), styles["mono"]),
                     Paragraph(plain(s.why), styles["cell"])])
    t = Table(data, colWidths=[10 * mm, 55 * mm, 38 * mm, 60 * mm], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#d1d5db")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def build():
    out = OUT / "07-kalkulacka-cviceni.pdf"
    doc = Doc(str(out))
    story = []

    # Cover
    story.append(Spacer(1, 18 * mm))
    story.append(Paragraph("Kalkulačka<br/>ve cvičeních", styles["h1"]))
    story.append(Paragraph("Casio fx-991EX ClassWiz · TI · VŠE", styles["lead"]))
    story.append(Spacer(1, 8 * mm))
    story.append(Image(str(FIG / "cover-photo.jpg"), width=70 * mm, height=131 * mm))
    story.append(Paragraph("Ukážeme si přesné klávesy, pořadí a to, co uvidíš na displeji. "
                           "Co jde zmáčknout, to nepočítej z hlavy.", styles["body"]))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("11 témat: řešené příklady; u deseti z nich i cvičení k vyzkoušení", styles["small"]))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("10. 12. 2026 · Moodle TI + manuál Casio fx-570/991EX", styles["cap"]))
    story.append(PageBreak())

    # TOC
    story.append(Paragraph("Obsah", styles["h2"]))
    story.append(doc.toc)
    story.append(PageBreak())

    # How to read
    story.append(Heading("Jak číst tento průvodce", 1, styles["h2"]))
    story.append(Paragraph(
        "Každý řešený případ má tři vrstvy: <b>foto</b> s oranžovými kroužky, "
        "<b>tabulku kroků</b> (klávesy přesně v pořadí) a <b>displej</b>, který se objeví. "
        "Kroužky nejsou očíslované; pořadí určuje tabulka. Když se spleteš, stiskni AC a začni krokem 1.",
        styles["body"]))
    story.append(Paragraph(
        "Režim poznáš podle prvního řádku displeje: <b>Math</b> je běžný Calculate, "
        "<b>[Dec]</b>, <b>[Hex]</b>, <b>[Bin]</b> a <b>[Oct]</b> jsou soustavy v Base-N. "
        "Přepínač mění soustavu vstupu i výstupu; číslo musíš zadat v právě zvolené soustavě.",
        styles["body"]))
    story.append(Paragraph(
        "V Base-N nepoužívej desetinnou čárku ani exponent. Čísla jsou 32bitová se znaménkem; "
        "záporné hodnoty se v binární/oktálové/hexové podobě zobrazí jako dvojkový doplněk.",
        styles["body"]))

    story.append(Paragraph("<b>Legenda kláves</b>", styles["h3"]))
    legend_rows = [
        ("MENU", "hlavní menu; 1 = Calculate, 3 = Base-N"),
        ("SHIFT", "druhá funkce klávesy (žlutý nápis nad klávesou)"),
        ("OPTN", "logické operace: 2 Not, 3 and, 4 or, 5 xor"),
        ("x□", "mocnina (na klávese je vytištěno x□)"),
        ("x^-1", "převrácená hodnota; se SHIFT je faktoriál x!"),
        ("(−)", "znaménko minus; v Base-N zároveň hexadecimální A"),
        ("°' \"", "stupně/minuty/sekundy; v Base-N hexadecimální B"),
        ("log / ln", "log = desítkový logaritmus, přepne výstup na BIN; ln = přirozený, přepne na OCT"),
        ("×10^x", "exponent pro vědecký zápis"),
        ("Ans", "poslední výsledek"),
    ]
    ld = [[Paragraph("Klávesa", styles["cellb"]), Paragraph("Co dělá", styles["cellb"])]]
    for a, b in legend_rows:
        ld.append([Paragraph(a, styles["mono"]), Paragraph(b, styles["cell"])])
    lt = Table(ld, colWidths=[30 * mm, 135 * mm])
    lt.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#d1d5db")),
                            ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
                            ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("TOPPADDING", (0, 0), (-1, -1), 2),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    story.append(lt)
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Legenda: klávesy, které se v průvodci opakují; kroužky v příkladech vždy odpovídají tabulce kroků.", styles["cap"]))
    img = Image(str(FIG / "cover-photo.jpg"), width=52 * mm, height=97 * mm)
    img.hAlign = "CENTER"
    story.append(Spacer(1, 4 * mm))
    story.append(img)
    story.append(Paragraph("Celá klávesnice: orientace pro hledání kláves v tabulkách.", styles["cap"]))

    # Examples
    story.append(PageBreak())
    story.append(Heading("Příklady a cvičení", 1, styles["h2"]))
    for ex in D.EXAMPLES:
        for i, case in enumerate(ex.cases):
            block = []
            if i == 0:
                block += [Heading(f"{ex.code} · {ex.title}", 1, styles["h2"]),
                          Paragraph(plain(ex.promise), styles["body"]),
                          Paragraph(f"<b>Jak na to:</b> {plain(HOWTO[ex.code])}", styles["small"])]
            block.append(Heading(f"{ex.code}-{i+1} · {plain(case.label)}", 2, styles["h3"]))
            note = base_note(ex, case)
            zadani = f"<b>Zadání:</b> {plain(case.expression)}"
            if note:
                zadani += f" · {note}"
            block.append(Paragraph(zadani, styles["body"]))
            left = [photo(ex.code, i + 1)]
            right = [screen(ex.code, i + 1)]
            cap = Paragraph(f"Obr. {ex.code}-{i+1}: oranžové kroužky = klávesy z tabulky; "
                            f"displej ukazuje výsledek <b>{plain(case.answer or case.result).replace(chr(10), ' / ')}</b>.",
                            styles["cap"])
            row = Table([[left[0], right[0]]], colWidths=[72 * mm, 84 * mm])
            row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                     ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                     ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
            block += [row, cap, step_table(case)]
            ans = case.answer or case.result.replace("\n", " / ")
            suffix = ""
            if ex.mode == "Base-N" and "_" not in plain(ans):
                tag = case.tag.strip()
                if "→" in tag:
                    b = tag.split("→", 1)[1].strip()
                    suffix = f" · {BASE_NAME.get(b, b)}"
                elif ex.code == "3":
                    suffix = " · hexadecimální (Hex)"
            block.append(Paragraph(f"<b>Výsledek:</b> {plain(ans)}{suffix}", styles["body"]))
            if case.exact and case.exact != case.result and " " in case.exact:
                block.append(Paragraph(f"<b>Přesně:</b> {plain(case.exact)}", styles["small"]))
            story.append(KeepTogether(block))
            if i < len(ex.cases) - 1:
                story.append(Spacer(1, 4 * mm))
        if ex.traps:
            story.append(Paragraph("<b>Chytáky</b>", styles["h3"]))
            for t in ex.traps:
                story.append(Paragraph(f"• {plain(t)}", styles["body"]))
        practice = D.PRACTICE.get(ex.code)
        if practice:
            pb = [Paragraph(f"Zkus sám · {ex.code}", styles["h3"])]
            for j, prompt in enumerate(practice.parts, 1):
                pb.append(Paragraph(f"<b>{j}.</b> {plain(prompt)}", styles["body"]))
            pb.append(Paragraph("Řešení najdeš na konci průvodce.", styles["small"]))
            pb.append(Spacer(1, 2 * mm))
            story.append(KeepTogether(pb))

    # Exercise solutions
    story.append(PageBreak())
    story.append(Heading("Řešení cvičení", 1, styles["h2"]))
    story.append(Paragraph("Nejdřív zkus obě cvičení sám, pak zkontroluj výsledek a klávesy.", styles["body"]))
    for ex in D.EXAMPLES:
        practice = D.PRACTICE.get(ex.code)
        if not practice:
            continue
        story.append(Paragraph(f"{ex.code} · {ex.title}", styles["h3"]))
        for j, ans in enumerate(practice.answers, 1):
            key = ""
            if j <= len(practice.steps):
                key = f" · klávesy: {plain(practice.steps[j-1])}"
            story.append(Paragraph(f"{j}. <b>{plain(ans)}</b>{key}", styles["small"]))
        story.append(Spacer(1, 2 * mm))

    # Cheat sheet
    story.append(Heading("Tahák", 1, styles["h2"]))
    rows = [
        ("Převod soustavy", "MENU 3 → HEX/DEC/BIN/OCT → zadej → ="),
        ("Hex A–F", "(−) A · °' \" B · x^-1 C · sin D · cos E · tan F"),
        ("Dvojkový doplněk", "32 bitů; −19 → FFFFFFED, dolní bajt ED"),
        ("Desetinný zlomek", "Base-N jen celá čísla: zlomek ×2^n, převeď celek, posuň čárku o n míst"),
        ("Mocnina", "x□ (např. 3 x□ 40 =)"),
        ("Faktoriál", "SHIFT + x^-1 (x!)"),
        ("log o základu", "log(a,b): log, základ, SHIFT+), číslo, )"),
        ("Průměrná délka kódu", "Σ p×d: pravděpodobnost × délka kódu, sečti"),
        ("Entropie", "−Σ p·log(2,p): součet p×log(2,p), pak ×(−1)"),
        ("Zbytek po dělení", "a ÷ n =, odečti celou část, × n =, zaokrouhli"),
        ("AND / OR / XOR", "OPTN 3 / 4 / 5"),
        ("NOT", "OPTN 2"),
    ]
    data = [[Paragraph("Co", styles["cellb"]), Paragraph("Klávesy", styles["cellb"])]]
    for a, b in rows:
        data.append([Paragraph(a, styles["cell"]), Paragraph(b, styles["mono"])])
    t = Table(data, colWidths=[45 * mm, 118 * mm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#d1d5db")),
                           ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 3),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    story.append(t)
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph("Zdroje: Moodle TI – 1a–6b (PRE_READ, VYUKA, POST_READING); "
                           "manuál Casio fx-570/991EX. Foto: vlastní. 10. 12. 2026.", styles["small"]))

    doc.multiBuild(story)
    # make the printed TOC clickable: link each outline title on every TOC page
    import pymupdf
    pdf = pymupdf.open(out)
    outline = pdf.get_toc()
    first_body = next(page for level, title, page in outline
                      if title == "Příklady a cvičení") - 1
    missing = []
    for level, title, page in outline:
        for idx in range(1, first_body):
            hits = pdf[idx].search_for(title)
            if hits:
                pdf[idx].insert_link({"kind": pymupdf.LINK_GOTO, "from": hits[0],
                                      "page": page - 1, "to": pymupdf.Point(0, 0)})
                break
        else:
            missing.append(title)
    if missing:
        print(f"WARN missing TOC link for {len(missing)}: {missing[:3]}")
    tmp = out.with_name(out.stem + ".tmp.pdf")
    pdf.save(tmp, garbage=3)
    pdf.close()
    tmp.replace(out)
    print(f"OK {out.name}: {doc.page} pages")


if __name__ == "__main__":
    build()
