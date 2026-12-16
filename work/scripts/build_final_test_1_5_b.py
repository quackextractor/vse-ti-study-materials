# -*- coding: utf-8 -*-
"""Build the days 1-5 final test variant B and its answer key (4EK153).

Both PDFs (16-finalni-test-dny1-5-B.pdf and 16-finalni-test-dny1-5-B-reseni.pdf)
are rendered from the single source of truth META + TASKS below. Every
task/item carries a topic tag and a point value; the script asserts the total
is exactly 60 and that only topics 1a-5b are covered.
"""
from xml.sax.saxutils import escape

from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, Spacer, PageBreak

from build_test import P, OUT
from final_test_common import (header, mc_item, item, lines, drawing_box,
                               code_box, grid_table, truth_table, key_item,
                               key_p, rubric, column_widths, render_doc)


def C(text):
    """Inline monospace token (escaped for Paragraph markup)."""
    return f'<font name="DVM" size="8.6">{escape(text)}</font>'


META = {
    "title": "Závěrečný test – dny 1–5 (varianta B)",
    "minutes": 60,
    "maximum": 60,
    "task_count": 7,
}

# Shared sample solution for Task 4. This exact constant is rendered in the
# answer key and imported by the checker; keep it a single source of truth.
KEY_CODE = (
    "def pocet_pari(A, c):\n"
    "    pocty = {}\n"
    "    vysledek = 0\n"
    "    for x in A:\n"
    "        vysledek += pocty.get(c - x, 0)\n"
    "        pocty[x] = pocty.get(x, 0) + 1\n"
    "    return vysledek"
)

