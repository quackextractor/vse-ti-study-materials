# -*- coding: utf-8 -*-
"""Build filled-solution variants of the final tests (4EK153).

Each filled PDF keeps the blank test's questions, options, tables, boxes and
task-per-page layout, but fills model answers, reasoning and solution steps
into the answer spaces in dark red. Python solutions use a syntax-coloured
code block; tree drawings stay in dark ink. Existing blank tests and answer
keys are untouched.

Usage:
    python work/scripts/build_filled_solutions.py A
    python work/scripts/build_filled_solutions.py B
    python work/scripts/build_filled_solutions.py FULL
    python work/scripts/build_filled_solutions.py ALL
"""
import re
import sys
from xml.sax.saxutils import escape

from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, Spacer,
                                Table, TableStyle)

from build_test import P, OUT
from final_test_common import (CONTENT_WIDTH, code_box, item, mc_item)
import filled_solution_common as F
import build_final_test as bft15
import build_final_test_1_5_a as bft16a
import build_final_test_1_5_b as bft16b

BOX_INNER_WIDTH = CONTENT_WIDTH - 10  # contained_box left/right padding 5 pt

_MC_OPT_FILLED = ParagraphStyle(
    "mcopt_filled", fontName="DV", fontSize=9.2, leading=10.8,
    leftIndent=5 * mm, spaceAfter=0,
)


def _mc_item_filled(label, text, options, pts=1):
    """Slightly tighter MC item so all 8 solutions of the full test fit page 1."""
    if len(options) != 4:
        raise ValueError("MC item must have exactly four options")
    q = item(label, text, pts)

    def opt(letter, txt):
        return Paragraph(f"<b>{letter})</b> {txt}", _MC_OPT_FILLED)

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
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.65 * mm),
    ]))
    return KeepTogether([q, Spacer(1, 0.3 * mm), tbl, Spacer(1, 0.3 * mm)])


def C(text):
    """Inline monospace token (escaped for Paragraph markup)."""
    return f'<font name="DVM" size="8.6">{escape(text)}</font>'


