# -*- coding: utf-8 -*-
"""Build the comprehensive final test and its answer key (4EK153)."""
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, CondPageBreak, PageBreak,
                                Preformatted, HRFlowable)

from build_test import (OUT, S, P, item, lines, code_box, truth_table,
                        NumberedCanvas, RULE, LIGHT)

TITLE = "Závěrečný test – Teoretické základy informatiky"


def key(label, text):
    return P(f"<b>{label})</b> {text}", "key")


def header(test=True):
    s = [P("4EK153 Teoretické základy informatiky", "meta"),
         P(TITLE if test else TITLE + " – řešení a bodování", "title"),
         P("Čas: 90 minut &nbsp;|&nbsp; Maximum: 72 bodů &nbsp;|&nbsp; "
           "Pomůcky: propiska, kalkulačka (ne mobil)", "meta")]
    if test:
        s += [Spacer(1, 2 * mm),
              P("Jméno a příjmení: ____________________________________ &nbsp;&nbsp; "
                "Skupina: ________", "body")]
    s += [Spacer(1, 2 * mm), HRFlowable(width="100%", thickness=0.6, color="#12314f",
                                        spaceBefore=1, spaceAfter=4)]
    if test:
        s += [P("Pokyny: Test má 8 úloh. Pište stručně a k věci. U výpočtů uvádějte "
                "postup, nestačí jen výsledek. Algoritmy pište v Pythonu, jiném jazyce "
                "nebo pseudokódu; slovní popis nestačí.", "small")]
    return s


def t1(sol=False):
    s = [P("Úloha 1 — Čísla a kódování (8 b)", "task")]
    if sol:
        s += [key("a", "2D5<sub>16</sub> = 2·16<sup>2</sup> + 13·16 + 5 = 512 + 208 + 5 = "
                       "<b>725</b>. Body: 1 za dosazení, 1 za výsledek."),
              key("b", "42 = 0010 1010; negace = 1101 0101; +1 = <b>1101 0110</b> = "
                       "D6<sub>16</sub>. Ověření: −42 leží v rozsahu −128 až 127. "
                       "Body: 1 + 1."),
              key("c", "0,6875·2 = 1,375 → 1; 0,375·2 = 0,75 → 0; 0,75·2 = 1,5 → 1; "
                       "0,5·2 = 1,0 → 1. Výsledek <b>0,1011<sub>2</sub></b>. Body: 1 + 1."),
              key("d", "Rozsah je −128 až 127, tedy 256 hodnot. Nula má jen jedno "
                       "vyjádření, proto zbývá 255 míst pro 127 záporných a 128 "
                       "nezáporných čísel. Asymetrie vzniká tím, že nejvyšší bit "
                       "znamená −128, ne −127. Body: 1 + 1.")]
    else:
        s += [item("a", "Převeďte 2D5<sub>16</sub> do desítkové soustavy. Uveďte postup.", 2)]
        s += lines(2)
        s += [item("b", "Zapište −42 do 8bitového dvojkového doplňku. Uveďte postup a "
                        "ověřte rozsah.", 2)]
        s += lines(2)
        s += [item("c", "Převeďte 0,6875 do dvojkové soustavy pomocí násobení dvěma. "
                        "Stačí 4 bity za čárkou.", 2)]
        s += lines(2)
        s += [item("d", "Jaký je rozsah 8bitového dvojkového doplňku a proč je "
                        "asymetrický?", 2)]
        s += lines(2)
    return s


