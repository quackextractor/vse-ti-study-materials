"""Single source of truth for the calculator guide.

No PDF code here. Every number, key path and screen string used by the
builder and the checkers comes from this module.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

CALC_IMAGE = Path(r"C:\Users\Soul\Downloads\fx-991EX_F.png")
OUT_DIR = Path(__file__).resolve().parents[1] / "out"

# x, y in pixels on the 759x1420 photo
KEYS: dict[str, tuple[int, int]] = {
    "MENU": (532, 570),
    "SHIFT": (148, 560),
    "ALPHA": (230, 560),
    "ON": (617, 545),
    "OPTN": (150, 678),
    "CALC": (226, 632),
    "x2": (333, 742),
    "xbox": (427, 742),
    "log": (522, 742),
    "ln": (617, 742),
    "minus": (143, 818),
    "dms": (237, 818),
    "inv": (333, 818),
    "sin": (427, 818),
    "cos": (522, 818),
    "tan": (617, 818),
    "7": (160, 983),
    "8": (270, 983),
    "9": (380, 983),
    "DEL": (490, 983),
    "AC": (590, 983),
    "4": (160, 1078),
    "5": (270, 1078),
    "6": (380, 1078),
    "mul": (490, 1078),
    "div": (590, 1078),
    "1": (160, 1172),
    "2": (270, 1172),
    "3": (380, 1172),
    "add": (490, 1172),
    "sub": (590, 1172),
    "lparen": (333, 895),
    "rparen": (427, 895),
    "sd": (522, 895),
    "mplus": (617, 895),
    "0": (160, 1267),
    "dot": (270, 1267),
    "e10": (380, 1267),
    "ans": (490, 1267),
    "eq": (600, 1267),
}

KEY_LABEL: dict[str, str] = {
    "MENU": "MENU",
    "SHIFT": "SHIFT",
    "ALPHA": "ALPHA",
    "ON": "ON",
    "OPTN": "OPTN",
    "CALC": "CALC",
    "x2": "x² (DEC)",
    "xbox": "x□ (HEX)",
    "log": "log (BIN)",
    "ln": "ln (OCT)",
    "minus": "(−) (A)",
    "dms": "°' \" (B)",
    "inv": "x⁻¹ (C)",
    "sin": "sin (D)",
    "cos": "cos (E)",
    "tan": "tan (F)",
    "7": "7", "8": "8", "9": "9", "DEL": "DEL", "AC": "AC",
    "4": "4", "5": "5", "6": "6", "mul": "×", "div": "÷",
    "1": "1", "2": "2", "3": "3", "add": "+", "sub": "−",
    "lparen": "(", "rparen": ")", "sd": "S⇔D", "mplus": "M+",
    "0": "0", "dot": ".", "e10": "×10ˣ", "ans": "Ans", "eq": "=",
}


@dataclass(frozen=True)
class Step:
    keys: tuple[str, ...]
    screen: str
    why: str


@dataclass(frozen=True)
class Case:
    label: str
    expression: str
    steps: tuple[Step, ...]
    result: str
    exact: str = ""
    answer: str = ""
    value: int | None = None
    screen_expr: str = ""
    tag: str = ""

    def __post_init__(self) -> None:
        if not self.exact:
            object.__setattr__(self, "exact", self.result)
        if not self.answer:
            object.__setattr__(self, "answer", self.result)


@dataclass(frozen=True)
class Example:
    code: str
    title: str
    promise: str
    mode: str
    cases: tuple[Case, ...]
    traps: tuple[str, ...]
    source: str


@dataclass(frozen=True)
class Exercise:
    code: str
    title: str
    prompt: str
    parts: tuple[str, ...]
    answer_steps: str
    answers: tuple[str, ...]


EXAMPLES: tuple[Example, ...] = (
    Example(
        code="1",
        title="Převody mezi soustavami",
        promise="Base-N přepne soustavu jedním stiskem; číslo jen zadej a přepni výstup.",
        mode="Base-N",
        cases=(
            Case(
                label="3F9₁₆ → desítkově",
                expression="3F9", tag="Hex→Dec",
                steps=(
                    Step(("MENU",), "Main Menu", "Otevři menu režimů."),
                    Step(("3",), "Base-N", "Třetí ikona je Base-N."),
                    Step(("xbox",), "Hex", "Přepni vstup na hexadecimální."),
                    Step(("3", "tan", "9"), "3F9", "F je na klávese tan."),
                    Step(("eq",), "3F9", "Potvrď zápis."),
                    Step(("x2",), "1017", "DEC přepne výstup do desítkové."),
                ),
                result="1017",
            ),
            Case(
                label="14₁₀ → binárně",
                value=14,
                expression="14", tag="Dec→Bin",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("1", "4", "eq"), "14", "Zadej desítkové číslo."),
                    Step(("log",), "0000 0000 0000 0000\n0000 0000 0000 1110", "BIN přepne výstup."),
                ),
                result="0000 0000 0000 0000\n0000 0000 0000 1110",
                answer="1110",
            ),
            Case(
                label="7254₈ → desítkově",
                expression="7254", tag="Oct→Dec",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("ln",), "Oct", "Přepni vstup na oktal."),
                    Step(("7", "2", "5", "4", "eq"), "7254", "Zadej číslo."),
                    Step(("x2",), "3756", "DEC přepne výstup."),
                ),
                result="3756",
            ),
            Case(
                label="101101011₂ → oktal / hex",
                value=363,
                expression="101101011", tag="Bin→Hex",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("log",), "Bin", "Přepni vstup na binární."),
                    Step(("1", "0", "1", "1", "0", "1", "0", "1", "1", "eq"), "101101011", "Zadej číslo."),
                    Step(("ln",), "00000000553", "OCT přepne výstup; 11 číslic."),
                    Step(("xbox",), "0000016B", "HEX ukáže 8 číslic."),
                ),
                result="0000016B",
                answer="553₈ = 16B₁₆",
            ),
        ),
        traps=(
            "Přepínač mění soustavu vstupu i výstupu; číslo musíš zadat v právě zvolené soustavě.",
            "Hexadecimální A–F nejsou písmena: A je klávesa (−), B je klávesa °' \", C je klávesa x⁻¹, D–F jsou sin/cos/tan.",
        ),
        source="1a PRE_READ s. 3–4; 1a VYUKA s. 5–8",
    ),
    Example(
        code="2",
        title="Aritmetika v Base-N",
        promise="Sčítání v binární soustavě je stejné jako v desítkové, jen s přenosem po jedničkách.",
        mode="Base-N",
        cases=(
            Case(
                label="1101₂ + 1011₂",
                value=24,
                expression="1101 + 1011",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("log",), "Bin", "Binární režim."),
                    Step(("1", "1", "0", "1", "add", "1", "0", "1", "1"), "1101+1011", "Zadej oba sčítance."),
                    Step(("eq",), "0000 0000 0000 0000\n0000 0000 0001 1000", "Výsledek je 24₁₀."),
                ),
                result="0000 0000 0000 0000\n0000 0000 0001 1000",
                answer="11000",
            ),
            Case(
                label="101101₂ + 111011₂",
                value=104,
                expression="101101 + 111011",
                steps=(
                    Step(("MENU", "3", "log"), "Bin", "Binární režim."),
                    Step(("1", "0", "1", "1", "0", "1", "add", "1", "1", "1", "0", "1", "1"), "101101+111011", "Zadej sčítance."),
                    Step(("eq",), "0000 0000 0000 0000\n0000 0000 0110 1000", "Výsledek je 104₁₀."),
                ),
                result="0000 0000 0000 0000\n0000 0000 0110 1000",
                answer="1101000",
            ),
        ),
        traps=(
            "V Base-N nefungují desetinná místa ani exponent; výsledek se ořeže.",
            "Přenos jde zprava doleva, od nejnižšího bitu, stejně jako u desítkového sčítání.",
        ),
        source="1a VYUKA s. 12–14",
    ),
    Example(
        code="3",
        title="Dvojkový doplněk",
        promise="Záporné číslo v Base-N uvidíš jako 32bitový dvojkový doplněk; osmibitový bajt je jeho posledních 8 bitů.",
        mode="Base-N",
        cases=(
            Case(
                label="−19 v 8 bitech",
                value=-19,
                screen_expr="FFFFFFED AND FF", tag="Hex",
                expression="−19",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("x2",), "Dec", "Desítkový režim."),
                    Step(("minus", "1", "9", "eq"), "−19", "Zadej záporné číslo."),
                    Step(("xbox",), "FFFFFFED", "Hexadecimálně 32 bitů."),
                    Step(("OPTN", "3", "tan", "tan", "eq"), "000000ED", "AND FF nechá jen nízký bajt."),
                ),
                result="000000ED",
                answer="000000ED; bajt ED = 1110 1101",
            ),
        ),
        traps=(
            "FFFFFFED není osmibitový výsledek: kalkulačka vždy ukazuje 32 bitů.",
            "Dolní bajt ED = 1110 1101; osmibitové −19 má jedničku na znaménkovém bitu.",
        ),
        source="1a PRE_READ s. 6; 1a POST_READING s. 6–8",
    ),
    Example(
        code="4",
        title="Velké mocniny a faktoriál",
        promise="Mocnina je klávesa x□, faktoriál SHIFT + x⁻¹; displej přepne na vědecký zápis sám.",
        mode="Calculate",
        cases=(
            Case(
                label="2^50",
                expression="2^50",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("2", "xbox", "5", "0"), "2^50", "Mocnina, ne 2×50."),
                    Step(("eq",), "1.125899907×10^15", "Deset platných číslic."),
                ),
                result="1.125899907×10^15",
                exact="1 125 899 906 842 624",
            ),
            Case(
                label="3^40",
                expression="3^40",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("3", "xbox", "4", "0", "eq"), "1.215766546×10^19", "Výsledek; 20 číslic, displej 10 platných."),
                ),
                result="1.215766546×10^19",
                exact="12 157 665 459 056 928 801",
            ),
            Case(
                label="50!",
                expression="50!",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("5", "0", "SHIFT", "inv"), "50!", "SHIFT + x⁻¹ je faktoriál."),
                    Step(("eq",), "3.04140932×10^64", "Faktoriál roste velmi rychle."),
                ),
                result="3.04140932×10^64",
                exact="30 414 093 201 713 378 043 612 608 166 064 768 844 377 641 568 960 512 000 000 000 000",
            ),
            Case(
                label="2^40",
                expression="2^40",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("2", "xbox", "4", "0", "eq"), "1.099511628×10^12", "Displej ukáže 10 platných číslic."),
                ),
                result="1.099511628×10^12",
                exact="1 099 511 627 776",
            ),
        ),
        traps=(
            "2^50 není 2×50; mocnina má přednost před násobením.",
            "Faktoriál je definovaný jen pro celá čísla 0–69; 70! už přeteče.",
        ),
        source="1a VYUKA s. 25–27; 1b PRE_READ s. 4",
    ),
    Example(
        code="5",
        title="Složitost a čas",
        promise="Když znáš operace, kalkulačka převede µs na dny a log2 n na sekundy.",
        mode="Calculate",
        cases=(
            Case(
                label="n^2 pro n = 10^6, 1 µs/op",
                expression="(1×10^6)^2 ÷ (86400×1×10^6)",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("1", "e10", "6", "x2"), "1×10^12", "n^2 v µs."),
                    Step(("div", "8", "dot", "6", "4", "e10", "1", "0"), "÷ 8.64×10^10", "µs na dny: 86400×10^6."),
                    Step(("eq",), "11.57407407", "Výsledek ve dnech."),
                ),
                result="11.57407407",
                exact="11.574074074", answer="11,574 dne",
            ),
            Case(
                label="n log2 n pro n = 10^6",
                expression="1×10^6×log(2, 1×10^6)÷1×10^6",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("1", "e10", "6", "mul", "log", "2", "SHIFT", "rparen", "1", "e10", "6",
                          "rparen", "div", "1", "e10", "6"),
                         "1×10^6×log(2,1×10^6)÷1×10^6", "n log2 n µs ÷ 10^6 = sekundy."),
                    Step(("eq",), "19.93156857", "Výsledek v sekundách."),
                ),
                result="19.93156857",
                exact="19.9315685693", answer="19,93 s",
            ),
        ),
        traps=(
            "log na kalkulačce je desítkový; log2 n zadej jako log(2,n).",
            "1 µs = 10^-6 s; výsledek v µs vyděl 10^6, až pak převáděj na dny.",
        ),
        source="1b VYUKA s. 35–46; 1b PRE_READ s. 4",
    ),
    Example(
        code="6",
        title="Adresy prvků",
        promise="Adresa je báze + index × velikost; u 2D pole přidej řádek × počet sloupců (row-major = po řádcích).",
        mode="Calculate",
        cases=(
            Case(
                label="A[3], báze 1000, s = 4",
                expression="1000 + 3×4",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("1", "0", "0", "0", "add", "3", "mul", "4"), "1000+3×4", "Báze + index × velikost."),
                    Step(("eq",), "1012", "Adresa prvku A[3]."),
                ),
                result="1012",
            ),
            Case(
                label="A[1][2], po řádcích, m = 4, s = 4",
                expression="1000 + (1×4 + 2)×4",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("1", "0", "0", "0", "add", "lparen", "1", "mul", "4", "add", "2", "rparen", "mul", "4"), "1000+(1×4+2)×4", "Řádek × m + sloupec."),
                    Step(("eq",), "1024", "Adresa A[1][2]."),
                ),
                result="1024",
            ),
        ),
        traps=(
            "Indexuje se od nuly; A[3] je čtvrtý prvek.",
            "Row-major znamená řádek × počet sloupců, ne řádek × 2.",
        ),
        source="2b PRE_READ s. 3–5; 2b VYUKA s. 5–12",
    ),
    Example(
        code="7",
        title="Bitové množiny",
        promise="Množinu ulož jako bitové číslo a průnik spočítej jediným AND.",
        mode="Base-N",
        cases=(
            Case(
                label="M = {0,1,8,11,12}, N = {1,2,11}",
                value=2050,
                screen_expr="6403 AND 2054", tag="Bin",
                expression="6403 AND 2054",
                steps=(
                    Step(("MENU", "3"), "Base-N", "Vstup do Base-N."),
                    Step(("x2",), "Dec", "Desítkový vstup."),
                    Step(("6", "4", "0", "3", "OPTN", "3"), "6403 and", "OPTN 3 je logické AND."),
                    Step(("2", "0", "5", "4", "eq"), "2050", "Průnik v desítkové."),
                    Step(("log",), "0000 0000 0000 0000\n0000 1000 0000 0010", "Binárně 32 bitů."),
                ),
                result="0000 0000 0000 0000\n0000 1000 0000 0010",
                answer="2050 = 00000802 = {1,11}",
            ),
        ),
        traps=(
            "M = 6403 a N = 2054 nejsou náhodná čísla: každé je součet 2^i pro i v množině.",
            "AND vrací jen bity, které jsou v obou číslech; zbytek je nula.",
        ),
        source="2a PRE_READ s. 5–6; 2a VYUKA s. 20–24",
    ),
    Example(
        code="8",
        title="Stromy",
        promise="Výšku dokonale vyváženého stromu spočítáš logaritmem, listy mocninou.",
        mode="Calculate",
        cases=(
            Case(
                label="n = 15 uzlů",
                screen_expr="2^3",
                expression="log(2, 16) − 1",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("log", "2", "SHIFT", "rparen", "1", "6", "rparen", "sub", "1", "eq"),
                         "3", "Výška h = 4 − 1 = 3."),
                    Step(("2", "xbox", "3", "eq"), "8", "Listů je 2^h = 8."),
                ),
                result="8",
                answer="h = 3, listů 8",
            ),
            Case(
                label="2^31 uzlů",
                screen_expr="2^31",
                expression="2^31",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("2", "xbox", "3", "1", "eq"), "2147483648", "Počet uzlů v praxi."),
                ),
                result="2147483648",
                exact="2 147 483 648",
            ),
        ),
        traps=(
            "n = 2^(h+1) − 1; z n = 15 vyjde h = 3, ne 4.",
            "Listy jsou 2^h, ne 2^(h+1); u n = 15 je jich 8.",
        ),
        source="3b PRE_READ s. 2-4; 3b VYUKA s. 4-10",
    ),
    Example(
        code="9",
        title="Desetinný zlomek do dvojkové soustavy",
        promise="Base-N umí jen celá čísla; zlomek převedeš násobením 2^n a posunem binární čárky.",
        mode="Base-N",
        cases=(
            Case(
                label="0,8125₁₀ → 0,1101₂",
                expression="0,8125 × 16 = 13; 13₁₀ → 1101₂; čárka o 4 místa",
                screen_expr="13",
                steps=(
                    Step(("MENU", "1"), "Math", "Začni v Calculate; Base-N desetinnou čárku neumí."),
                    Step(("0", "dot", "8", "1", "2", "5", "mul", "1", "6", "eq"),
                         "13", "0,8125 × 16 = 13; musí vyjít celé číslo."),
                    Step(("MENU", "3"), "Base-N", "Přepni do Base-N."),
                    Step(("x2",), "Dec", "Přepni vstup na desítkovou soustavu."),
                    Step(("1", "3", "eq"), "13", "Zadej celé číslo 13."),
                    Step(("log",),
                         "0000 0000 0000 0000\n0000 0000 0000 1101",
                         "BIN zobrazí 1101; před něj dej 0, a posuň čárku o 4 místa."),
                ),
                result="0000 0000 0000 0000\n0000 0000 0000 1101",
                answer="0,1101₂",
                value=13,
                tag="Dec→Bin",
            ),
        ),
        traps=(
            "Base-N nepřijímá desetinnou čárku; zlomek musíš nejdřív vynásobit 2^n.",
            "Počet bitů za čárkou je n. Tady 16 = 2^4, proto 0,1101, ne 0,01101.",
            "Násobení musí dát celé číslo. Pro 0,1₁₀ je binární zápis nekonečný.",
        ),
        source="1a VYUKA s. 8-12; 1a PRE_READ s. 3-4; manuál fx-991EX s. 23",
    ),
    Example(
        code="10",
        title="Huffmanova délka a entropie",
        promise="Průměrnou délku Huffmanova kódu spočítej jako vážený součet; entropii jako záporný součet p·log2 p.",
        mode="Calculate",
        cases=(
            Case(
                label="Průměrná délka kódu",
                screen_expr="0.4×1 + 0.2×2 + 0.25×3 + 0.15×3",
                expression="0,4×1 + 0,2×2 + 0,25×3 + 0,15×3",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("0", "dot", "4", "mul", "1", "add", "0", "dot", "2", "mul", "2"),
                         "0.4×1+0.2×2", "Dvě nejčastější délky: 0,4×1 a 0,2×2."),
                    Step(("add", "0", "dot", "2", "5", "mul", "3", "add", "0", "dot", "1", "5", "mul", "3"),
                         "0.4×1+0.2×2\n+0.25×3+0.15×3", "Přidej zbylé dvě vážené délky."),
                    Step(("eq",), "2", "Průměrná délka je 2 bity na znak."),
                ),
                result="2",
                exact="2,000000000",
                answer="2 bity na znak",
            ),
            Case(
                label="Entropie",
                screen_expr="−(0.4 log2 0.4 + 0.2 log2 0.2\n+ 0.25 log2 0.25 + 0.15 log2 0.15)",
                expression="−(0,4 log2 0,4 + 0,2 log2 0,2 + 0,25 log2 0,25 + 0,15 log2 0,15)",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("0", "dot", "4", "mul", "log", "2", "SHIFT", "rparen", "0", "dot", "4", "rparen", "eq"),
                         "−0.528771238", "log(2, 0.4) je záporný."),
                    Step(("add", "0", "dot", "2", "mul", "log", "2", "SHIFT", "rparen", "0", "dot", "2", "rparen", "eq"),
                         "−0.9931568569", "Přidej člen pro p = 0.2."),
                    Step(("add", "0", "dot", "2", "5", "mul", "log", "2", "SHIFT", "rparen", "0", "dot", "2", "5", "rparen", "eq"),
                         "−1.493156857", "Přidej člen pro p = 0.25."),
                    Step(("add", "0", "dot", "1", "5", "mul", "log", "2", "SHIFT", "rparen", "0", "dot", "1", "5", "rparen", "eq"),
                         "−1.903701696", "Přidej poslední člen pro p = 0.15."),
                    Step(("ans", "mul", "lparen", "minus", "1", "rparen", "eq"),
                         "1.903701696", "Součet je záporný; přepiš ho na kladnou entropii."),
                ),
                result="1.903701696",
                exact="1,903701696057348",
                answer="1,9037 bitu na znak",
            ),
        ),
        traps=(
            "Entropie není průměrná délka: 1,9037 je dolní mez. Zadané délky dávají 2,0; optimální Huffman 1,95.",
            "log na kalkulačce je desítkový; log2 p zadej jako log(2, p).",
            "Váhy musí dávat 1. Když vynecháš znak, entropie i průměr vyjdou špatně.",
        ),
        source="4a VYUKA s. 25; 4a PRE_READ s. 5",
    ),
    Example(
        code="11",
        title="Modulární aritmetika",
        promise="Klávesa mod není: kalkulačka má konečnou přesnost. Vyděl, odečti celou část a zbytek dopočítej; rozdíl zaokrouhli.",
        mode="Calculate",
        cases=(
            Case(
                label="3^13 mod 7",
                screen_expr="Ans×7",
                expression="3^13 − 7×227760",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("3", "xbox", "1", "3", "eq"), "1594323", "Mocnina; vejde se na displej."),
                    Step(("ans", "div", "7", "eq"), "227760.4286", "Displej 10 číslic; Ans drží 15."),
                    Step(("ans", "sub", "2", "2", "7", "7", "6", "0", "eq"),
                         "0.428571429", "Odečti celou část 227760."),
                    Step(("ans", "mul", "7", "eq"), "3.000000003",
                         "×7; displej ukáže 3.000000003, zbytek je 3."),
                ),
                result="3.000000003",
                exact="3",
                answer="3^13 ≡ 3 (mod 7); displej 3.000000003",
            ),
            Case(
                label="2^10 mod 1000",
                expression="2^10 − 1000×1",
                steps=(
                    Step(("MENU", "1"), "Math", "Vstup do Calculate."),
                    Step(("2", "xbox", "1", "0", "eq"), "1024", "Mocnina je 1024."),
                    Step(("ans", "sub", "1", "0", "0", "0", "mul", "1", "eq"),
                         "24", "Odečti násobek modulu: 1024 − 1000."),
                ),
                result="24",
                exact="24",
                answer="2^10 ≡ 24 (mod 1000)",
            ),
        ),
        traps=(
            "Kalkulačka nemá klávesu mod ani funkci zbytku; po dělení odečti celou část.",
            "3.000000003 není jiný zbytek: 3/7 se na 15 míst nevejde. Přesně 3^13 = 7×227760 + 3.",
            "3^13 se ještě vejde přesně. U velkých exponentů mocnina přeteče; použij square-and-multiply a redukuj modulo po každém kroku.",
        ),
        source="5b VYUKA s. 3–9; 5b PRE_READ s. 2–6",
    ),
)


PRACTICE: dict[str, "Practice"] = {}


@dataclass(frozen=True)
class Practice:
    parts: tuple[str, ...]
    answers: tuple[str, ...]
    steps: tuple[str, ...]


THEORY_TOC: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("1a", "Čísla a numerické datové typy", (
        "Poziční soustava", "Převody", "Zlomky a záporné mocniny",
        "Uložení celých čísel", "Semilogaritmický tvar a REAL")),
    ("1b", "Algoritmy a výpočetní složitost", (
        "Algoritmus, ne program", "Selection sort (třídění přímým výběrem)",
        "Jak se počítá složitost", "Růst a jeho důsledky")),
    ("2a", "Datové struktury", (
        "Pole a spojový seznam", "Spojový seznam v Pythonu", "Zásobník a fronta",
        "Množina, bitset a hešovací tabulka", "Rozhodovací tabulka")),
    ("2b", "Pole a operace na něm", (
        "Co je pole", "Adresní aritmetika", "Statické a dynamické pole",
        "Operace a jejich složitost", "Vkládání do setříděné části",
        "Kdy pole nepoužít", "Dvourozměrné pole")),
    ("3a", "Výroková logika", (
        "Výrok, spojky, formule", "Tautologie, splnitelnost, kontradikce",
        "Zákony, které se vyplatí znát", "UDNF a UKNF: tabulka se přepíše na formuli",
        "Booleovy funkce a hradla")),
    ("3b", "Stromy I", (
        "Co je strom", "Binární strom a jeho uložení", "Procházení stromu",
        "Binární vyhledávací strom (BST)", "Vyvážené stromy",
        "Kde se stromy používají")),
    ("4a", "Halda a Huffmanovo kódování", (
        "Binární halda", "Operace na haldě", "Halda v Pythonu",
        "Huffmanovo kódování", "Stavba Huffmanova stromu",
        "Dekódování a složitost")),
    ("4b", "Gramatiky a parsovací stromy", (
        "Gramatika a derivace", "Levá a pravá derivace", "Strom derivace",
        "Nejednoznačnost a prioritní pravidla", "Bezkontextové gramatiky",
        "Abstraktní syntaktický strom")),
    ("5a", "Grafy", (
        "Co je graf", "Stupeň vrcholu a cesty", "Reprezentace grafu",
        "Prohledávání do šířky a do hloubky", "Nejkratší cesty",
        "Minimální kostra", "Kdy je lepší matice a kdy seznam")),
    ("5b", "Modulární aritmetika a RSA", (
        "Modulární aritmetika", "Inverzní prvek a rozšířený Eukleidův algoritmus",
        "Malá Fermatova věta", "RSA", "RSA v praxi",
        "Diskrétní logaritmus a Diffie-Hellman")),
    ("6a", "Konečné automaty", (
        "Konečný automat", "Přijímající automat", "Mealyho a Mooreův automat",
        "Aho-Corasick: trie", "Zpětné hrany", "Vyhledávání v textu",
        "Složitost")),
    ("6b", "Třídy složitosti", (
        "Rozhodovací a optimalizační úloha", "Třída P", "Třída NP a certifikát",
        "Převoditelnost a NP-těžkost", "NP-úplnost",
        "Příklady a strategie u zkoušky")),
)

PRACTICE = {
    "1": Practice(
        parts=("Převeď 2A7_16 do desítkové a dvojkové soustavy.",
               "Převeď 100101_2 do osmičkové a šestnáctkové soustavy."),
        answers=("679; 1010100111_2", "45_8; 25_16"),
        steps=("MENU 3, HEX, 2 (-) 7 =, DEC, BIN",
               "BIN, 100101 =, OCT, HEX"),
    ),
    "2": Practice(
        parts=("Sečti 1101_2 + 1001_2. Výsledek nech v binární soustavě.",
               "Sečti 2A_16 + 3F_16. Výsledek zapiš hexadecimálně."),
        answers=("10110_2 = 22_10", "69_16 = 105_10"),
        steps=("MENU 3, BIN, 1101 + 1001 =",
               "HEX, 2 (-) + 3 tan ="),
    ),
    "3": Practice(
        parts=("Zapiš −37 jako 32bitový dvojkový doplněk a jako dolní bajt.",
               "Zapiš −1 jako dolní bajt 32bitového dvojkového doplňku."),
        answers=("FFFFFFDB; dolní bajt DB", "dolní bajt FF"),
        steps=("MENU 3, DEC, (-) 3 7 =, HEX, OPTN 3, tan, tan, =",
               "MENU 3, DEC, (-) 1 =, HEX, OPTN 3, tan, tan, ="),
    ),
    "4": Practice(
        parts=("Vypočítej 2^60.", "Vypočítej 30!."),
        answers=("1 152 921 504 606 846 976", "265 252 859 812 191 058 636 308 480 000 000"),
        steps=("2 x□ 60 =", "30 SHIFT x^-1 ="),
    ),
    "5": Practice(
        parts=("Při 1 µs na operaci spočítej, kolik dní trvá n^2 pro n = 10^8.",
               "Kolik sekund trvá n log2 n pro n = 10^8?"),
        answers=("115 740,7 dne", "2 657,5 s"),
        steps=("(1×10^8)^2 ÷ (86400×1×10^6) =",
               "log(2,1×10^8)×1×10^8 ÷ 1×10^6 ="),
    ),
    "6": Practice(
        parts=("Prvek A[7], báze 3000, velikost prvku 8 B. Jaká je adresa?",
               "A[2][3], po řádcích (row-major), m = 6, báze 3000, velikost 8 B. Jaká je adresa?"),
        answers=("3056", "3120"),
        steps=("3000+7×8=", "3000+(2×6+3)×8="),
    ),
    "7": Practice(
        parts=("M = {0,2,9,12}, N = {2,3,12}. Urči M ∩ N a zapiš je hexadecimálně.",
               "Jaký je dekadický součet bitů množiny M = {0,2,9,12}?"),
        answers=("{2,12} = 4100 = 00001004_16", "4613"),
        steps=("4613 OPTN 3 4108 =, HEX", "1+4+512+4096="),
    ),
    "8": Practice(
        parts=("Dokonale vyvážený strom má 63 uzlů. Urči výšku a počet listů.",
               "Dokonale vyvážený strom má 2 097 151 uzlů. Urči výšku a počet listů."),
        answers=("h = 5; listů 32", "h = 20; listů 1 048 576"),
        steps=("log(2,64)-1 = a 2^5 =", "log(2,2097152)-1 = a 2^20 ="),
    ),
    "10": Practice(
        parts=("Kódy mají délky 1, 2, 3, 3 a pravděpodobnosti 0,5; 0,25; 0,15; 0,1. Spočítej průměrnou délku.",
               "Pro stejné rozdělení spočítej entropii."),
        answers=("1,75 bitu", "1,742737649 bitu"),
        steps=("0.5×1+0.25×2+0.15×3+0.1×3 =",
               "(0.5 log(2,0.5)+0.25 log(2,0.25)+0.15 log(2,0.15)+0.1 log(2,0.1))×(−1) ="),
    ),
    "11": Practice(
        parts=("Vypočítej 5^11 mod 13.", "Vypočítej 7^8 mod 100."),
        answers=("8", "1"),
        steps=("5 x□ 11 = ÷ 13 =, odečti celou část, ×13 =, displej 8.00000006 → 8",
               "7 x□ 8 = ÷ 100 =, odečti celou část, ×100 ="),
    ),
}
