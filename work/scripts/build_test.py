# -*- coding: utf-8 -*-
"""Build a printable mock midterm and its answer key (4EK153)."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak,
                                KeepTogether, Preformatted, HRFlowable)
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out"
FONTS = Path(r"C:\Windows\Fonts")

pdfmetrics.registerFont(TTFont("DV", str(FONTS / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DV-B", str(FONTS / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DVM", str(FONTS / "DejaVuSansMono.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B",
                              italic="DV", boldItalic="DV-B")

NAVY = colors.HexColor("#12314f")
GREY = colors.HexColor("#66727e")
LIGHT = colors.HexColor("#eef2f6")
RULE = colors.HexColor("#b9c4cf")


def styles():
    return {
        "title": ParagraphStyle("title", fontName="DV-B", fontSize=18,
                                leading=22, textColor=NAVY, spaceAfter=1),
        "sub": ParagraphStyle("sub", fontName="DV-B", fontSize=12.5,
                              leading=16, textColor=NAVY, spaceAfter=5),
        "meta": ParagraphStyle("meta", fontName="DV", fontSize=9.2,
                               leading=12, textColor=GREY),
        "task": ParagraphStyle("task", fontName="DV-B", fontSize=12.5,
                               leading=16, textColor=NAVY,
                               spaceBefore=7, spaceAfter=2),
        "body": ParagraphStyle("body", fontName="DV", fontSize=9.6,
                               leading=13.2, spaceAfter=2.0),
        "item": ParagraphStyle("item", fontName="DV", fontSize=9.6,
                               leading=13.4, leftIndent=5 * mm,
                               firstLineIndent=-5 * mm, spaceAfter=2.2),
        "small": ParagraphStyle("small", fontName="DV", fontSize=8.2,
                                leading=10.8, textColor=GREY),
        "code": ParagraphStyle("code", fontName="DVM", fontSize=7.4,
                               leading=9.2),
        "ans": ParagraphStyle("ans", fontName="DV", fontSize=9.4,
                              leading=12.8, spaceAfter=2.5),
        "key": ParagraphStyle("key", fontName="DV", fontSize=9.2,
                              leading=12.6, spaceAfter=2.5),
    }


S = styles()


def P(t, st="body"):
    return Paragraph(t, S[st])


def item(label, text, pts):
    return P(f"<b>{label})</b> {text} <font color='#66727e'>({pts} b)</font>", "item")


def lines(n, gap=17):
    return [HRFlowable(width="100%", thickness=0.45, color=RULE,
                       spaceBefore=gap, spaceAfter=0) for _ in range(n)]


def code_box(text):
    t = Table([[Preformatted(text, S["code"])]], colWidths=[168 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def blank_table(rows, cols, widths, height=7.2 * mm, header=True, first_col=None):
    data = []
    for r in range(rows):
        data.append([""] * cols)
    t = Table(data, colWidths=widths, rowHeights=[height] * rows)
    style = [
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), LIGHT)]
    t.setStyle(TableStyle(style))
    return t


def truth_table():
    head = ["x1", "x2", "x3", "f"]
    rows = [head]
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                rows.append([str(a), str(b), str(c), ""])
    t = Table(rows, colWidths=[18 * mm, 18 * mm, 18 * mm, 26 * mm],
              rowHeights=[8.2 * mm] * 9)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("FONTNAME", (0, 0), (-1, 0), "DV-B"),
        ("FONTNAME", (0, 1), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return t


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        n = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self.setFont("DV", 7.2)
            self.setFillColor(GREY)
            self.drawString(18 * mm, 9 * mm, "4EK153 – Teoretické základy informatiky")
            self.drawRightString(192 * mm, 9 * mm, f"strana {self._pageNumber} / {n}")
            self.setStrokeColor(RULE)
            self.setLineWidth(0.4)
            self.line(18 * mm, 13 * mm, 192 * mm, 13 * mm)
            super().showPage()
        super().save()


def header(test=True):
    s = [
        P("4EK153 Teoretické základy informatiky", "meta"),
        P("Zkušební průběžný test" if test else "Zkušební průběžný test – řešení a bodování", "title"),
        P("Čas: 45 minut (8:30–9:15) &nbsp;&nbsp;|&nbsp;&nbsp; Maximum: 40 bodů &nbsp;&nbsp;|&nbsp;&nbsp; "
          "Pomůcky: propiska, kalkulačka (ne mobil)", "meta"),
    ]
    if test:
        s += [Spacer(1, 2 * mm),
              P("Jméno a příjmení: ____________________________________ &nbsp;&nbsp; "
                "Skupina: ________", "body")]
    s += [Spacer(1, 2 * mm), HRFlowable(width="100%", thickness=0.6, color=NAVY,
                                        spaceBefore=1, spaceAfter=4)]
    if test:
        s += [P("Pokyny: Test má 5 úloh. Pište stručně a k věci. U výpočtů uvádějte postup, "
                "nestačí jen výsledek. Algoritmus v úloze 4 pište v Pythonu, jiném jazyce "
                "nebo pseudokódu; syntaktické chyby se nepenalizují, ale samotný slovní popis "
                "nestačí.", "small")]
    return s


def task1(sol=False):
    s = [P("Úloha 1 — Krátké odpovědi (8 b)", "task")]
    if sol:
        s += [P("<b>a)</b> 3F9<sub>16</sub> = 3·16<sup>2</sup> + 15·16 + 9 = 768 + 240 + 9 = <b>1017</b>. "
                "Body: 1 za dosazení, 1 za výsledek.", "key"),
              P("<b>b)</b> Znak–velikost má dvě nuly: +0 = 0000 a −0 = 1000. Dvojkový doplněk "
                "má jedinou nulu 0000; záporné číslo vznikne bitovou negací a přičtením 1. "
                "Tím odpadá −0 a sčítání funguje bez zvláštní korekce. Body: 1 + 1.", "key"),
              P("<b>c)</b> Průměrně O(1), nejhůř O(n). Kolize nastane, když dva klíče mají stejný "
                "index h(k). Řeší se řetězením (seznam v přihrádce) nebo otevřeným adresováním. "
                "Body: 1 + 1.", "key"),
              P("<b>d)</b> Zásobník je LIFO (poslední dovnitř, první ven) – např. undo, rekurze, "
                "zásobník volání. Fronta je FIFO (první dovnitř, první ven) – např. tisková "
                "fronta, BFS, obsluha požadavků. Body: 1 + 1.", "key")]
    else:
        s += [item("a", "Převeďte 3F9<sub>16</sub> do desítkové soustavy. Uveďte postup.", 2)]
        s += lines(3)
        s += [item("b", "Vysvětlete, proč má znak–velikost dvě nuly a jak tento problém řeší "
                        "dvojkový doplněk.", 2)]
        s += lines(3)
        s += [item("c", "Jaká je průměrná a jaká nejhorší složitost hledání v hashovací tabulce? "
                        "Co je kolize a jak se řeší?", 2)]
        s += lines(3)
        s += [item("d", "Vysvětlete rozdíl mezi zásobníkem a frontou a uveďte jeden typický "
                        "příklad použití pro každý.", 2)]
        s += lines(3)
    return s


def task2(sol=False):
    s = [P("Úloha 2 — Výpočty (8 b)", "task")]
    if sol:
        s += [P("<b>a)</b> 101 101 011<sub>2</sub> = <b>553<sub>8</sub></b>; "
                "0001 0110 1011<sub>2</sub> = <b>16B<sub>16</sub></b>. "
                "Body: 1 + 1. (Skupiny se tvoří zprava.)", "key"),
              P("<b>b)</b> +37 = 0010 0101; negace = 1101 1010; +1 = <b>1101 1011</b> = DB<sub>16</sub>. "
                "Ověření: −128 ≤ −37 ≤ 127. Body: 1 za postup, 1 za výsledek.", "key"),
              P("<b>c)</b> 0,8125·2 = 1,625 → 1; 0,625·2 = 1,25 → 1; 0,25·2 = 0,5 → 0; "
                "0,5·2 = 1,0 → 1. Výsledek <b>0,1101<sub>2</sub></b>. Body: 1 + 1.", "key"),
              P("<b>d)</b> 3000 + (2·6 + 3)·4 = 3000 + 15·4 = <b>3060</b>. "
                "Body: 1 za dosazení, 1 za výsledek.", "key")]
    else:
        s += [item("a", "Převeďte 101101011<sub>2</sub> do osmičkové a šestnáctkové soustavy. "
                        "Skupiny bitů vyznačte.", 2)]
        s += lines(3)
        s += [item("b", "Zapište číslo −37 do 8bitového dvojkového doplňku. Uveďte postup a "
                        "ověřte, že výsledek leží v rozsahu.", 2)]
        s += lines(3)
        s += [item("c", "Převeďte 0,8125 do dvojkové soustavy. Stačí 4 bity za čárkou; "
                        "použijte násobení dvěma.", 2)]
        s += lines(3)
        s += [item("d", "Pole A typu int (4 B) začíná na adrese 3000. Matice A má 6 sloupců "
                        "a je uložena po řádcích. Vypočtěte adresu A[2][3].", 2)]
        s += lines(3)
    return s


CODE = """class Uzel:
    def __init__(self, hodnota):
        self.hodnota = hodnota
        self.dalsi = None

