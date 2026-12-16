# -*- coding: utf-8 -*-
"""Build the days 1-5 final test variation and its answer key (4EK153).

Both PDFs (16-finalni-test-dny1-5-A.pdf and 16-finalni-test-dny1-5-A-reseni.pdf)
are rendered from the single source of truth META + TASKS below. Every
task/item carries a topic tag and a point value; the script asserts the total
is exactly 60.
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
    "title": "Závěrečný test – dny 1–5 (varianta A)",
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
                "question": "Který zápis představuje číslo −3 v 8bitovém dvojkovém "
                            "doplňku?",
                "options": ["1111 1101", "1111 1100", "0000 0011", "1000 0011"],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "b", "topic": "1b", "points": 1,
                "question": "Jaká je nejhorší časová složitost binárního hledání "
                            "v setříděném poli délky n?",
                "options": ["O(1)", "O(n)", "O(n log n)", "O(log n)"],
                "correct": "D",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "c", "topic": "2a", "points": 1,
                "question": "Kolize v hashovací tabulce nastane, když:",
                "options": [
                    "tabulka je zcela zaplněná",
                    "dva klíče jsou si rovny",
                    "dva klíče mají stejnou hodnotu hashovací funkce",
                    "klíč leží mimo rozsah indexů tabulky",
                ],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "d", "topic": "3a", "points": 1,
                "question": "Která formule je nesplnitelná (pro žádné ohodnocení "
                            "není pravdivá)?",
                "options": ["x1 ∨ ¬x1", "x1 ∧ ¬x1", "x1 ⇒ x2", "x1 ∨ x2"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "e", "topic": "3b", "points": 1,
                "question": "Kolik ohodnocení dvojice proměnných x1, x2 splňuje "
                            "formuli x1 ∧ x2?",
                "options": ["0", "2", "1", "4"],
                "correct": "C",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "f", "topic": "4a", "points": 1,
                "question": "Kde jsou v Huffmanově stromu uloženy jednotlivé znaky "
                            "(symboly) zprávy?",
                "options": ["ve vnitřních uzlech", "v listech", "v kořeni",
                            "ve všech uzlech"],
                "correct": "B",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "g", "topic": "5a", "points": 1,
                "question": "Jakou datovou strukturu používá algoritmus BFS "
                            "(prohledávání do šířky)?",
                "options": ["fronta", "zásobník", "prioritní fronta",
                            "hashovací tabulka"],
                "correct": "A",
                "rubric": "1 b za správnou volbu.",
            },
            {
                "label": "h", "topic": "5b", "points": 1,
                "question": "Určete inverzní prvek k číslu 5 modulo 7.",
                "options": ["2", "4", "6", "3"],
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
                "question": "Převeďte 3B4<sub>16</sub> do desítkové soustavy. "
                            "Uveďte postup.",
                "answer": "3B4<sub>16</sub> = 3·16<sup>2</sup> + 11·16 + 4 = "
                          "768 + 176 + 4 = <b>948</b>.",
                "rubric": "1 b za rozklad nebo postup, 1 b za výsledek 948.",
            },
            {
                "label": "b", "topic": "1a", "points": 2,
                "question": "Převeďte 0,4375 do dvojkové soustavy násobením dvěma. "
                            "Stačí 4 bity za čárkou.",
                "answer": "0,4375·2 = 0,875 → 0; 0,875·2 = 1,75 → 1; "
                          "0,75·2 = 1,5 → 1; 0,5·2 = 1,0 → 1. "
                          "Výsledek <b>0,0111<sub>2</sub></b>.",
                "rubric": "1 b za postup (násobení dvěma a celočíselné bity), "
                          "1 b za výsledek 0,0111<sub>2</sub>.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "V setříděném poli [3, 8, 14, 21, 29, 36, 47, 52, 60] "
                            "(indexy od 0) hledejte binárním hledáním hodnotu 47. "
                            "Střed intervalu se počítá jako (l + r) // 2. Vypište "
                            "hodnoty porovnaných středů a počet porovnání.",
                "answer": "Nejprve střed index 4 (hodnota 29 &lt; 47), poté střed "
                          "index 6 (hodnota 47). Počet porovnání: <b>2</b>.",
                "rubric": "1 b za správné hodnoty porovnaných středů (29 a 47; "
                          "indexy nejsou nutné), 1 b za počet porovnání 2.",
            },
            {
                "label": "d", "topic": "2b", "points": 2,
                "question": "Matice A typu int (4 B) začíná na adrese 5000, má "
                            "6 sloupců, je uložena po řádcích a indexuje se od 0. "
                            "Určete adresu prvku " + C("A[4][1]") + ".",
                "answer": "A[4][1] = 5000 + (4·6 + 1)·4 = 5000 + 25·4 = "
                          "5000 + 100 = <b>5100</b>.",
                "rubric": "1 b za vzorec nebo výpočet posunu, 1 b za výsledek 5100.",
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
            "def uprav(A, i):\n"
            "    n = len(A)\n"
            "    while True:\n"
            "        l = 2 * i + 1\n"
            "        r = 2 * i + 2\n"
            "        k = i\n"
            "        if l < n and A[l] > A[k]:\n"
            "            k = l\n"
            "        if r < n and A[r] > A[k]:\n"
            "            k = r\n"
            "        if k == i:\n"
            "            return\n"
            "        A[i], A[k] = A[k], A[i]\n"
            "        i = k"
        ),
        "items": [
            {
                "label": "a", "topic": "1b", "points": 3,
                "question": "Co funkce dělá s polem A, jaké vlastnosti podstromů "
                            "předpokládá a které obnovuje?",
                "answer": "Obnovuje vlastnost max-haldy (rodič je větší nebo roven "
                          "oběma dětem) v podstromu s kořenem na indexu i. Předpokládá, "
                          "že oba podstromy dětí jsou již platné max-haldy. Opakovaně "
                          "vymění uzel s větším z obou dětí a sestoupí o úroveň níž, "
                          "dokud je porušena halda; pracuje na místě a vrací None.",
                "rubric": "1 b za účel a vlastnost max-haldy, 1 b za předpoklad, že "
                          "podstromy dětí jsou haldy, 1 b za výměnu s větším dítětem "
                          "a sestup dolů.",
            },
            {
                "label": "b", "topic": "1b", "points": 2,
                "question": "Určete časovou složitost funkce v závislosti na "
                            "n = len(A) a paměťovou složitost navíc. Zdůvodněte.",
                "answer": "Časová složitost <b>O(log n)</b> – uzel sestoupí nejvýše "
                          "o výšku stromu, tedy O(log n) úrovní, na každé úrovni "
                          "konstantní práce. Paměťová složitost navíc <b>O(1)</b> – "
                          "výměny jsou na místě a používají se jen pomocné proměnné "
                          "l, r, k.",
                "rubric": "1 b za časovou složitost O(log n), 1 b za paměťovou "
                          "složitost O(1) včetně zdůvodnění.",
            },
            {
                "label": "c", "topic": "1b", "points": 2,
                "question": "Vysvětlete roli podmínky " + C("if k == i: return")
                            + ". Co by se stalo, kdyby v kódu chyběla?",
                "answer": "Podmínka ukončí funkci ve chvíli, kdy je uzel na indexu i "
                          "větší nebo roven oběma dětem a není potřeba nic zaměňovat "
                          "(k zůstalo i). Bez této podmínky by se cyklus opakoval "
                          "donekonečna – k by zůstalo rovno i, stav pole by se neměnil "
                          "a podmínka cyklu while True by zůstala pravdivá.",
                "rubric": "1 b za roli ukončení (není potřeba zaměňovat), 1 b za "
                          "zdůvodnění nekonečného cyklu (k zůstane i, stav se nemění).",
            },
            {
                "label": "d", "topic": "1b", "points": 1,
                "question": "Jaké pole bude v A po dokončení funkce pro "
                            + C("A = [10, 20, 25, 8, 5, 15]") + " a " + C("i = 0")
                            + "? Zapište celé pole.",
                "answer": "Nejprve se vymění A[0] = 10 s větším dítětem A[2] = 25, "
                          "poté se 10 vymění s A[5] = 15. Výsledek: "
                          "<b>[25, 20, 15, 8, 5, 10]</b>.",
                "rubric": "1 b za pole [25, 20, 15, 8, 5, 10].",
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
                "question": "Napište funkci " + C("nejvetsi_rozdil(A)") + ", která "
                            "vrátí největší hodnotu A[j] − A[i] pro indexy i &lt; j. "
                            "Pokud má pole méně než 2 prvky, vraťte None. Určete "
                            "časovou a paměťovou složitost.",
                "examples": C("[3, 1, 4, 2, 5]") + " → 4; &nbsp; "
                            + C("[5, 4, 3]") + " → −1; &nbsp; "
                            + C("[2, 2]") + " → 0",
            },
        ],
        "answer_intro": "Funkce vrací největší hodnotu A[j] − A[i] pro i &lt; j, "
                        "případně None pro pole s méně než dvěma prvky (pro "
                        "[3, 1, 4, 2, 5] vrátí 4, pro [5, 4, 3] vrátí −1, pro "
                        "[2, 2] vrátí 0).",
        "sample_code": (
            "def nejvetsi_rozdil(A):\n"
            "    if len(A) < 2:\n"
            "        return None\n"
            "    min_so_far = A[0]\n"
            "    best = A[1] - A[0]\n"
            "    for j in range(1, len(A)):\n"
            "        if A[j] - min_so_far > best:\n"
            "            best = A[j] - min_so_far\n"
            "        if A[j] < min_so_far:\n"
            "            min_so_far = A[j]\n"
            "    return best"
        ),
        "accepted": "jednoprůchodové řešení, které si pamatuje minimum dosud "
                    "viděných prvků (O(n) čas, O(1) paměť navíc); dvojitý cyklus "
                    "přes všechny dvojice i &lt; j (O(n²) čas, O(1) paměť navíc).",
        "rubric_algo": "5 b za správný a úplný algoritmus, který respektuje "
                       "pořadí i &lt; j, správně vrací i záporný rozdíl, zvládá "
                       "duplicity a pro pole s méně než 2 prvky vrací None.",
        "rubric_complexity": "3 b za správně určenou složitost předloženého řešení: "
                             "2 b za časovou a 1 b za paměťovou složitost; plný počet "
                             "i za správnou složitost přijímaného řešení O(n²) čas a "
                             "O(1) paměť navíc, pokud je správně určena a zdůvodněna.",
        "rubric_edges": "2 b za ošetření okrajových případů a shodu s příklady "
                        "(prázdné nebo jednoprvkové pole, klesající pole se záporným "
                        "výsledkem, duplicity).",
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
                "question": "Doplňte pravdivostní tabulku pro f = (x1 ∨ x2) ∧ ¬x3 "
                            "a zapište UDNF.",
                "truth_values": [0, 0, 1, 0, 1, 0, 1, 0],
                "answer": "Tabulka f pro řádky 000 až 111: <b>0, 0, 1, 0, 1, 0, 1, "
                          "0</b>. UDNF (mintermy 010, 100, 110; pořadí mintermů může "
                          "být jiné): <b>¬x1x2¬x3 ∨ x1¬x2¬x3 ∨ x1x2¬x3</b>.",
                "rubric": "2 b za správnou tabulku, 2 b za správný UDNF (1 b při "
                          "jedné chybě v mintermu); zjednodušený tvar bez všech tří "
                          "mintermů ztrácí body za UDNF.",
            },
            {
                "label": "b", "topic": "3b", "points": 3, "kind": "bst",
                "question": "Do prázdného BST vložte postupně 9, 4, 12, 2, 6, 11, "
                            "15, 5. Nakreslete výsledný strom, určete výšku (počet "
                            "hran na nejdelší cestě z kořene do listu) a vypište "
                            "inorder.",
                "insert_values": [9, 4, 12, 2, 6, 11, 15, 5],
                "answer": "Kořen 9; levý podstrom 4 s dětmi 2 a 6 (6 má levé dítě 5); "
                          "pravý podstrom 12 s dětmi 11 a 15. Výška (počet hran) = "
                          "<b>3</b>; inorder: <b>2, 4, 5, 6, 9, 11, 12, 15</b>.",
                "rubric": "1 b za správný strom, 1 b za správný inorder, 1 b za "
                          "správnou výšku 3.",
            },
            {
                "label": "c", "topic": "3b", "points": 1, "kind": "plain",
                "question": "Dokonalý binární strom má 127 uzlů. Určete jeho výšku "
                            "(počet hran) a počet listů.",
                "answer": "127 = 2<sup>h+1</sup> − 1, tedy h + 1 = 7 a h = <b>6</b> "
                          "(počet hran); počet listů je 2<sup>h</sup> = <b>64</b>.",
                "rubric": "1 b za obě hodnoty správně (h = 6 i 64 listů).",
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
        "vertices": ["A", "B", "C", "D", "E"],
        "edges": [
            ("A", "B", 2), ("A", "C", 6), ("B", "C", 3), ("B", "D", 5),
            ("B", "E", 8), ("C", "D", 7), ("C", "E", 9), ("D", "E", 4),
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
                "question": "Zapište pořadí vrcholů při průchodu BFS z vrcholu E "
                            "a při průchodu DFS z vrcholu E.",
                "answer": "BFS: <b>E, B, C, D, A</b>; DFS: <b>E, B, A, C, D</b>.",
                "rubric": "1 b za správné pořadí BFS, 1 b za správné pořadí DFS "
                          "(abecední pořadí sousedů, rekurzivní preorder DFS).",
            },
            {
                "label": "b", "topic": "5a", "points": 3,
                "question": "Určete Dijkstrovým algoritmem vzdálenosti všech vrcholů "
                            "z vrcholu E. Uveďte postup a předchůdce.",
                "answer": "Vzdálenosti z E: <b>E = 0, D = 4, B = 8, C = 9, "
                          "A = 10</b>. Předchůdci: D ← E, B ← E, C ← E, A ← B "
                          "(cesty E–D, E–B, E–C, E–B–A). Průběh: E = 0; z E: "
                          "D = 4, B = 8, C = 9; z D: B přes D = 9 (horší), "
                          "C přes D = 11 (horší); z B: A = 10, C přes B = 11 "
                          "(horší); z C: A přes C = 15 (horší).",
                "rubric": "2 b za konečné vzdálenosti (1 b za E, D, B; 1 b za C, A), "
                          "1 b za postup nebo předchůdce.",
            },
            {
                "label": "c", "topic": "5a", "points": 3,
                "question": "Určete hrany minimální kostry grafu a její celkovou cenu.",
                "answer": "Hrany kostry: <b>A–B (2), B–C (3), D–E (4), B–D (5)</b>; "
                          "cena <b>2 + 3 + 4 + 5 = 14</b>.",
                "rubric": "2 b za správnou množinu hran kostry, 1 b za cenu 14.",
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
        "frequencies": [("A", 6), ("B", 3), ("C", 2), ("D", 1)],
        "items": [
            {
                "label": "a", "topic": "4a", "points": 3, "kind": "huffman",
                "question": "Pro frekvence A: 6, B: 3, C: 2, D: 1 sestrojte Huffmanův "
                            "strom (levý syn = 0, pravý syn = 1). Do tabulky zapište "
                            "kódy symbolů a celkovou délku zprávy v bitech.",
                "answer": "Jeden platný strom (kořen 12): levý syn A (6) s kódem "
                          "<b>0</b>, pravý syn uzel 6; jeho levý syn B (3) s kódem "
                          "<b>10</b>, pravý syn uzel 3; jeho synové C (2) s kódem "
                          "<b>110</b> a D (1) s kódem <b>111</b>. Cena: "
                          "6·1 + 3·2 + 2·3 + 1·3 = <b>21 bitů</b> (pevný 2bitový "
                          "kód by dal 12·2 = 24 bitů). Jiný platný kód vzniklý "
                          "záměnou levého a pravého syna nebo shodou frekvencí je "
                          "také správně, celková cena musí být 21 bitů.",
                "rubric": "2 b za platný strom a kódy konzistentní s frekvencemi, "
                          "1 b za celkovou cenu 21 bitů s výpočtem.",
            },
            {
                "label": "b", "topic": "4b", "points": 2,
                "question": "Gramatika má pravidlo A → A + b | b. Odstraňte levou "
                            "rekurzi a zapište ekvivalentní gramatiku.",
                "answer": "A → b A', A' → + b A' | ε. Libovolný nový pomocný "
                          "neterminál (např. B místo A') je přijatelný, mezery "
                          "nejsou podstatné.",
                "rubric": "2 b za obě správné produkce, 1 b částečně (jedna "
                          "produkce nebo jen myšlenka přepisu).",
            },
            {
                "label": "c", "topic": "5b", "points": 2,
                "question": "V RSA jsou dána p = 3, q = 11, e = 3. Určete n, φ(n) "
                            "a soukromý exponent d.",
                "answer": "n = p·q = 3·11 = <b>33</b>; φ(n) = (p − 1)(q − 1) = "
                          "2·10 = <b>20</b>; d = <b>7</b>, protože 3·7 = 21 ≡ 1 "
                          "(mod 20).",
                "rubric": "1 b za n a φ(n), 1 b za d s ověřením 3·d ≡ 1 (mod 20).",
            },
            {
                "label": "d", "topic": "2a", "points": 3,
                "question": "Vysvětlete, proč má operace append na dynamické pole "
                            "amortizovanou složitost O(1), i když jedna realokace "
                            "(zkopírování pole) může trvat O(n). Uveďte, co se při "
                            "realokaci kopíruje.",
                "answer": "Kapacita se při zaplnění zvětšuje geometricky (typicky na "
                          "dvojnásobek), takže při n postupech append proběhne jen "
                          "O(log n) realokací a celkový počet zkopírovaných prvků je "
                          "O(n). Průměrná práce na jeden append je tedy O(n)/n = "
                          "<b>O(1) amortizovaně</b>, i když jednotlivý append může "
                          "mít nejhorší čas O(n). Při realokaci se zkopírují všechny "
                          "stávající prvky (respektive reference) do nového, většího "
                          "pole.",
                "rubric": "1 b za geometrické zvětšování kapacity a úvahu o "
                          "amortizaci, 1 b za celkem O(n) kopií při n operacích "
                          "a důsledek O(1) amortizovaně, 1 b za popis kopírování "
                          "stávajících prvků/referencí a nejhorší případ jednoho "
                          "appendu O(n).",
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
    assert len(TASKS[5]["edges"]) == 8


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

    test_path = OUT / "16-finalni-test-dny1-5-A.pdf"
    key_path = OUT / "16-finalni-test-dny1-5-A-reseni.pdf"
    render_doc(test_path, test_story, META["title"])
    render_doc(key_path, key_story, META["title"] + " – řešení")
    return test_path, key_path


if __name__ == "__main__":
    test_path, key_path = build_all()
    print("wrote", test_path)
    print("wrote", key_path)