# ---------------------------------------------------------------- variant data
VARIANTS = {
    "A": {
        "module": bft16a,
        "output": "16-finalni-test-dny1-5-A-reseni-vyplneno.pdf",
        "codes": {"A": "0", "B": "10", "C": "110", "D": "111"},
        "huffman_note": "Jiný platný strom se záměnou levého a pravého syna je "
                        "také správný; celková délka musí vyjít 21 bitů.",
        "own_approach": "Stačí jediný průchod polem. Při něm si pamatujeme nejmenší "
                        "dosud viděný prvek (min_so_far) a nejlepší rozdíl (best). "
                        "Pro každý další prvek A[j] porovnáme A[j] − min_so_far s "
                        "hodnotou best a pokud je A[j] menší než min_so_far, minimum "
                        "snížíme. Minimum pochází z dřívějšího indexu, takže je vždy "
                        "dodrženo i < j; záporné rozdíly v klesajícím poli i duplicity "
                        "zůstávají správně.",
        "own_time": "O(n) – jediný průchod polem, na každém prvku konstantní práce.",
        "own_memory": "O(1) – ukládá se jen minimum, nejlepší rozdíl a řídicí proměnná cyklu.",
        "own_note": "Minimum se aktualizuje až po vyhodnocení rozdílu, takže kandidát vždy "
                    "používá dřívější prvek (i < j). V klesajícím poli [5, 4, 3] vrátí −1, "
                    "s duplicitami [2, 2] vrátí 0 a pro prázdné nebo jednoprvkové pole "
                    "vrátí None. Stejný výsledek dává i dvojitý cyklus přes všechny dvojice "
                    "(O(n²) čas, O(1) paměť navíc); jednoprůchodové řešení je asymptoticky lepší.",
        "own_walkthrough": "pro [3, 1, 4, 2, 5]: min_so_far = 3, best = 1 − 3 = −2; "
                           "pro 1 platí 1 − 3 = −2 (best se nemění) a min_so_far = 1; "
                           "pro 4: best = max(−2, 4 − 1) = 3; pro 2: 2 − 1 = 1 "
                           "(best zůstává 3); pro 5: best = max(3, 5 − 1) = 4; "
                           "výsledek 4.",
        "own_trace": [
            ["krok", "min_so_far", "best"],
            ["start (A[0] = 3, A[1] = 1)", "3", "−2"],
            ["j = 1: A[1] = 1", "1", "−2"],
            ["j = 2: A[2] = 4", "1", "3"],
            ["j = 3: A[3] = 2", "1", "3"],
            ["j = 4: A[4] = 5", "1", "4"],
        ],
        "own_trace_weights": [58, 20, 22],
        "graph_work": {
            "bfs": "Fronta: E → vložíme B, C, D → z B vložíme A → C, D, A postupně vypíšeme.",
            "dfs": "Rekurzivní preorder: E → B → A → C → D.",
            "mst": "Kruskal podle vah: A–B (2), B–C (3), D–E (4), B–D (5) spojí komponenty {A,B,C} a {D,E}; hrany A–C (6) a C–D (7) by už tvořily cyklus.",
        },
        "mc_reasons": {
            "a": "číslo 3 je 0000 0011; negace dává 1111 1100 a přičtení 1 dává 1111 1101.",
            "b": "každé porovnání půlí hledaný interval, proto nejvýše log n kroků.",
            "c": "kolize znamená shodnou hodnotu h(k), ne rovnost klíčů.",
            "d": "x1 ∧ ¬x1 nemůže být pravdivá pro x1 = 0 ani pro x1 = 1.",
            "e": "x1 ∧ x2 je pravdivá jen pro jediné ohodnocení (1, 1).",
            "f": "znaky jsou v listech; vnitřní uzly nesou jen součty frekvencí.",
            "g": "BFS zpracovává vrcholy ve FIFO pořadí, proto používá frontu.",
            "h": "5 · 3 = 15 ≡ 1 (mod 7), takže inverzní prvek k 5 je 3.",
        },
    },
    "B": {
        "module": bft16b,
        "output": "16-finalni-test-dny1-5-B-reseni-vyplneno.pdf",
        "codes": {"A": "11", "B": "10", "C": "00", "D": "010", "E": "011"},
        "huffman_note": "Jiný platný strom se záměnou synů je také správný; "
                        "celková délka musí vyjít 33 bitů.",
        "own_approach": "Slovník pocty uchovává počty už viděných hodnot. Pro "
                        "každé x ve vstupu nejprve přičteme hodnotu pocty.get(c - x, 0), "
                        "čímž započítáme všechny dřívější prvky tvořící s x součet "
                        "c, a potom zvýšíme počet výskytů x. Každá dvojice indexů "
                        "i < j se tak započte právě jednou, včetně duplicit a "
                        "záporných čísel; prázdné i jednoprvkové pole vrátí 0.",
        "own_time": "Průměrně O(n) – jeden průchod polem a hashovací operace v průměru O(1).",
        "own_memory": "O(n) – slovník pocty může obsahovat až n různých prvků.",
        "own_note": "Při zpracování x už slovník obsahuje právě dřívější prvky, takže "
                    "pocty.get(c − x, 0) je počet dřívějších indexů i s A[i] = c − x; každá "
                    "dvojice i < j se započte jednou, až když je na řadě j. Duplicity "
                    "[2, 2, 2] při c = 4 dají 3 dvojice, záporná čísla fungují také. "
                    "Alternativa s tříděním a dvěma ukazateli má čas O(n log n). "
                    "Druhý průběh pro [2, 2, 2], c = 4: x = 2 postupně přičte 0, 1 a 2 "
                    "(dřívější výskyty dvojky), výsledek 0 → 1 → 3.",
        "own_walkthrough": "pro [1, 2, 3, 4], c = 5: po x = 1 je pocty = {1: 1}, "
                           "vysledek = 0; pro x = 2 (hledáme 3) pocty.get(3, 0) = 0, "
                           "pocty = {1: 1, 2: 1}; pro x = 3 (hledáme 2) přičteme 1, "
                           "vysledek = 1; pro x = 4 (hledáme 1) přičteme 1, "
                           "vysledek = 2; výsledek 2.",
        "own_trace": [
            ["x", "c − x", "pocty.get(c − x, 0)", "vysledek"],
            ["x = 1", "4", "0", "0"],
            ["x = 2", "3", "0", "0"],
            ["x = 3", "2", "1", "1"],
            ["x = 4", "1", "1", "2"],
        ],
        "own_trace_weights": [18, 14, 36, 32],
        "graph_work": {
            "bfs": "Fronta: D → vložíme B, C, E, F → z B vložíme A → C, E, F, A postupně vypíšeme.",
            "dfs": "Rekurzivní preorder s abecedním pořadím sousedů: D → B → A → C → E → F.",
            "mst": "Bere se vzestupně podle vah (1, 2, 2, 3, 4); každá přijatá hrana spojí dvě různé komponenty, po páté hraně je kostra na všech 6 vrcholech.",
        },
        "mc_reasons": {
            "a": "MSB má váhu −128 a ostatní bity jsou 0, proto 1000 0000 = −128.",
            "b": "log n roste asymptoticky pomaleji než n log n, n² i 2^n.",
            "c": "rovnoměrné rozložení klíčů minimalizuje kolize.",
            "d": "implikace x1 ⇒ x2 je ekvivalentní disjunkci ¬x1 ∨ x2.",
            "e": "kořen 5 má děti 2 a 8; uzel 2 má děti 1 a 3, listy jsou 1, 3, 8.",
            "f": "prefixový kód (žádný kód není prefixem jiného) umožňuje jednoznačné dekódování.",
            "g": "pro každý vrchol ukládá seznam jeho sousedů.",
            "h": "φ(15) = 15 · (1 − 1/3) · (1 − 1/5) = 15 · 2/3 · 4/5 = 8.",
        },
    },
    "FULL": {
        "module": bft15,
        "compact_mc": True,
        "output": "15-finalni-test-reseni-vyplneno.pdf",
        "codes": {"A": "0", "B": "10", "C": "110", "D": "111"},
        "huffman_note": "Jiný platný strom se záměnou levého a pravého syna je "
                        "také správný; celková délka musí vyjít 17 bitů.",
        "own_approach": "Všechny hodnoty pole vložíme do hashovací množiny hodnoty. "
                        "Proměnnou x spustíme od 1 a v cyklu while zvyšujeme x, "
                        "dokud se x v množině nachází. První x, které v množině "
                        "není, je nejmenší chybějící kladné číslo. Negativní čísla "
                        "a duplicity nevadí, protože množina obsahuje jen jedinečné "
                        "hodnoty a začínáme od 1.",
        "own_time": "Průměrně O(n) – tvorba množiny O(n) a průchod nejvýše do n + 1.",
        "own_memory": "O(n) – hashovací množina uchovává až n hodnot z pole.",
        "own_note": "Množina hodnoty obsahuje právě hodnoty z pole, takže test x in hodnoty "
                    "je O(1) v průměru. Cyklus se zastaví nejpozději na x = n + 1, protože "
                    "mezi 1 a n+1 musí být alespoň jedno číslo, které v poli není. "
                    "Záporná čísla ani duplicity výsledek neovlivní; alternativa se "
                    "setříděním má čas O(n log n). Hraniční případy: [1, 2, 3] → 4, "
                    "prázdné pole → 1, samé zápory → 1.",
        "own_walkthrough": "pro [3, 4, −1, 1]: hodnoty = {3, 4, −1, 1}; "
                           "x = 1 je v množině → x = 2; 2 v množině není → "
                           "cyklus while končí a funkce vrátí 2.",
        "own_trace": [
            ["x", "x v množině hodnoty?", "akce / výsledek"],
            ["1", "ano ({3, 4, −1, 1})", "x = 2"],
            ["2", "ne", "cyklus while končí, funkce vrátí 2"],
        ],
        "own_trace_weights": [10, 36, 54],
        "graph_work": {
            "bfs": "Fronta: F → vložíme D, E → z D vložíme B, C → z B vložíme A → E, B, C, A vypíšeme.",
            "dfs": "Rekurzivní preorder s abecedním pořadím sousedů: F → D → B → A → C → E.",
            "mst": "Kruskal podle vah přijme B–C (1), A–C (2), D–E (2), C–D (3), E–F (3), čímž spojí všech 6 vrcholů; další hrany tvoří cykly.",
        },
        "mc_reasons": {
            "a": "8bitový dvojkový doplněk pokrývá −128 až 127, takže 128 je mimo rozsah.",
            "b": "O(g) znamená f(n) ≤ c·g(n) pro všechna dostatečně velká n s kladnými c, n0.",
            "c": "hashovací tabulka hledá podle klíče v průměru O(1) díky indexu h(k).",
            "d": "1000 + (2·4 + 1)·4 = 1000 + 9·4 = 1000 + 36 = 1036.",
            "e": "x1 ∨ ¬x1 je pravdivá pro x1 = 0 i x1 = 1 (vyloučený třetí).",
            "f": "inorder projde levý podstrom, kořen a pravý podstrom, proto vypíše klíče rostoucí.",
            "g": "stavba automatu trvá O(l), průchod textem O(n) a výpisy O(z), celkem O(n + l + z).",
            "h": "SAT je klasický NP-úplný problém; maxima, binární hledání i heap sort jsou v P.",
        },
    },
}