def t2(sol=False):
    s = [P("Úloha 2 — Algoritmy, složitost a pole (8 b)", "task")]
    if sol:
        s += [key("a", "Od nejrychlejšího: O(1), O(log n), O(n), O(n log n), O(n²), "
                       "O(2<sup>n</sup>). Zápis f = O(g) znamená, že od nějakého n0 "
                       "platí f(n) ≤ c·g(n) pro konstantu c. Body: 1 za pořadí, 1 za definici."),
              key("b", "Pole má indexy 0–8. Střed 4 = 16 < 23, jdeme vpravo; střed 6 = 38 "
                       "> 23, jdeme vlevo; střed 5 = 23, hotovo. Celkem <b>3 porovnání</b>. "
                       "Body: 1 za postup, 1 za počet."),
              key("c", "A[3][2] = 2000 + (3·5 + 2)·4 = 2000 + 17·4 = <b>2068</b>. "
                       "Body: 1 za dosazení, 1 za výsledek."),
              key("d", "Stabilní třídění zachová pořadí prvků se stejným klíčem. Příklad: "
                       "[(a,2), (b,1), (c,2)] setříděné podle klíče dá b, a, c. "
                       "Merge sort stabilní je, quicksort obvykle ne. Body: 1 + 1.")]
    else:
        s += [item("a", "Seřaďte složitosti od nejrychlejší: O(n²), O(log n), O(2<sup>n</sup>), "
                        "O(n), O(1), O(n log n). Co přesně znamená f = O(g)?", 2)]
        s += lines(3)
        s += [item("b", "Binárním hledáním hledejte 23 v poli [2, 5, 8, 12, 16, 23, 38, 56, 72]. "
                        "Zapište středy a počet porovnání.", 2)]
        s += lines(3)
        s += [item("c", "Pole <code>int</code> (4 B) začíná na adrese 2000. Matice má 5 sloupců "
                        "a je uložena po řádcích. Vypočtěte adresu A[3][2].", 2)]
        s += lines(2)
        s += [item("d", "Co je stabilní třídění? Uveďte příklad a jeden stabilní algoritmus.", 2)]
        s += lines(2)
    return s


def t3(sol=False):
    s = [P("Úloha 3 — Datové struktury (8 b)", "task")]
    if sol:
        s += [key("a", "Zásobník je LIFO: undo, rekurze, vyhodnocení výrazu. Fronta je FIFO: "
                       "tisková fronta, BFS, obsluha požadavků. Body: 1 + 1."),
              key("b", "Kořen 5; levý podstrom 2 (1, 3), pravý 8 (7, 9). Inorder: "
                       "<b>1, 2, 3, 5, 7, 8, 9</b>; preorder: <b>5, 2, 1, 3, 8, 7, 9</b>. "
                       "Výška 2 (počet hran). Body: 1 strom, 1 průchody, 1 výška."),
              key("c", "Průměrně O(1), nejhůř O(n). Kolize je stejný index pro dva klíče; "
                       "řeší se řetězením nebo otevřeným adresováním. Body: 1 + 1."),
              key("d", "Vložení na začátek spojového seznamu je O(1), hledání O(n). "
                       "V poli je vložení doprostřed O(n) kvůli posunu, ale přístup "
                       "na index O(1). Body: 1 + 1.")]
    else:
        s += [item("a", "Vysvětlete rozdíl mezi zásobníkem a frontou a uveďte použití.", 2)]
        s += lines(2)
        s += [item("b", "Do prázdného BST vložte 5, 2, 8, 1, 3, 7, 9. Nakreslete strom, "
                        "určete výšku a zapište inorder a preorder.", 3)]
        s += lines(3)
        s += [item("c", "Jaká je průměrná a nejhorší složitost hledání v hashovací tabulce? "
                        "Co je kolize a jak se řeší?", 2)]
        s += lines(2)
        s += [item("d", "Porovnejte vkládání a hledání ve spojovém seznamu a v poli.", 1)]
        s += lines(1)
    return s


def t4(sol=False):
    s = [P("Úloha 4 — Halda a Huffmanovo kódování (8 b)", "task")]
    if sol:
        s += [key("a", "45 na konec: [50, 30, 40, 10, 20, 35, 45]; 45 > rodič 40, "
                       "vymění se: <b>[50, 30, 45, 10, 20, 35, 40]</b>. Body: 2."),
              key("b", "Poslední 40 na kořen: [40, 30, 45, 10, 20, 35]; 40 se vymění "
                       "s větším dítětem 45: <b>[45, 30, 40, 10, 20, 35]</b>. Body: 2."),
              key("c", "Slučování: C+D=2, B+R=4, CD+BR=6, A+6=11. Kódy A=0, C=100, D=101, "
                       "B=110, R=111. Cena 5·1 + 2·3 + 2·3 + 1·3 + 1·3 = <b>23 bitů</b> "
                       "(pevný 3bitový kód by dal 33). Body: 1 kódy, 1 cena."),
              key("d", "0 100 101 0 → <b>A C D A</b>. Kód je prefixový, takže se čte "
                       "bez oddělovačů. Body: 2.")]
    else:
        s += [item("a", "Do max-haldy [50, 30, 40, 10, 20, 35] vložte 45. Zapište pole "
                        "po vložení.", 2)]
        s += lines(2)
        s += [item("b", "Z výsledné haldy odeberte maximum. Zapište pole po odebrání.", 2)]
        s += lines(2)
        s += [item("c", "Pro frekvence A 5, B 2, R 2, C 1, D 1 sestavte Huffmanův strom, "
                        "určete kódy a cenu.", 2)]
        s += lines(3)
        s += [item("d", "Dekódujte bitový řetězec 01001010 pomocí kódů z části c).", 2)]
        s += lines(2)
    return s


