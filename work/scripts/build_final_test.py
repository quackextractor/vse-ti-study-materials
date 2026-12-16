# -*- coding: utf-8 -*-
"""Build the comprehensive final test (all 12 topics) and its answer key.

Both PDFs (15-finalni-test.pdf and 15-finalni-test-reseni.pdf) are rendered
from the single source of truth META + TASKS below. Every task/item carries a
topic tag and a point value; the script asserts the total is exactly 60.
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
    "title": "Závěrečný test",
    "minutes": 60,
    "maximum": 60,
    "task_count": 7,
}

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
                "question": "Která hodnota leží mimo rozsah 8bitového dvojkového doplňku?",
                "options": ["−128", "−1", "128", "0"],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "b", "topic": "1b", "points": 1,
                "question": "Které tvrzení definuje zápis f = O(g)?",
                "options": [
                    "Existují kladné konstanty c a n<sub>0</sub> tak, že "
                    "f(n) ≤ c·g(n) pro všechna n ≥ n<sub>0</sub>.",
                    "Existují kladné konstanty c a n<sub>0</sub> tak, že "
                    "f(n) ≥ c·g(n) pro všechna n ≥ n<sub>0</sub>.",
                    "Existuje konstanta c &gt; 0 tak, že f(n) = c·g(n) pro "
                    "všechna přirozená n.",
                    "Existují kladné konstanty c a n<sub>0</sub> tak, že "
                    "g(n) ≤ c·f(n) pro všechna n ≥ n<sub>0</sub>.",
                ],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "c", "topic": "2a", "points": 1,
                "question": "Která datová struktura nabízí průměrné vyhledání prvku "
                            "podle klíče v čase O(1)?",
                "options": [
                    "Jednosměrný spojový seznam",
                    "Neuspořádané pole",
                    "Zásobník",
                    "Hashovací tabulka",
                ],
                "correct": "D",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "d", "topic": "2b", "points": 1,
                "question": "Matice A typu int (4 B) je uložena po řádcích, má 4 sloupce "
                            "a indexuje se od 0. Základní adresa je 1000. Jaká je adresa "
                            "prvku " + C("A[2][1]") + "?",
                "options": ["1024", "1036", "1032", "1040"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "e", "topic": "3a", "points": 1,
                "question": "Která formule je tautologie (pravdivá pro každé ohodnocení "
                            "proměnných)?",
                "options": ["x1 ∨ ¬x1", "x1 ∧ ¬x1", "x1 ⇒ x2", "x1 ∧ x2"],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "f", "topic": "3b", "points": 1,
                "question": "Které průchody binárním vyhledávacím stromem vypíšou klíče "
                            "v rostoucím pořadí?",
                "options": ["Preorder", "Postorder", "Inorder",
                            "Průchod po úrovních"],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "g", "topic": "6a", "points": 1,
                "question": "Jaká je celková časová složitost algoritmu Aho-Corasick "
                            "(stavba automatu a vyhledávání), kde n je délka textu, "
                            "l celková délka vzorů a z počet nalezených výskytů?",
                "options": ["O(n·l)", "O(n + l + z)", "O(n + l)", "O(n·z)"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "h", "topic": "6b", "points": 1,
                "question": "Který problém je NP-úplný?",
                "options": [
                    "Hledání maxima v poli",
                    "Binární vyhledávání v setříděném poli",
                    "Třídění haldou (heap sort)",
                    "SAT (splnitelnost booleovské formule)",
                ],
                "correct": "D",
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
                "question": "Převeďte 3E9<sub>16</sub> do desítkové soustavy. Uveďte postup.",
                "answer": "3E9<sub>16</sub> = 3·16<sup>2</sup> + 14·16 + 9 = "
                          "768 + 224 + 9 = <b>1001</b>.",
                "rubric": "1 b za rozklad nebo postup, 1 b za výsledek 1001.",
            },
            {
                "label": "b", "topic": "1a", "points": 2,
                "question": "Zapište číslo −29 do 8bitového dvojkového doplňku. "
                            "Uveďte postup a ověřte, že číslo leží v rozsahu.",
                "answer": "29 = 0001 1101<sub>2</sub>; bitová negace = 1110 0010; "
                          "přičtení 1 = <b>1110 0011</b> = <b>E3<sub>16</sub></b>. "
                          "Ověření: −128 ≤ −29 ≤ 127, číslo je v 8bitovém rozsahu.",
                "rubric": "1 b za postup nebo zápis reprezentace, 1 b za výsledek "
                          "a ověření rozsahu.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "V setříděném poli [2, 5, 9, 14, 21, 28, 37, 45, 52] "
                            "(indexy od 0) hledejte binárním hledáním hodnotu 37. "
                            "Střed intervalu se počítá jako (l + r) // 2. Vypište "
                            "hodnoty porovnaných středů a počet porovnání.",
                "answer": "Nejprve střed index 4 (hodnota 21 &lt; 37), poté střed "
                          "index 6 (hodnota 37). Počet porovnání: <b>2</b>.",
                "rubric": "1 b za správné hodnoty porovnaných středů (21 a 37; "
                          "indexy nejsou nutné), 1 b za počet porovnání 2.",
            },
            {
                "label": "d", "topic": "2b", "points": 2,
                "question": "Matice A typu int (4 B) začíná na adrese 4000, má "
                            "7 sloupců, je uložena po řádcích a indexuje se od 0. "
                            "Určete adresu prvku " + C("A[3][5]") + ".",
                "answer": "A[3][5] = 4000 + (3·7 + 5)·4 = 4000 + 26·4 = "
                          "4000 + 104 = <b>4104</b>.",
                "rubric": "1 b za vzorec nebo výpočet posunu, 1 b za výsledek 4104.",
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
            "def f(A, B):\n"
            "    i = 0\n"
            "    j = 0\n"
            "    while i < len(A) and j < len(B):\n"
            "        if A[i] == B[j]:\n"
            "            return i\n"
            "        elif A[i] < B[j]:\n"
            "            i += 1\n"
            "        else:\n"
            "            j += 1\n"
            "    return -1"
        ),
        "items": [
            {
                "label": "a", "topic": "1b", "points": 3,
                "question": "Co funkce vrací a jakou vlastnost vstupních seznamů její "
                            "správnost předpokládá? Vysvětlete význam návratové hodnoty.",
                "answer": "Vrací index v poli A prvního prvku, který se nachází také "
                          "v poli B, na který algoritmus narazí; pokud takový prvek "
                          "neexistuje, vrátí −1. Předpokládá, že oba seznamy A i B "
                          "jsou vzestupně setříděné; pro takové vstupy vrací index "
                          "prvního společného prvku v pořadí podle A (tedy nejmenší "
                          "společnou hodnotu). Návratová hodnota −1 znamená, že žádný "
                          "společný prvek neexistuje.",
                "rubric": "1 b za význam návratové hodnoty, 1 b za podmínku obou "
                          "vzestupně setříděných seznamů, 1 b za vysvětlení hodnoty "
                          "−1 (žádný společný prvek).",
            },
            {
                "label": "b", "topic": "1b", "points": 2,
                "question": "Určete časovou složitost funkce v závislosti na |A| a |B| "
                            "a paměťovou složitost navíc. Zdůvodněte.",
                "answer": "Časová složitost <b>O(|A| + |B|)</b>, paměťová složitost "
                          "navíc <b>O(1)</b>. Každá iterace cyklu buď zvýší i, nebo "
                          "zvýší j, nebo funkce skončí; i se zvýší nejvýše |A| krát "
                          "a j nejvýše |B| krát. Paměť navíc je jen několik "
                          "proměnných (i, j), nezávisle na velikosti vstupu.",
                "rubric": "1 b za časovou složitost O(|A| + |B|), 1 b za paměťovou "
                          "složitost O(1) včetně zdůvodnění.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "Vysvětlete, proč v každé iteraci stačí posunout jen jeden "
                            "index (význam větví " + C("A[i] < B[j]") + " a "
                            + C("else") + ").",
                "answer": "Je-li A[i] &lt; B[j], pak v setříděném poli B nemůže žádný "
                          "prvek na pozici k ≥ j být roven A[i], protože B[j] je už "
                          "větší než A[i] (a další prvky B jsou ještě větší nebo "
                          "stejné). Prvek A[i] tedy nemá v dosud neprozkoumané části B "
                          "shodu a můžeme zvýšit i. Větev else (A[i] &gt; B[j]) je "
                          "symetrická: B[j] nemůže mít shodu v neprozkoumané části A, "
                          "proto se zvýší j. Díky setřídění tak nikdy nevynecháme "
                          "společný prvek.",
                "rubric": "1 b za zdůvodnění větve A[i] &lt; B[j], 1 b za symetrické "
                          "zdůvodnění větve else (invariant setřídění).",
            },
            {
                "label": "d", "topic": "1b", "points": 1,
                "question": "Jakou hodnotu funkce vrátí pro " + C("A = [1, 3, 5, 7]")
                            + " a " + C("B = [2, 3, 4]") + "?",
                "answer": "Vrátí <b>1</b> (index prvku A[1] = 3, který se vyskytuje "
                          "i v B).",
                "rubric": "1 b za hodnotu 1.",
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
                "question": "Napište funkci " + C("chybejici(A)") + ", která vrátí "
                            "nejmenší kladné celé číslo, které se v poli A nevyskytuje. "
                            "Pole může obsahovat záporná čísla a duplicity. Určete "
                            "časovou a paměťovou složitost.",
                "examples": C("[3, 4, −1, 1]") + " → 2; &nbsp; "
                            + C("[1, 2, 3]") + " → 4; &nbsp; "
                            + C("[2, 2, 2]") + " → 1",
            },
        ],
        "answer_intro": "Funkce vrací nejmenší kladné celé číslo, které se v poli "
                        "A nevyskytuje (pro [3, 4, −1, 1] vrátí 2, pro [1, 2, 3] "
                        "vrátí 4, pro [2, 2, 2] vrátí 1).",
        "sample_code": (
            "def chybejici(A):\n"
            "    hodnoty = set(A)\n"
            "    x = 1\n"
            "    while x in hodnoty:\n"
            "        x += 1\n"
            "    return x"
        ),
        "accepted": "průchod s hashovací množinou od 1 (průměrně O(n) čas, O(n) "
                    "paměť); setřídění pole a hledání první mezery (O(n log n) čas, "
                    "O(n) paměť nebo O(1) paměť navíc při třídění na místě); prostý "
                    "průchod pro každého kandidáta 1, 2, 3, … (O(n²) čas, O(1) paměť "
                    "navíc).",
        "rubric_algo": "5 b za správný a úplný algoritmus, který vrací nejmenší "
                       "chybějící kladné číslo a zvládá duplicity, záporná čísla, "
                       "pole obsahující 1..n i prázdné pole.",
        "rubric_complexity": "3 b za správně určenou složitost předloženého řešení: "
                             "2 b za časovou a 1 b za paměťovou složitost; plný počet "
                             "i za správnou složitost přijímaného řešení O(n log n) "
                             "nebo O(n²), pokud je u něj správně určena a zdůvodněna.",
        "rubric_edges": "2 b za ošetření okrajových případů a shodu s příklady "
                        "(prázdné nebo jednoprvkové pole, záporná čísla a duplicity, "
                        "pole obsahující 1..n).",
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
                "question": "Doplňte pravdivostní tabulku pro f = (x1 ⇒ x2) ∧ ¬x3 "
                            "a zapište UDNF.",
                "truth_values": [1, 0, 1, 0, 0, 0, 1, 0],
                "answer": "Tabulka f pro řádky 000 až 111: <b>1, 0, 1, 0, 0, 0, 1, "
                          "0</b>. UDNF (mintermy 000, 010, 110; pořadí mintermů může "
                          "být jiné): <b>¬x1¬x2¬x3 ∨ ¬x1x2¬x3 ∨ x1x2¬x3</b>.",
                "rubric": "2 b za správnou tabulku, 2 b za správný UDNF (1 b při "
                          "jedné chybě v mintermu); zjednodušený tvar bez všech tří "
                          "mintermů ztrácí body za UDNF.",
            },
            {
                "label": "b", "topic": "3b", "points": 3, "kind": "bst",
                "question": "Do prázdného BST vložte postupně 7, 3, 10, 1, 5, 8, 12, 4. "
                            "Nakreslete výsledný strom, určete výšku (počet hran na "
                            "nejdelší cestě z kořene do listu) a vypište inorder.",
                "insert_values": [7, 3, 10, 1, 5, 8, 12, 4],
                "answer": "Kořen 7; levý podstrom 3 s dětmi 1 a 5 (5 má levé dítě 4); "
                          "pravý podstrom 10 s dětmi 8 a 12. Výška (počet hran) = "
                          "<b>3</b>; inorder: <b>1, 3, 4, 5, 7, 8, 10, 12</b>.",
                "rubric": "1 b za správný strom, 1 b za správný inorder, 1 b za "
                          "správnou výšku 3.",
            },
            {
                "label": "c", "topic": "3b", "points": 1, "kind": "plain",
                "question": "Dokonalý binární strom má 31 uzlů. Určete jeho výšku "
                            "(počet hran) a počet listů.",
                "answer": "31 = 2<sup>h+1</sup> − 1, tedy h + 1 = 5 a h = <b>4</b> "
                          "(počet hran); počet listů je 2<sup>h</sup> = <b>16</b>.",
                "rubric": "1 b za obě hodnoty správně (h = 4 i 16 listů).",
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
            ("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5),
            ("B", "E", 7), ("C", "D", 3), ("C", "E", 8), ("D", "E", 2),
            ("D", "F", 6), ("E", "F", 3),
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
                "question": "Zapište pořadí vrcholů při průchodu BFS z vrcholu F "
                            "a při průchodu DFS z vrcholu F.",
                "answer": "BFS: <b>F, D, E, B, C, A</b>; DFS: <b>F, D, B, A, C, E</b>.",
                "rubric": "1 b za správné pořadí BFS, 1 b za správné pořadí DFS "
                          "(abecední pořadí sousedů, rekurzivní preorder DFS).",
            },
            {
                "label": "b", "topic": "5a", "points": 3,
                "question": "Určete Dijkstrovým algoritmem vzdálenosti všech vrcholů "
                            "z vrcholu F. Uveďte postup a předchůdce.",
                "answer": "Vzdálenosti z F: <b>F = 0, E = 3, D = 5, C = 8, B = 9, "
                          "A = 10</b>. Předchůdci: E ← F, D ← E, C ← D, B ← C, "
                          "A ← C (cesty F–E, F–E–D, F–E–D–C, F–E–D–C–B, "
                          "F–E–D–C–A). Průběh: F = 0; z F: D = 6, E = 3; z E: "
                          "D = 5 (přes E), B = 10, C = 11; z D: C = 8 (přes D); "
                          "z C: B = 9, A = 10 (přes C).",
                "rubric": "2 b za konečné vzdálenosti (1 b za F, D, E; 1 b za C, B, A), "
                          "1 b za postup nebo předchůdce.",
            },
            {
                "label": "c", "topic": "5a", "points": 3,
                "question": "Určete hrany minimální kostry grafu a její celkovou cenu.",
                "answer": "Hrany kostry: <b>B–C (1), A–C (2), D–E (2), C–D (3), "
                          "E–F (3)</b>; cena <b>1 + 2 + 2 + 3 + 3 = 11</b>.",
                "rubric": "2 b za správnou množinu hran kostry, 1 b za cenu 11.",
            },
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "id": 7,
        "kind": "topics46",
        "title": "Témata 4–6",
        "points": 10,
        "topic": None,
        "huffman_box_label": "Sem nakreslete Huffmanův strom:",
        "frequencies": [("A", 7), ("B", 2), ("C", 1), ("D", 1)],
        "items": [
            {
                "label": "a", "topic": "4a", "points": 2, "kind": "huffman",
                "question": "Pro frekvence A: 7, B: 2, C: 1, D: 1 sestrojte Huffmanův "
                            "strom (levý syn = 0, pravý syn = 1). Do tabulky zapište "
                            "kódy symbolů a celkovou délku zprávy v bitech.",
                "answer": "Jeden platný strom (kořen 11): levý syn A (7) s kódem "
                          "<b>0</b>, pravý syn uzel 4; jeho levý syn B (2) s kódem "
                          "<b>10</b>, pravý syn uzel 2; jeho synové C (1) s kódem "
                          "<b>110</b> a D (1) s kódem <b>111</b>. Cena: "
                          "7·1 + 2·2 + 1·3 + 1·3 = <b>17 bitů</b> (pevný 2bitový "
                          "kód by dal 11·2 = 22 bitů). Jiný platný kód vzniklý "
                          "záměnou levého a pravého syna nebo shodou frekvencí je "
                          "také správně, celková cena musí být 17 bitů.",
                "rubric": "1 b za platný strom a kódy konzistentní s frekvencemi, "
                          "1 b za celkovou cenu 17 bitů s výpočtem.",
            },
            {
                "label": "b", "topic": "4b", "points": 2,
                "question": "Gramatika má pravidla S → aSb | ε. Odvoďte slovo aaabbb "
                            "a popište jazyk, který generuje.",
                "answer": "S ⇒ aSb ⇒ aaSbb ⇒ aaaSbbb ⇒ aaabbb. Jazyk: "
                          "L = {a<sup>n</sup>b<sup>n</sup> | n ≥ 0} (včetně "
                          "prázdného slova ε).",
                "rubric": "1 b za derivaci, 1 b za popis jazyka.",
            },
            {
                "label": "c", "topic": "5b", "points": 2,
                "question": "V RSA jsou dána p = 5, q = 11, e = 3. Určete n, φ(n) "
                            "a soukromý exponent d.",
                "answer": "n = p·q = 5·11 = <b>55</b>; φ(n) = (p − 1)(q − 1) = "
                          "4·10 = <b>40</b>; d = <b>27</b>, protože 3·27 = 81 ≡ 1 "
                          "(mod 40). Rozšířený Eukleidův algoritmus: 1 = 40 − 13·3, "
                          "tedy d ≡ −13 ≡ 27 (mod 40).",
                "rubric": "1 b za n a φ(n), 1 b za d s ověřením 3·d ≡ 1 (mod 40).",
            },
            {
                "label": "d", "topic": "6a", "points": 2,
                "question": "Algoritmus Aho-Corasick se vzory {a, ab, bc} běží na textu "
                            "abc (indexy znaků od 0). Vypište všechny výskyty v pořadí "
                            "podle koncové pozice.",
                "answer": "Pozice 0: <b>a</b>; pozice 1: <b>ab</b>; pozice 2: "
                          "<b>bc</b>. Při čtení c nemá stav ab přechod na c, přes "
                          "selhávací (failure) hranu přejde na stav b a přechodem c "
                          "vznikne výskyt bc.",
                "rubric": "2 b za všechny tři výskyty správně; 1 b, pokud chybí nebo "
                          "přebývá právě jeden výskyt.",
            },
            {
                "label": "e", "topic": "6b", "points": 2,
                "question": "Vysvětlete, co znamená, že problém U je NP-úplný, a uveďte "
                            "jeden NP-úplný problém.",
                "answer": "Problém U je NP-úplný, právě když U patří do NP (řešení lze "
                          "ověřit v polynomiálním čase) a každý problém z NP se na U "
                          "dá převést v polynomiálním čase. Příklady NP-úplných "
                          "problémů: SAT, problém kliky, obarvení grafu, hamiltonovská "
                          "kružnice (stačí jeden).",
                "rubric": "1 b za definici (NP + polynomiální převoditelnost všech "
                          "problémů z NP), 1 b za platný příklad NP-úplného problému.",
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
        data, column_widths([22, 25, 57, 70]), row_height_mm=6.5,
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

    expected_topics = {f"{day}{part}" for day in range(1, 7) for part in "ab"}
    topics = set()
    for task in TASKS:
        sub = sum(it["points"] for it in task["items"])
        assert sub == task["points"], (task["id"], sub, task["points"])
        for it in task["items"]:
            assert it["topic"], (task["id"], it.get("label"))
            assert it["points"] > 0
            topics.add(it["topic"])
    assert topics == expected_topics, (topics, expected_topics)

    mc_items = TASKS[0]["items"]
    assert TASKS[0]["kind"] == "mc" and len(mc_items) == 8
    letters = [it["correct"] for it in mc_items]
    for letter in "ABCD":
        assert 1 <= letters.count(letter) <= 3, (letter, letters)
    for it in mc_items:
        assert len(it["options"]) == 4, it["label"]
        assert it["correct"] in "ABCD"
        for opt in it["options"]:
            low = opt.lower()
            assert "všechny" not in low
            assert "některé z výše" not in low
            assert "žádná z možností" not in low

    assert TASKS[3]["kind"] == "own_algo"
    assert TASKS[3]["items"][0]["points"] == 10
    assert TASKS[5]["kind"] == "graph"
    assert len(TASKS[5]["edges"]) == 10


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
                s.extend(lines(3, gap=15))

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

    elif kind == "topics46":
        it0 = task["items"][0]
        s.append(item(it0["label"], it0["question"], it0["points"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(drawing_box(100, label=task["huffman_box_label"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(huffman_table(task["frequencies"]))
        s.append(Spacer(1, 1.5 * mm))
        for it in task["items"][1:]:
            s.append(item(it["label"], it["question"], it["points"]))
            s.extend(lines(3, gap=15))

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
                  "topics46"):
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

    test_path = OUT / "15-finalni-test.pdf"
    key_path = OUT / "15-finalni-test-reseni.pdf"
    render_doc(test_path, test_story, META["title"])
    render_doc(key_path, key_story, META["title"] + " – řešení")
    return test_path, key_path


if __name__ == "__main__":
    test_path, key_path = build_all()
    print("wrote", test_path)
    print("wrote", key_path)