# ---------------------------------------------------------------- helpers
def task_heading(task):
    return f"Úloha {task['id']} — {task['title']} ({task['points']} b)"


def _bst_stats(values):
    left, right = {}, {}

    def insert(node, value):
        if node is None:
            return value
        if value < node:
            left[node] = insert(left.get(node), value)
        else:
            right[node] = insert(right.get(node), value)
        return node

    root = None
    for v in values:
        root = insert(root, v)
    out = []
    max_depth = 0

    def walk(node, depth):
        nonlocal max_depth
        if node is None:
            return
        walk(left.get(node), depth + 1)
        out.append(node)
        max_depth = max(max_depth, depth)
        walk(right.get(node), depth + 1)

    walk(root, 0)
    return max_depth, out


def _huffman_total(freqs, codes):
    return sum(freq * len(codes[sym]) for sym, freq in freqs)


def _key_answer(task, cfg, mod):
    """Return rendered filled task flowables (one task per page)."""
    s = [P(task_heading(task), "task")]
    kind = task["kind"]
    codes = cfg["codes"]
    reasons = cfg["mc_reasons"]

    if kind == "mc":
        if task.get("intro"):
            s.append(P(task["intro"], "body"))
        for it in task["items"]:
            idx = "ABCD".index(it["correct"])
            opt = it["options"][idx]
            # mc_item itself is a KeepTogether; do not nest KeepTogether blocks.
            if cfg.get("compact_mc"):
                s.append(_mc_item_filled(it["label"], it["question"],
                                         it["options"], it["points"]))
            else:
                s.append(mc_item(it["label"], it["question"], it["options"],
                                 it["points"]))
            s.append(F.mc_solution(it["label"], it["correct"], opt,
                                   reasons[it["label"]]))
            s.append(Spacer(1, 0.4 * mm if cfg.get("compact_mc") else 0.7 * mm))

    elif kind == "short":
        for it in task["items"]:
            ans = (f"<b>{it['label']})</b> {it['answer']}")
            s.append(KeepTogether([
                item(it["label"], it["question"], it["points"]),
                F.solution_panel(ans, compact=True),
                Spacer(1, 0.9 * mm),
            ]))

    elif kind == "code_analysis":
        s.append(P(task["intro"], "body"))
        s.append(Spacer(1, 1.5 * mm))
        s.append(code_box(task["code"]))
        s.append(Spacer(1, 2 * mm))
        for it in task["items"]:
            ans = (f"<b>{it['label']})</b> {it['answer']}")
            s.append(KeepTogether([
                item(it["label"], it["question"], it["points"]),
                F.solution_panel(ans, compact=True),
                Spacer(1, 0.9 * mm),
            ]))

    elif kind == "own_algo":
        it = task["items"][0]
        q = (f"{it['question']} <font color='#66727e'>({it['points']} b)</font>")
        s.append(P(q, "body"))
        s.append(P("Příklady: " + it["examples"], "small"))
        s.append(Spacer(1, 1.5 * mm))
        box_content = [
            P(f"<b>{task['box_label']}</b>", "small"),
            Spacer(1, 0.8 * mm),
            Paragraph("<b>Postup a zdůvodnění:</b> " + cfg["own_approach"],
                      F.SOLUTION_COMPACT),
            Spacer(1, 1.0 * mm),
            Paragraph("<b>Vzorové řešení v Pythonu:</b>", F.SOLUTION_LABEL),
            Spacer(1, 0.7 * mm),
            F.syntax_code_block(task["sample_code"], width=BOX_INNER_WIDTH,
                                font_size=7.8, leading=9.4),
            Spacer(1, 1.0 * mm),
            Paragraph("<b>Shoda s příklady:</b> " + task["answer_intro"],
                      F.SOLUTION_COMPACT),
            Spacer(1, 0.7 * mm),
            Paragraph("<b>Kontrolní průchod příkladem:</b> "
                      + cfg["own_walkthrough"], F.SOLUTION_COMPACT),
            Spacer(1, 0.8 * mm),
            Paragraph("<b>Průběžný stav proměnných:</b>", F.SOLUTION_LABEL),
            Spacer(1, 0.5 * mm),
            F.solution_trace_table(cfg["own_trace"],
                                   width=BOX_INNER_WIDTH,
                                   weights=cfg.get("own_trace_weights")),
            Spacer(1, 0.8 * mm),
            Paragraph("<b>Proč to funguje a hraniční případy:</b> "
                      + cfg.get("own_note", ""), F.SOLUTION_COMPACT),
            Spacer(1, 0.8 * mm),
            Paragraph("<b>Poznámka k přijímaným řešením:</b> " + task["accepted"],
                      F.SOLUTION_COMPACT),
        ]
        s.append(F.contained_box(188, box_content, subtle=True))
        s.append(Spacer(1, 2 * mm))
        s.append(P("<b>Časová složitost:</b> <font color='#8B0000'>"
                   + escape(cfg["own_time"]) + "</font>", "body"))
        s.append(Spacer(1, 0.8 * mm))
        s.append(P("<b>Paměťová složitost:</b> <font color='#8B0000'>"
                   + escape(cfg["own_memory"]) + "</font>", "body"))

    elif kind == "logic_trees":
        for it in task["items"]:
            if it["kind"] == "truth":
                ans = it["answer"]
                uid = ans.find("UDNF")
                udnf = ans[uid:] if uid >= 0 else ans
                content = [
                    item(it["label"], it["question"], it["points"]),
                    Spacer(1, 1.0 * mm),
                    F.filled_truth_table(it["truth_values"]),
                    Spacer(1, 1.2 * mm),
                    P("UDNF:", "body"),
                    F.solution_panel(f"<b>{it['label']})</b> {udnf}",
                                     compact=True),
                ]
                s.append(KeepTogether(content))
            elif it["kind"] == "bst":
                height, inorder = _bst_stats(it["insert_values"])
                reason = it["answer"]
                cut = reason.find("Výška")
                if cut > 0:
                    reason = reason[:cut].rstrip(" .;") + "."
                tree_content = [
                    P(f"<b>{task['bst_box_label']}</b>", "small"),
                    Spacer(1, 0.8 * mm),
                    Paragraph("<b>Vzorový výsledný BST (vložení v pořadí "
                              + ", ".join(str(v) for v in it["insert_values"])
                              + "):</b>", F.SOLUTION_LABEL),
                    Spacer(1, 0.8 * mm),
                    F.bst_drawing(it["insert_values"], BOX_INNER_WIDTH,
                                  72 * mm),
                    Spacer(1, 0.8 * mm),
                    Paragraph(f"<b>{it['label']})</b> {reason}",
                              F.SOLUTION_LABEL),
                ]
                below = (
                    "Výška (počet hran): <font color='#8B0000'><b>"
                    + str(height) + "</b></font> &nbsp;&nbsp;&nbsp; Inorder: "
                    "<font color='#8B0000'><b>"
                    + ", ".join(str(v) for v in inorder)
                    + "</b></font>"
                )
                s.append(KeepTogether([
                    item(it["label"], it["question"], it["points"]),
                    Spacer(1, 1.2 * mm),
                    F.contained_box(100, tree_content, subtle=True),
                    Spacer(1, 1.0 * mm),
                    P(below, "body"),
                ]))
            else:
                ans = (f"<b>{it['label']})</b> {it['answer']}")
                s.append(KeepTogether([
                    item(it["label"], it["question"], it["points"]),
                    Spacer(1, 1.0 * mm),
                    F.solution_panel(ans, compact=True),
                ]))

    elif kind == "graph":
        s.append(P(task["intro"], "body"))
        s.append(code_box(mod.graph_definition(task["vertices"], task["edges"]),
                          font_size=8.0, leading=10.2))
        s.append(P(task["edge_note"], "body"))
        s.append(Spacer(1, 1.5 * mm))
        s.append(mod.graph_table(task["edges"]))
        s.append(Spacer(1, 1.5 * mm))
        s.append(P(task["conventions"], "body"))
        s.append(Spacer(1, 0.5 * mm))
        ia, ib, ic = task["items"]
        match = re.search(r"BFS:\s*<b>(.*?)</b>;\s*DFS:\s*<b>(.*?)</b>",
                          ia["answer"])
        if match:
            bfs_seq = match.group(1).strip().rstrip(".")
            dfs_seq = match.group(2).strip().rstrip(".")
        else:
            bfs_seq = ia["answer"]
            dfs_seq = ""
        gw = cfg["graph_work"]
        graph_a = [
            item(ia["label"], ia["question"], ia["points"]),
            P("<b>BFS:</b>", "body"),
            F.solution_panel([
                Paragraph(f"<b>{ia['label']})</b> {bfs_seq}.",
                          F.SOLUTION_COMPACT),
                Paragraph(gw["bfs"], F.SOLUTION_LABEL),
            ]),
        ]
        if dfs_seq:
            graph_a += [
                Spacer(1, 0.4 * mm),
                P("<b>DFS:</b>", "body"),
                F.solution_panel([
                    Paragraph(f"<b>{ia['label']})</b> {dfs_seq}.",
                              F.SOLUTION_COMPACT),
                    Paragraph(gw["dfs"], F.SOLUTION_LABEL),
                ]),
            ]
        s.append(KeepTogether(graph_a))
        s.append(Spacer(1, 0.8 * mm))
        s.append(KeepTogether([
            item(ib["label"], ib["question"], ib["points"]),
            F.solution_panel(f"<b>{ib['label']})</b> {ib['answer']}",
                             compact=True),
            Spacer(1, 0.8 * mm),
        ]))
        s.append(KeepTogether([
            item(ic["label"], ic["question"], ic["points"]),
            F.solution_panel([
                Paragraph(f"<b>{ic['label']})</b> {ic['answer']}",
                          F.SOLUTION_COMPACT),
                Paragraph(gw["mst"], F.SOLUTION_LABEL),
            ]),
        ]))

    elif kind in ("days15", "topics46"):
        it0 = task["items"][0]
        freqs = task["frequencies"]
        total = _huffman_total(freqs, codes)
        key_name = "huffman_box_label"
        tree_content = [
            P(f"<b>{task[key_name]}</b>", "small"),
            Spacer(1, 0.8 * mm),
            Paragraph("<b>Vzorový Huffmanův strom (levý syn = 0, pravý syn = 1):</b>",
                      F.SOLUTION_LABEL),
            Spacer(1, 0.8 * mm),
            F.huffman_drawing(freqs, codes, BOX_INNER_WIDTH, 72 * mm),
            Spacer(1, 0.7 * mm),
            Paragraph(cfg["huffman_note"], F.SOLUTION_LABEL),
        ]
        head = KeepTogether([
            item(it0["label"], it0["question"], it0["points"]),
            Spacer(1, 1.5 * mm),
            F.contained_box(100, tree_content, subtle=True),
            Spacer(1, 1.5 * mm),
        ])
        s.append(head)
        s.append(F.filled_huffman_table(freqs, codes, total))
        s.append(Spacer(1, 1.0 * mm))
        fixed_len = (len(freqs) - 1).bit_length()
        total_freq = sum(f for _, f in freqs)
        terms = " + ".join(f"{f}·{len(codes[sym])}" for sym, f in freqs)
        cost_line = (
            f"<b>Výpočet ceny:</b> {terms} = {total} bitů "
            f"(pevný {fixed_len}bitový kód by dal {total_freq}·{fixed_len} "
            f"= {total_freq * fixed_len} bitů)."
        )
        s.append(Paragraph(cost_line, F.SOLUTION_COMPACT))
        s.append(Spacer(1, 1.4 * mm))
        for it in task["items"][1:]:
            ans = (f"<b>{it['label']})</b> {it['answer']}")
            s.append(KeepTogether([
                item(it["label"], it["question"], it["points"]),
                F.solution_panel(ans, compact=True),
                Spacer(1, 0.75 * mm),
            ]))
    else:
        raise ValueError(kind)

    return s