def t5(sol=False):
    s = [P("Úloha 5 — Gramatiky a parsování (8 b)", "task")]
    if sol:
        s += [key("a", "S ⇒ aSb ⇒ aaSbb ⇒ <b>aaabbb</b>. Gramatika generuje jazyk "
                       "{a<sup>n</sup>b<sup>n</sup> | n ≥ 0}. Body: 1 derivace, 1 jazyk."),
              key("b", "Derivační strom obsahuje všechny neterminály a pravidla včetně "
                       "ε; AST jen operátory a operandy. Příklad: (a+a)*a má derivační "
                       "strom s E, T, F a závorkami, AST jen kořen * a dvě děti. "
                       "Body: 1 + 1."),
              key("c", "Dva stromy: kořen + s pravým podstromem * dává a+(a*a); kořen * "
                       "s levým podstromem + dává (a+a)*a. Různý tvar, různý výsledek. "
                       "Body: 2."),
              key("d", "Levá rekurze nutí LL parser volat stejné pravidlo na stejném místě. "
                       "Přepis: E → T E', E' → + T E' | ε. Body: 1 problém, 1 přepis.")]
    else:
        s += [item("a", "Gramatika S → aSb | ε. Odvoďte slovo aaabbb a popište jazyk.", 2)]
        s += lines(3)
        s += [item("b", "Vysvětlete rozdíl mezi derivačním stromem a AST.", 2)]
        s += lines(2)
        s += [item("c", "Gramatika E → E + E | E * E | a. Nakreslete oba stromy pro "
                        "a + a * a a vysvětlete nejednoznačnost.", 2)]
        s += lines(3)
        s += [item("d", "Proč vadí levá rekurze LL parseru? Ukažte přepis E → E + T | T.", 2)]
        s += lines(2)
    return s


def t6(sol=False):
    s = [P("Úloha 6 — Grafy (10 b)", "task")]
    s += [P("Graf má vrcholy 1–5 a hrany s váhami: 1–2 (4), 1–3 (2), 2–4 (5), 3–4 (8), "
            "4–5 (3), 2–5 (20).", "body")]
    if sol:
        s += [key("a", "Součet stupňů je 2m, tedy sudý. Proto je počet vrcholů s lichým "
                       "stupněm sudý. Body: 2."),
              key("b", "BFS z 1: <b>1, 2, 3, 4, 5</b>. DFS se sousedy vzestupně: "
                       "<b>1, 2, 4, 3, 5</b>. Body: 3."),
              key("c", "Dijkstra: d(1)=0, d(3)=2, d(2)=4, d(4)=9 přes 2, d(5)=12 přes 4. "
                       "MST: hrany 1–3 (2), 4–5 (3), 1–2 (4), 2–4 (5), cena <b>14</b>. "
                       "Body: 2 Dijkstra, 2 MST."),
              key("d", "BFS počítá hrany v neváženém grafu, Dijkstra sčítá váhy. "
                       "Ve váženém grafu BFS nejkratší cestu nenajde. Body: 1.")]
    else:
        s += [item("a", "Co říká handshake lemma a jaký má důsledek pro liché stupně?", 2)]
        s += lines(2)
        s += [item("b", "Zapište pořadí vrcholů při BFS a při DFS z vrcholu 1 "
                        "(sousedy berte vzestupně).", 3)]
        s += lines(2)
        s += [item("c", "Určete vzdálenosti z vrcholu 1 Dijkstrovým algoritmem a cenu "
                        "minimální kostry. Uveďte hrany kostry.", 4)]
        s += lines(4)
        s += [item("d", "Proč BFS nenajde nejkratší cestu ve váženém grafu?", 1)]
        s += lines(1)
    return s