def vloz_setridene(zac, x):
    novy = Uzel(x)
    if zac is None or x < zac.hodnota:
        novy.dalsi = zac
        return novy
    p = zac
    while p.dalsi is not None and p.dalsi.hodnota < x:
        p = p.dalsi
    novy.dalsi = p.dalsi
    p.dalsi = novy
    return zac"""


def task3(sol=False):
    s = [P("Úloha 3 — Vysvětlení hotového programu (8 b)", "task")]
    s += [P("Je dána tato funkce pro spojový seznam:", "body"), Spacer(1, 1.5 * mm),
          code_box(CODE), Spacer(1, 2 * mm)]
    if sol:
        s += [P("<b>a)</b> Vkládá hodnotu x do <b>vzestupně setříděného jednosměrného "
                "spojového seznamu</b>. Pokud je seznam prázdný nebo x patří na začátek, "
                "vytvoří nový uzel a vrátí ho jako nový začátek; jinak vloží za poslední uzel "
                "s hodnotou menší než x. Vrací (nový) začátek seznamu. Body: 1 stavba, "
                "1 setříděnost, 1 návratová hodnota.", "key"),
              P("<b>b)</b> Časově <b>O(n)</b> – v nejhorším případě projde celý seznam; "
                "paměťově O(1) navíc. Body: 1 + 1.", "key"),
              P("<b>c)</b> Kvůli krátkému vyhodnocení: na konci seznamu je <code>p.dalsi</code> "
                "None a přístup <code>None.hodnota</code> by skončil chybou. Podmínka "
                "<code>p.dalsi is not None</code> se proto musí vyhodnotit první. "
                "Body: 2.", "key"),
              P("<b>d)</b> Vloží se <b>před</b> existující stejnou hodnotu (cyklus se zastaví, "
                "jakmile další hodnota není menší než x). Duplicity zůstávají. Body: 1.", "key")]
    else:
        s += [item("a", "Co funkce dělá? Jakou datovou strukturu a jaké uspořádání "
                        "předpokládá? Co vrací?", 3)]
        s += lines(4)
        s += [item("b", "Jaká je časová složitost v závislosti na n? Zdůvodněte.", 2)]
        s += lines(3)
        s += [item("c", "Proč je v podmínce nejdřív <code>p.dalsi is not None</code> a teprve "
                        "potom <code>p.dalsi.hodnota</code>?", 2)]
        s += lines(3)
        s += [item("d", "Co se stane, když x už v seznamu je? Kam se nový uzel vloží?", 1)]
        s += lines(1)
    return s


def task4(sol=False):
    s = [P("Úloha 4 — Vlastní algoritmus (8 b)", "task")]
    s += [P("Napište funkci <code>druhy_nejvetsi(A)</code>, která vrátí <b>druhou největší "
            "různou</b> hodnotu v poli A. Pokud taková hodnota neexistuje, vrátí <code>None</code>. "
            "Pole nesmíte třídit. Určete časovou a paměťovou složitost.", "body"),
          P("Příklady: <code>[5, 1, 5, 3]</code> → 3;&nbsp; "
            "<code>[7, 7]</code> → None;&nbsp; <code>[4, 9, 2, 9, 1]</code> → 4.", "small")]
    if sol:
        s += [Spacer(1, 1.5 * mm), code_box("""def druhy_nejvetsi(A):
    if len(A) < 2:
        return None
    nej = None
    druhy = None
    for x in A:
        if nej is None or x > nej:
            druhy = nej
            nej = x
        elif x != nej and (druhy is None or x > druhy):
            druhy = x
    return druhy"""),
              P("<b>Body:</b> 4 za správný jednoprůchodový algoritmus, 2 za ošetření "
                "duplicit a krátkého pole, 2 za složitost O(n) čas a O(1) paměť. "
                "Třídění nebo průchod pro každý prvek = max. 4 b.", "key")]
    else:
        s += [Spacer(1, 1.5 * mm), P("Sem pište řešení (Python / pseudokód):", "small")]
        s += [Table([[""]], colWidths=[168 * mm], rowHeights=[188 * mm],
                    style=TableStyle([("BOX", (0, 0), (-1, -1), 0.45, RULE)]))]
        s += [Spacer(1, 2 * mm), P("Časová složitost: ____________________ &nbsp;&nbsp; "
                                    "Paměťová složitost: ____________________", "body")]
    return s


def task5(sol=False):
    s = [P("Úloha 5 — Logika a stromy (8 b)", "task")]
    if sol:
        s += [P("<b>a)</b> f = (x1 ∧ ¬x2) ∨ x3:", "key"),
              P("000 → 0; 001 → 1; 010 → 0; 011 → 1; 100 → 1; 101 → 1; 110 → 0; 111 → 1.", "key"),
              P("UDNF (mintermy řádků 001, 011, 100, 101, 111): "
                "¬x1¬x2x3 ∨ ¬x1x2x3 ∨ x1¬x2¬x3 ∨ x1¬x2x3 ∨ x1x2x3. "
                "Lze zjednodušit na x3 ∨ (x1 ∧ ¬x2), ale UDNF musí obsahovat všechny mintermy. "
                "Body: 2 tabulka + 2 UDNF.", "key"),
              P("<b>b)</b> Kořen 5; levý podstrom 3 (1, 4), pravý 8 (7, 9). "
                "Inorder: <b>1, 3, 4, 5, 7, 8, 9</b>. Výška <b>2</b> (počet hran na nejdelší "
                "cestě; počet vrstev je 3). Body: 1 strom, 1 inorder, 1 výška.", "key"),
              P("<b>c)</b> 63 = 2<sup>h+1</sup> − 1 → h = <b>5</b>; listů 2<sup>h</sup> = "
                "<b>32</b>. Body: 1.", "key")]
    else:
        s += [P("<b>a)</b> Doplňte pravdivostní tabulku pro f = (x1 ∧ ¬x2) ∨ x3 "
                "a zapište UDNF. <font color='#66727e'>(4 b)</font>", "body"),
              Spacer(1, 1 * mm), truth_table(), Spacer(1, 1.5 * mm),
              P("UDNF: ", "body")] + lines(3)
        s += [P("<b>b)</b> Do prázdného BST vložte postupně 5, 3, 8, 1, 4, 7, 9. "
                "Nakreslete výsledný strom, určete výšku a vypište inorder. "
                "<font color='#66727e'>(3 b)</font>", "body"),
              Spacer(1, 1.5 * mm),
              Table([[""]], colWidths=[168 * mm], rowHeights=[100 * mm],
                    style=TableStyle([("BOX", (0, 0), (-1, -1), 0.45, RULE)])),
              Spacer(1, 1 * mm),
              P("Výška: ________ &nbsp;&nbsp; Inorder: ________________________________________",
                "body")]
        s += [P("<b>c)</b> Dokonalý binární strom má n = 63 uzlů. Určete výšku h a počet "
                "listů. <font color='#66727e'>(1 b)</font>", "body")]
        s += lines(3)
    return s


def build(path, test=True):
    doc = BaseDocTemplate(str(path), pagesize=A4,
                          leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=16 * mm, bottomMargin=17 * mm,
                          title=("Zkušební průběžný test" if test else "Zkušební test – řešení"),
                          author="4EK153")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
    story = header(test)
    story += task1(not test)
    story += task2(not test)
    if test:
        story += [PageBreak()]
    story += task3(not test)
    story += [PageBreak()]
    story += task4(not test)
    if test:
        story += [PageBreak()]
    story += task5(not test)
    doc.build(story, canvasmaker=NumberedCanvas)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    build(OUT / "10-zkusebni-test.pdf", test=True)
    build(OUT / "10-zkusebni-test-reseni.pdf", test=False)
    print("wrote", OUT / "10-zkusebni-test.pdf")
    print("wrote", OUT / "10-zkusebni-test-reseni.pdf")