def validate_variant(cfg):
    mod = cfg["module"]
    mod.validate_data()
    tasks = mod.TASKS
    if len(tasks) != 7:
        raise AssertionError("filled variant expects 7 tasks")
    for key in "ABCD":
        if not any(key == it["correct"] for it in tasks[0]["items"]):
            raise AssertionError(f"MC reason set missing correct letter {key}")
    for it in tasks[0]["items"]:
        if it["label"] not in cfg["mc_reasons"]:
            raise AssertionError(f"missing MC reason for {it['label']}")
    for task in tasks:
        if task["kind"] in ("days15", "topics46"):
            freqs = task["frequencies"]
            if set(cfg["codes"]) != {s for s, _ in freqs}:
                raise AssertionError("Huffman codes do not match symbols")
            if sum(f * len(cfg["codes"][s]) for s, f in freqs) <= 0:
                raise AssertionError("bad Huffman total")


def build_variant(key):
    if key not in VARIANTS:
        raise KeyError(key)
    cfg = VARIANTS[key]
    validate_variant(cfg)
    mod = cfg["module"]
    OUT.mkdir(parents=True, exist_ok=True)
    meta = mod.META
    story = F.filled_header(meta["title"], minutes=meta["minutes"],
                            maximum=meta["maximum"],
                            task_count=meta["task_count"])
    for i, task in enumerate(mod.TASKS):
        if i > 0:
            story.append(PageBreak())
        story.extend(_key_answer(task, cfg, mod))
    path = OUT / cfg["output"]
    F.render_filled_doc(path, story, meta["title"] + " – vyplněné řešení")
    return path


def main(argv):
    arg = (argv[1] if len(argv) > 1 else "ALL").upper()
    if arg == "ALL":
        keys = ["A", "B", "FULL"]
    elif arg in ("15", "FULL"):
        keys = ["FULL"]
    elif arg in ("A", "B"):
        keys = [arg]
    else:
        print("usage: build_filled_solutions.py [A|B|FULL|ALL]")
        return 2
    for key in keys:
        path = build_variant(key)
        print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