def t7(sol=False):
    s = [P("Úloha 7 — Modulární aritmetika a RSA (10 b)", "task")]
    if sol:
        s += [key("a", "84 = 2·30 + 24; 30 = 1·24 + 6; 24 = 4·6 + 0, tedy "
                       "<b>gcd(84, 30) = 6</b>. Body: 2."),
              key("b", "3·5 = 15 ≡ 1 (mod 7), takže inverze je <b>5</b>. Body: 2."),
              key("c", "n = 15, φ(15) = 8, e = 3, d = 3 (3·3 = 9 ≡ 1 mod 8). "
                       "Šifrování m = 2: c = 2<sup>3</sup> mod 15 = <b>8</b>. "
                       "Dešifrování: 8<sup>3</sup> = 512 ≡ <b>2</b> (mod 15). Body: 2 + 2."),
              key("d", "Bez φ(n) nelze snadno spočítat d. φ(n) = (p−1)(q−1), takže ho "
                       "získáme jen rozkladem n na prvočísla. Na obtížnosti faktorizace "
                       "stojí bezpečnost RSA. Body: 2.")]
    else:
        s += [item("a", "Euklidovým algoritmem určete gcd(84, 30). Zapište kroky.", 2)]
        s += lines(2)
        s += [item("b", "Určete inverzní prvek k 3 modulo 7.", 2)]
        s += lines(1)
        s += [item("c", "RSA s p = 3, q = 5, e = 3. Určete n, φ(n), d. Zašifrujte m = 2 "
                        "a výsledek dešifrujte.", 4)]
        s += lines(4)
        s += [item("d", "Na čem stojí bezpečnost RSA? Proč nestačí znát n a e?", 2)]
        s += lines(2)
    return s


def t8(sol=False):
    s = [P("Úloha 8 — Logika, automaty a složitost (12 b)", "task")]
    if sol:
        s += [key("a", "f = 1 pro 001, 011, 100, 101, 111. UDNF: ¬x1¬x2x3 ∨ ¬x1x2x3 ∨ "
                       "x1¬x2¬x3 ∨ x1¬x2x3 ∨ x1x2x3. Zjednodušeně x3 ∨ (x1 ∧ ¬x2). "
                       "Body: 2 tabulka, 1 UDNF."),
              key("b", "Stavy q0 (sudý, počáteční a koncový) a q1 (lichý); jednička "
                       "prohazuje, nula nechává. Slovo 1011 má tři jedničky, skončí v q1, "
                       "tedy <b>není přijato</b>. Body: 2 automat, 1 slovo."),
              key("c", "V textu ushers se vypíše <b>she</b> (znaky 2–4) a přes fail hranu "
                       "i <b>he</b> (3–4); na konci textu se vypíše <b>hers</b> (3–6). "
                       "Body: 3."),
              key("d", "P = úlohy řešitelné v polynomiálním čase. NP = úlohy, jejichž "
                       "řešení lze v polynomiálním čase ověřit. NP-úplná úloha je v NP "
                       "a každá úloha z NP se na ni převádí; příklad SAT. Body: 3.")]
    else:
        s += [P("<b>a)</b> Doplňte pravdivostní tabulku pro f = (x1 ∧ ¬x2) ∨ x3 "
                "a zapište UDNF. <font color='#66727e'>(3 b)</font>", "body"),
              Spacer(1, 1 * mm), truth_table(), Spacer(1, 1 * mm), P("UDNF: ", "body")]
        s += lines(2)
        s += [item("b", "Sestrojte DFA přijímající slova nad {0, 1} se sudým počtem "
                        "jedniček. Je slovo 1011 přijato?", 3)]
        s += lines(3)
        s += [item("c", "Aho-Corasick se vzory {he, she, his, hers}. Jaké výskyty najde "
                        "v textu „ushers“ a v jakém pořadí?", 3)]
        s += lines(2)
        s += [item("d", "Vysvětlete P, NP a NP-úplnost. Uveďte příklad NP-úplné úlohy.", 3)]
        s += lines(3)
    return s


def build(path, test=True):
    doc = BaseDocTemplate(str(path), pagesize=A4,
                          leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=16 * mm, bottomMargin=17 * mm,
                          title=TITLE if test else TITLE + " – řešení",
                          author="4EK153")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame])])
    story = header(test)
    for i, task in enumerate((t1, t2, t3, t4, t5, t6, t7, t8)):
        if test and i == 7:
            story += [PageBreak()]
        elif i:
            story += [CondPageBreak(48 * mm)]
        story += task(not test)
    doc.build(story, canvasmaker=NumberedCanvas)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    build(OUT / "15-finalni-test.pdf", test=True)
    build(OUT / "15-finalni-test-reseni.pdf", test=False)
    print("wrote", OUT / "15-finalni-test.pdf")
    print("wrote", OUT / "15-finalni-test-reseni.pdf")