TASKS = [
    # ------------------------------------------------------------------ 1
    {
        "id": 1,
        "kind": "mc",
        "title": "Uzavřené otázky",
        "points": 8,
        "topic": None,
        "intro": "V každé podotázce vyberte právě jednu správnou odpověď.",
        "items": [
            {
                "label": "a", "topic": "1a", "points": 1,
                "question": "Jakou hodnotu má v 8bitovém dvojkovém doplňku "
                            "bitový vzor " + C("1000 0000") + "?",
                "options": ["−127", "0", "−128", "128"],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "b", "topic": "1b", "points": 1,
                "question": "Která z funkcí roste asymptoticky nejpomaleji?",
                "options": ["log n", "n log n", "n²", "2^n"],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "c", "topic": "2a", "points": 1,
                "question": "Která vlastnost je vhodná pro dobrou hashovací "
                            "funkci?",
                "options": [
                    "Pro různé klíče vrací vždy stejný index.",
                    "Je definována pouze pro číselné klíče.",
                    "Závisí pouze na délce tabulky.",
                    "Rozděluje klíče co nejrovnoměrněji mezi pozice.",
                ],
                "correct": "D",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "d", "topic": "3a", "points": 1,
                "question": "Která formule je ekvivalentní formuli "
                            + C("x1 ⇒ x2") + "?",
                "options": ["x1 ∨ ¬x2", "¬x1 ∨ x2", "¬x1 ∧ x2",
                            "x1 ∧ ¬x2"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "e", "topic": "3b", "points": 1,
                "question": "Do prázdného binárního vyhledávacího stromu "
                            "vložíme postupně klíče 5, 2, 8, 1, 3. Kolik má "
                            "výsledný strom listů?",
                "options": ["3", "1", "2", "4"],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "f", "topic": "4a", "points": 1,
                "question": "Která vlastnost kódů v Huffmanově kódování zaručuje "
                            "jednoznačné dekódování?",
                "options": [
                    "Kódy mají stejnou délku 2 bity.",
                    "Kódy mají sudou délku.",
                    "Kódy jsou seřazeny podle abecedy.",
                    "Žádný kód není prefixem jiného kódu.",
                ],
                "correct": "D",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "g", "topic": "5a", "points": 1,
                "question": "Která reprezentace grafu ukládá pro každý vrchol "
                            "seznam jeho sousedů?",
                "options": ["Matice sousednosti", "Matice incidence",
                            "Seznam sousedů (adjacency list)", "Seznam hran"],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "h", "topic": "5b", "points": 1,
                "question": "Jaká je hodnota Eulerovy funkce φ(15)?",
                "options": ["4", "8", "10", "14"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "id": 2,
        "kind": "short",
        "title": "Krátké výpočty",
        "points": 8,
        "topic": None,
        "items": [
            {
                "label": "a", "topic": "1a", "points": 2,
                "question": "Převeďte 2A7<sub>16</sub> do desítkové soustavy. "
                            "Uveďte postup.",
                "answer": "2A7<sub>16</sub> = 2·16<sup>2</sup> + 10·16 + 7 = "
                          "512 + 160 + 7 = <b>679</b>.",
                "rubric": "1 b za rozklad nebo postup, 1 b za výsledek 679.",
            },
            {
                "label": "b", "topic": "1a", "points": 2,
                "question": "Zapište číslo −42 v 8bitovém dvojkovém doplňku. "
                            "Uveďte postup a ověřte, že číslo lze v tomto "
                            "rozsahu reprezentovat.",
                "answer": "42 = 0010 1010; negace = 1101 0101; +1 = "
                          "<b>1101 0110</b> = <b>D6<sub>16</sub></b>. "
                          "Ověření: −128 ≤ −42 ≤ 127, číslo je v rozsahu "
                          "8bitového dvojkového doplňku.",
                "rubric": "1 b za postup a zápis, 1 b za výsledek a ověření "
                          "rozsahu.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "V setříděném poli [3, 7, 11, 15, 19, 23, 27, 31, "
                            "35] (indexy od 0) hledejte binárním hledáním "
                            "hodnotu 27. Střed intervalu se počítá jako "
                            "(l + r) // 2. Vypište hodnoty porovnaných středů "
                            "a počet porovnání.",
                "answer": "Nejprve střed index 4 (hodnota 19 &lt; 27), poté "
                          "střed index 6 (hodnota 27). Počet porovnání: "
                          "<b>2</b>.",
                "rubric": "1 b za správné hodnoty porovnaných středů (19 a 27; "
                          "indexy nejsou nutné), 1 b za počet porovnání 2.",
            },
            {
                "label": "d", "topic": "2b", "points": 2,
                "question": "Matice A typu int (4 B) je uložena po řádcích, má "
                            "5 sloupců a indexuje se od 0. Základní adresa "
                            "(adresa prvku " + C("A[0][0]") + ") je 3000. "
                            "Jaká je adresa prvku " + C("A[3][2]") + "?",
                "answer": "A[3][2] = 3000 + (3·5 + 2)·4 = 3000 + 17·4 = "
                          "3000 + 68 = <b>3068</b>.",
                "rubric": "1 b za vzorec nebo výpočet posunu, 1 b za výsledek "
                          "3068.",
            },
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "id": 3,
        "kind": "code_analysis",
        "title": "Vysvětlení hotového programu",
        "points": 8,
        "topic": None,
        "intro": "Je dána tato funkce:",
        "code": (
            "def f(A, x):\n"
            "    l = 0\n"
            "    r = len(A) - 1\n"
            "    while l <= r:\n"
            "        m = (l + r) // 2\n"
            "        if A[m] == x:\n"
            "            return m\n"
            "        if A[m] < x:\n"
            "            l = m + 1\n"
            "        else:\n"
            "            r = m - 1\n"
            "    return -1"
        ),
        "items": [
            {
                "label": "a", "topic": "1b", "points": 3,
                "question": "Co funkce dělá a co vrací? Jakou vlastnost pole A "
                            "její správnost předpokládá?",
                "answer": "Funkce hledá prvek x v poli A a vrací index (od 0) "
                          "nalezeného prvku rovného x; u duplicit může vrátit "
                          "libovolný nalezený index. Pokud prvek v poli není, "
                          "vrací <b>−1</b>. Správnost předpokládá vzestupně "
                          "setříděné pole A.",
                "rubric": "1 b za účel a návratovou hodnotu včetně významu −1, "
                          "1 b za předpoklad vzestupně setříděného pole A, "
                          "1 b za vysvětlení hledání nebo nalezení/nenalezení "
                          "(u duplicit nemusí být první index).",
            },
            {
                "label": "b", "topic": "1b", "points": 2,
                "question": "Určete časovou složitost v nejhorším případě "
                            "v závislosti na n = len(A) a paměťovou složitost "
                            "navíc. Zdůvodněte.",
                "answer": "Časová složitost <b>O(log n)</b> – v každé iteraci "
                          "se interval přibližně zmenší na polovinu, počet "
                          "iterací je proto O(log n). Paměťová složitost navíc "
                          "<b>O(1)</b> – používají se jen pomocné proměnné "
                          "l, r a m.",
                "rubric": "1 b za časovou složitost O(log n), 1 b za paměťovou "
                          "složitost O(1) včetně zdůvodnění.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "Vysvětlete, proč se interval v každé iteraci zmenší "
                            "přibližně na polovinu. Zaměřte se na význam větve "
                            + C("if A[m] < x: l = m + 1") + " a větve "
                            + C("else: r = m - 1") + ".",
                "answer": "Pole A je vzestupně setříděné. Je-li A[m] &lt; x, "
                          "pak všechny prvky na indexech menších nebo rovných "
                          "m jsou menší než x, takže hledaný prvek může ležet "
                          "jen vpravo a interval se zmenší nastavením "
                          "l = m + 1. Ve větvi else (A[m] &gt; x) jsou naopak "
                          "všechny prvky vpravo od m větší než x, proto se "
                          "nastaví r = m - 1. Při A[m] == x funkce vrací m. "
                          "Interval se tak vždy zkrátí nejvýše na polovinu.",
                "rubric": "1 b za význam obou větví a předpoklad vzestupně "
                          "setříděného pole, 1 b za zdůvodnění zmenšení "
                          "intervalu na polovinu (invariant správnosti).",
            },
            {
                "label": "d", "topic": "1b", "points": 1,
                "question": "Jakou hodnotu funkce vrátí pro "
                            + C("A = [2, 4, 6, 8]") + " a " + C("x = 5") + "?",
                "answer": "Vrátí <b>−1</b>: nejprve m = 1 (A[1] = 4 &lt; 5, "
                          "proto l = 2), potom m = 2 (A[2] = 6 &gt; 5, proto "
                          "r = 1); interval je prázdný a prvek 5 v poli není.",
                "rubric": "1 b za hodnotu −1.",
            },
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "id": 4,
        "kind": "own_algo",
        "title": "Vlastní algoritmus",
        "points": 10,
        "topic": "1b",
        "box_label": "Sem pište řešení (Python / pseudokód):",
        "items": [
            {
                "label": None, "topic": "1b", "points": 10,
                "question": "Napište funkci " + C("pocet_pari(A, c)") + ", "
                            "která spočítá počet dvojic indexů i &lt; j "
                            "takových, že A[i] + A[j] = c. Pole může obsahovat "
                            "záporná čísla a duplicity. Určete časovou a "
                            "paměťovou složitost.",
                "examples": C("[1, 2, 3, 4]") + ", c = 5 → 2; &nbsp; "
                            + C("[2, 2, 2]") + ", c = 4 → 3; &nbsp; "
                            + C("[1, 2]") + ", c = 7 → 0",
            },
        ],
        "answer_intro": "Funkce vrací počet dvojic indexů i &lt; j takových, že "
                        "A[i] + A[j] = c (pro [1, 2, 3, 4] a c = 5 vrátí 2, "
                        "pro [2, 2, 2] a c = 4 vrátí 3, pro [1, 2] a c = 7 "
                        "vrátí 0; pro prázdné nebo jednoprvkové pole vrátí 0).",
        "sample_code": KEY_CODE,
        "accepted": "řešení s hashovací tabulkou počtů (průměrně O(n) čas, "
                    "O(n) paměť navíc), alternativa s tříděním a dvěma ukazateli "
                    "(O(n log n) čas, O(1) nebo O(n) paměť navíc) a řešení dvěma "
                    "cykly přes všechny dvojice (O(n²) čas, O(1) paměť navíc).",
        "rubric_algo": "5 b za správný a úplný algoritmus, který počítá dvojice "
                       "indexů i &lt; j, správně zvládá duplicity a záporná čísla "
                       "a pro prázdné nebo jednoprvkové pole vrací 0.",
        "rubric_complexity": "3 b za správně určenou složitost předloženého řešení: "
                             "2 b za časovou a 1 b za paměťovou složitost; plný "
                             "počet i za správnou složitost přijímaného řešení "
                             "O(n), O(n log n) nebo O(n²), pokud je správně určena "
                             "a zdůvodněna.",
        "rubric_edges": "2 b za ošetření okrajových případů a shodu s příklady "
                        "(prázdné nebo jednoprvkové pole, duplicity, záporná "
                        "čísla).",
        "rubric_verbal": "slovní řešení bez kódu nebo pseudokódu získá nejvýše 4 "
                         "z 10 b (nejvýše 3 b za popsaný algoritmus a nejvýše 1 b "
                         "za složitost).",
    },
    # ------------------------------------------------------------------ 5
    {
        "id": 5,
        "kind": "logic_trees",
        "title": "Logika a stromy",
        "points": 8,
        "topic": None,
        "bst_box_label": "Sem nakreslete výsledný BST:",
        "items": [
            {
                "label": "a", "topic": "3a", "points": 4, "kind": "truth",
                "question": "Doplňte pravdivostní tabulku pro f = (x1 ∧ ¬x2) ∨ "
                            "(¬x1 ∧ x3) a zapište UDNF.",
                "truth_values": [0, 1, 0, 1, 1, 1, 0, 0],
                "answer": "Tabulka f pro řádky 000 až 111: <b>0, 1, 0, 1, 1, 1, "
                          "0, 0</b>. UDNF (mintermy 001, 011, 100, 101; pořadí "
                          "mintermů může být jiné): <b>¬x1¬x2x3 ∨ ¬x1x2x3 ∨ "
                          "x1¬x2¬x3 ∨ x1¬x2x3</b>.",
                "rubric": "2 b za správnou tabulku, 2 b za správný UDNF (1 b při "
                          "jedné chybě v mintermu); zjednodušený tvar bez všech "
                          "čtyř mintermů ztrácí body za UDNF.",
            },
            {
                "label": "b", "topic": "3b", "points": 3, "kind": "bst",
                "question": "Do prázdného BST vložte postupně 8, 3, 10, 1, 6, "
                            "14, 4, 7. Nakreslete výsledný strom, určete výšku "
                            "(počet hran na nejdelší cestě z kořene do listu) "
                            "a vypište inorder.",
                "insert_values": [8, 3, 10, 1, 6, 14, 4, 7],
                "answer": "Kořen 8; levý podstrom 3 s dětmi 1 a 6 (6 má levé "
                          "dítě 4 a pravé dítě 7); pravý podstrom 10 s pravým "
                          "dítětem 14. Výška (počet hran) = <b>3</b>; inorder: "
                          "<b>1, 3, 4, 6, 7, 8, 10, 14</b>.",
                "rubric": "1 b za správný strom, 1 b za správný inorder, 1 b za "
                          "správnou výšku 3.",
            },
            {
                "label": "c", "topic": "3b", "points": 1, "kind": "plain",
                "question": "Dokonalý binární strom má 63 uzlů. Určete jeho výšku "
                            "(počet hran) a počet listů.",
                "answer": "63 = 2<sup>h+1</sup> − 1, tedy h + 1 = 6 a h = "
                          "<b>5</b> (počet hran); počet listů je 2<sup>h</sup> = "
                          "<b>32</b>.",
                "rubric": "1 b za obě hodnoty správně (h = 5 i 32 listů).",
            },
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "id": 6,
        "kind": "graph",
        "title": "Grafy",
        "points": 8,
        "topic": "5a",
        "vertices": ["A", "B", "C", "D", "E", "F"],
        "edges": [
            ("A", "B", 4), ("A", "C", 5), ("B", "C", 2), ("B", "D", 6),
            ("C", "D", 1), ("C", "E", 6), ("D", "E", 7), ("D", "F", 2),
            ("E", "F", 3),
        ],
        "intro": "Je dán neorientovaný vážený graf:",
        "edge_note": "Zápis {X, Y, w} označuje neorientovanou hranu mezi vrcholy X a Y "
                     "s váhou w.",
        "conventions": "Sousedy vrcholů zpracovávejte v abecedním pořadí. BFS i DFS "
                       "váhy hran ignorují; BFS používá frontu, DFS je rekurzivní "
                       "preorder a zaznamenejte pořadí prvního navštívení vrcholu.",
        "items": [
            {
                "label": "a", "topic": "5a", "points": 2,
                "question": "Zapište pořadí vrcholů při průchodu BFS z vrcholu D "
                            "a při průchodu DFS z vrcholu D.",
                "answer": "BFS: <b>D, B, C, E, F, A</b>; DFS: <b>D, B, A, C, "
                          "E, F</b>.",
                "rubric": "1 b za správné pořadí BFS, 1 b za správné pořadí DFS "
                          "(abecední pořadí sousedů, rekurzivní preorder DFS).",
            },
            {
                "label": "b", "topic": "5a", "points": 3,
                "question": "Určete Dijkstrovým algoritmem vzdálenosti všech "
                            "vrcholů z vrcholu D. Uveďte postup a předchůdce.",
                "answer": "Vzdálenosti z D: <b>D = 0, C = 1, F = 2, B = 3, "
                          "E = 5, A = 6</b>. Předchůdci: C ← D, F ← D, B ← C, "
                          "E ← F, A ← C (cesty D–C, D–F, D–C–B, D–F–E, "
                          "D–C–A). Průběh: D = 0; z D: B = 6, C = 1, E = 7, "
                          "F = 2; z C: B přes C = 3 (zlepšeno), A = 6, "
                          "E přes C = 7 (beze změny); z F: E přes F = 5 "
                          "(zlepšeno); z B: A přes B = 7 (horší); z A a E se "
                          "již nic nezlepší.",
                "rubric": "2 b za konečné vzdálenosti (1 b za D, C, F, B; 1 b za "
                          "E, A), 1 b za postup nebo předchůdce.",
            },
            {
                "label": "c", "topic": "5a", "points": 3,
                "question": "Určete hrany minimální kostry grafu a její celkovou "
                            "cenu.",
                "answer": "Hrany kostry: <b>C–D (1), B–C (2), D–F (2), "
                          "E–F (3), A–B (4)</b>; cena <b>1 + 2 + 2 + 3 + 4 = "
                          "12</b>. Kruskal vyřadí hrany A–C (5), B–D (6), "
                          "C–E (6), D–E (7) jako cykly.",
                "rubric": "2 b za správnou množinu hran kostry, 1 b za cenu 12.",
            },
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "id": 7,
        "kind": "days15",
        "title": "Témata dnů 1–5",
        "points": 10,
        "topic": None,
        "huffman_box_label": "Sem nakreslete Huffmanův strom:",
        "frequencies": [("A", 5), ("B", 4), ("C", 3), ("D", 2), ("E", 1)],
        "items": [
            {
                "label": "a", "topic": "4a", "points": 3, "kind": "huffman",
                "question": "Pro frekvence A: 5, B: 4, C: 3, D: 2, E: 1 "
                            "sestrojte Huffmanův strom (levý syn = 0, pravý syn "
                            "= 1). Do tabulky zapište kódy symbolů a celkovou "
                            "délku zprávy v bitech.",
                "answer": "Jeden platný strom (kořen 15): levý podstrom uzel 6 "
                          "(levý syn C, pravý syn uzel 3 s levým synem D a "
                          "pravým synem E), pravý podstrom uzel 9 (levý syn B, "
                          "pravý syn A). Kódy: A (5) s kódem <b>11</b>, "
                          "B (4) s kódem <b>10</b>, C (3) s kódem <b>00</b>, "
                          "D (2) s kódem <b>010</b>, E (1) s kódem <b>011</b>. "
                          "Cena: 5·2 + 4·2 + 3·2 + 2·3 + 1·3 = <b>33 bitů</b> "
                          "(pevný 3bitový kód by dal 15·3 = 45 bitů). Jiný "
                          "platný kód vzniklý záměnou levého a pravého syna v "
                          "libovolném uzlu nebo jiný optimální prefixový kód s "
                          "délkami A, B, C = 2 a D, E = 3 je také správně, "
                          "celková cena musí být 33 bitů.",
                "rubric": "2 b za platný prefixový kód a strom konzistentní s "
                          "frekvencemi a délkami (přijměte záměny synů a "
                          "optimální kódy s délkami A, B, C = 2 a D, E = 3), "
                          "1 b za celkovou cenu 33 bitů s výpočtem.",
            },
            {
                "label": "b", "topic": "4b", "points": 2,
                "question": "Gramatika má pravidlo S → S a | S b | c (a, b, c "
                            "jsou terminální symboly). Odstraňte levou rekurzi a "
                            "zapište ekvivalentní gramatiku.",
                "answer": "S → c S', S' → a S' | b S' | ε. Libovolný nový "
                          "pomocný neterminál (např. X místo S') je přijatelný, "
                          "mezery nejsou podstatné; přijatelný je i ekvivalentní "
                          "zápis S → c | c T, T → a T | b T | a | b.",
                "rubric": "2 b za plně ekvivalentní gramatiku bez levé rekurze, "
                          "1 b částečně (chybí jedna větev nebo základní "
                          "alternativa, případně jen myšlenka přepisu).",
            },
            {
                "label": "c", "topic": "5b", "points": 2,
                "question": "V RSA jsou dána p = 7, q = 11, e = 7. Určete n, "
                            "φ(n) a soukromý exponent d.",
                "answer": "n = p·q = 7·11 = <b>77</b>; φ(n) = (p − 1)(q − 1) = "
                          "6·10 = <b>60</b>; d = <b>43</b>, protože "
                          "7·43 = 301 ≡ 1 (mod 60) (rozšířený Eukleidův "
                          "algoritmus: 1 = 2·60 − 17·7, tedy d ≡ −17 ≡ 43 "
                          "(mod 60)).",
                "rubric": "1 b za n a φ(n), 1 b za d s ověřením 7·d ≡ 1 "
                          "(mod 60).",
            },
            {
                "label": "d", "topic": "2a", "points": 3, "line_count": 5,
                "question": "Vysvětlete rozdíl mezi odděleným řetězením a "
                            "otevřeným adresováním při řešení kolizí v hashovací "
                            "tabulce. U každé metody uveďte jednu výhodu a jednu "
                            "nevýhodu.",
                "answer": "Oddělené řetězení ukládá položky se stejným indexem "
                          "h(k) do řetězce (např. spojového seznamu) v dané "
                          "přihrádce; otevřené adresování ukládá všechny položky "
                          "přímo do pole tabulky a při kolizi zkouší jiné pozice "
                          "podle sondovací posloupnosti. Výhoda řetězení: "
                          "jednoduché mazání a tabulka může mít faktor zaplnění "
                          "i větší než 1. Nevýhoda řetězení: potřebuje další "
                          "paměť na ukazatele a uzly a při dlouhých řetězcích "
                          "hledání degraduje až na O(n). Výhoda otevřeného "
                          "adresování: nepotřebuje další paměť na ukazatele ani "
                          "uzly, vše je v jednom poli. Nevýhoda otevřeného "
                          "adresování: vzniká shlukování (clustering), faktor "
                          "zaplnění musí být menší než 1 a mazání vyžaduje "
                          "zvláštní značku (tombstone) nebo přeorganizování.",
                "rubric": "1 b za obě definice (0,5 b řetězení, 0,5 b otevřené "
                          "adresování), 1 b za jednu platnou výhodu u každé metody "
                          "(0,5 b za každou), 1 b za jednu platnou nevýhodu u "
                          "každé metody (0,5 b za každou).",
            },
        ],
    },
]


# ---------------------------------------------------------------- helpers
def task_heading(task):
    return f"Úloha {task['id']} — {task['title']} ({task['points']} b)"


def graph_definition(vertices, edges):
    lines_out = ["V = {" + ", ".join(vertices) + "}"]
    half = (len(edges) + 1) // 2
    parts = []
    for start in (0, half):
        chunk = edges[start:start + half]
        parts.append(", ".join(f"{{{a},{b},{w}}}" for a, b, w in chunk))
    lines_out.append("E = {" + parts[0] + ",")
    lines_out.append("     " + parts[1] + "}")
    return "\n".join(lines_out)


def graph_table(edges):
    half = (len(edges) + 1) // 2
    data = [["Hrana", "Váha", "Hrana", "Váha"]]
    for i in range(half):
        a, b, w = edges[i]
        row = [f"{a}–{b}", str(w)]
        if i + half < len(edges):
            c, d, v = edges[i + half]
            row += [f"{c}–{d}", str(v)]
        else:
            row += ["", ""]
        data.append(row)
    return grid_table(data, column_widths([42, 45, 42, 45]),
                      row_height_mm=6.2)


def huffman_table(frequencies):
    data = [["Symbol", "Frekvence", "Kód", "Délka kódu (bity)"]]
    for sym, freq in frequencies:
        data.append([sym, str(freq), "", ""])
    last = len(data)
    data.append(["Celkem bitů:", "", "", ""])
    return grid_table(
        data, column_widths([20, 25, 55, 70]), row_height_mm=6.2,
        spans=[((0, last), (2, last))],
        extra_style=[
            ("ALIGN", (0, last), (0, last), "LEFT"),
            ("LEFTPADDING", (0, last), (0, last), 4),
        ],
    )


# ---------------------------------------------------------------- validation
def validate_data():
    assert META["maximum"] == 60
    assert META["task_count"] == 7
    assert len(TASKS) == 7
    total = sum(t["points"] for t in TASKS)
    assert total == 60, f"point total is {total}, expected 60"

    expected_topics = {f"{day}{part}" for day in range(1, 6) for part in "ab"}
    topics = set()
    for task in TASKS:
        sub = sum(it["points"] for it in task["items"])
        assert sub == task["points"], (task["id"], sub, task["points"])
        for it in task["items"]:
            assert it["topic"], (task["id"], it.get("label"))
            assert it["points"] > 0
            topics.add(it["topic"])
    assert topics == expected_topics, (topics, expected_topics)
    assert not any(topic.startswith("6") for topic in topics)

    mc_items = TASKS[0]["items"]
    assert TASKS[0]["kind"] == "mc" and len(mc_items) == 8
    letters = [it["correct"] for it in mc_items]
    assert letters == list("CADBADCB"), letters
    for letter in "ABCD":
        assert 1 <= letters.count(letter) <= 3, (letter, letters)
    for it in mc_items:
        assert len(it["options"]) == 4, it["label"]
        assert len(set(it["options"])) == 4, it["label"]
        assert it["correct"] in "ABCD"
        for opt in it["options"]:
            low = opt.lower()
            assert "všechny" not in low
            assert "některé z výše" not in low
            assert "žádná z možností" not in low

    assert TASKS[3]["kind"] == "own_algo"
    assert TASKS[3]["items"][0]["points"] == 10
    assert TASKS[3]["sample_code"] == KEY_CODE
    assert TASKS[5]["kind"] == "graph"
    assert len(TASKS[5]["edges"]) == 9
    assert TASKS[6]["kind"] == "days15"
    assert dict(TASKS[6]["frequencies"]) == {"A": 5, "B": 4, "C": 3, "D": 2,
                                              "E": 1}


# ---------------------------------------------------------------- test render
def render_test_task(task):
    s = [P(task_heading(task), "task")]
    kind = task["kind"]

    if kind == "mc":
        if task.get("intro"):
            s.append(P(task["intro"], "body"))
        for it in task["items"]:
            s.append(mc_item(it["label"], it["question"], it["options"],
                             it["points"]))

    elif kind == "short":
        for it in task["items"]:
            s.append(item(it["label"], it["question"], it["points"]))
            s.extend(lines(3, gap=it.get("line_gap", 17)))

    elif kind == "code_analysis":
        s.append(P(task["intro"], "body"))
        s.append(Spacer(1, 1.5 * mm))
        s.append(code_box(task["code"]))
        s.append(Spacer(1, 2 * mm))
        for it in task["items"]:
            s.append(item(it["label"], it["question"], it["points"]))
            s.extend(lines(3, gap=it.get("line_gap", 17)))

    elif kind == "own_algo":
        it = task["items"][0]
        q = (f"{it['question']} <font color='#66727e'>({it['points']} b)</font>")
        s.append(P(q, "body"))
        s.append(P("Příklady: " + it["examples"], "small"))
        s.append(Spacer(1, 1.5 * mm))
        s.append(drawing_box(188, label=task["box_label"]))
        s.append(Spacer(1, 2 * mm))
        s.append(P("Časová složitost: __________________________________________________",
                   "body"))
        s.append(Spacer(1, 0.8 * mm))
        s.append(P("Paměťová složitost: ________________________________________________",
                   "body"))

    elif kind == "logic_trees":
        for it in task["items"]:
            s.append(item(it["label"], it["question"], it["points"]))
            if it["kind"] == "truth":
                s.append(Spacer(1, 1 * mm))
                s.append(truth_table())
                s.append(Spacer(1, 1.5 * mm))
                s.append(P("UDNF:", "body"))
                s.extend(lines(3, gap=15))
            elif it["kind"] == "bst":
                s.append(Spacer(1, 1.5 * mm))
                s.append(drawing_box(100, label=task["bst_box_label"]))
                s.append(Spacer(1, 1 * mm))
                s.append(P("Výška (počet hran): ________ &nbsp;&nbsp;&nbsp; "
                           "Inorder: ___________________________________", "body"))
            else:
                s.append(Spacer(1, 1.2 * mm))
                s.extend(lines(2, gap=15))

    elif kind == "graph":
        s.append(P(task["intro"], "body"))
        s.append(code_box(graph_definition(task["vertices"], task["edges"]),
                          font_size=8.0, leading=10.2))
        s.append(P(task["edge_note"], "body"))
        s.append(Spacer(1, 1.5 * mm))
        s.append(graph_table(task["edges"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(P(task["conventions"], "body"))
        s.append(Spacer(1, 0.5 * mm))
        ia, ib, ic = task["items"]
        s.append(item(ia["label"], ia["question"], ia["points"]))
        s.append(P("<b>BFS:</b>", "body"))
        s.extend(lines(2, gap=14))
        s.append(P("<b>DFS:</b>", "body"))
        s.extend(lines(2, gap=14))
        s.append(item(ib["label"], ib["question"], ib["points"]))
        s.extend(lines(6, gap=15.5))
        s.append(item(ic["label"], ic["question"], ic["points"]))
        s.extend(lines(4, gap=15.5))

    elif kind == "days15":
        it0 = task["items"][0]
        s.append(item(it0["label"], it0["question"], it0["points"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(drawing_box(100, label=task["huffman_box_label"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(huffman_table(task["frequencies"]))
        s.append(Spacer(1, 1.5 * mm))
        for it in task["items"][1:]:
            s.append(item(it["label"], it["question"], it["points"]))
            s.extend(lines(it.get("line_count", 3), gap=15))

    else:
        raise ValueError(kind)
    return s


# ---------------------------------------------------------------- key render
def render_key_task(task):
    s = [P(task_heading(task), "task")]
    kind = task["kind"]

    if kind == "mc":
        for it in task["items"]:
            idx = "ABCD".index(it["correct"])
            opt = it["options"][idx]
            stop = "" if opt.rstrip().endswith(".") else "."
            ans = f"Odpověď: <b>{it['correct']}) {opt}</b>{stop}"
            s.append(key_item(it["label"], ans, it["rubric"]))

    elif kind == "own_algo":
        s.append(key_p("<b>Klíč:</b> " + task["answer_intro"]))
        s.append(Spacer(1, 1 * mm))
        s.append(code_box(task["sample_code"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(key_p("<b>Přijímaná řešení:</b> " + task["accepted"]))
        s.append(rubric(task["rubric_algo"]))
        s.append(rubric(task["rubric_complexity"]))
        s.append(rubric(task["rubric_edges"]))
        s.append(rubric(task["rubric_verbal"]))

    elif kind in ("short", "code_analysis", "logic_trees", "graph",
                  "days15"):
        for it in task["items"]:
            s.append(key_item(it["label"], "Odpověď: " + it["answer"],
                              it["rubric"]))
    else:
        raise ValueError(kind)
    return s


def build_all():
    validate_data()
    OUT.mkdir(parents=True, exist_ok=True)

    test_story = header(test=True, title=META["title"], minutes=META["minutes"],
                        maximum=META["maximum"], task_count=META["task_count"])
    for i, task in enumerate(TASKS):
        if i > 0:
            test_story.append(PageBreak())
        test_story.extend(render_test_task(task))

    key_story = header(test=False, title=META["title"], minutes=META["minutes"],
                       maximum=META["maximum"], task_count=META["task_count"])
    for task in TASKS:
        if task["id"] in (4, 6):
            key_story.append(PageBreak())
        key_story.extend(render_key_task(task))

    test_path = OUT / "16-finalni-test-dny1-5-B.pdf"
    key_path = OUT / "16-finalni-test-dny1-5-B-reseni.pdf"
    render_doc(test_path, test_story, META["title"])
    render_doc(key_path, key_story, META["title"] + " – řešení")
    return test_path, key_path


if __name__ == "__main__":
    test_path, key_path = build_all()
    print("wrote", test_path)
    print("wrote", key_path)
