# -*- coding: utf-8 -*-
"""Visual helpers for the filled-solution final-test PDF variants (4EK153).

The filled variants keep the blank test pages (same questions, options,
tables, boxes and task-per-page layout) and write model answers, reasoning
and steps into the answer spaces in dark red. Python solutions use a
syntax-coloured code block; tree drawings stay in dark ink for readability.

This module is additive: the blank tests, their answer keys and
``final_test_common.py`` are not modified.
"""
import html as html_mod
import io
import keyword
import re
import tokenize

from reportlab.graphics.shapes import Circle, Drawing, Ellipse, Line, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (HRFlowable, Paragraph, Preformatted, Spacer,
                                Table, TableStyle, XPreformatted)

from build_test import NAVY, P, RULE
from final_test_common import (CONTENT_WIDTH, FINAL_INSTRUCTIONS,
                               column_widths, render_doc)

# ---------------------------------------------------------------- palette
SOLUTION_RED = colors.HexColor("#8B0000")   # dark red, contrast ~9:1 on white
PANEL_BG = colors.HexColor("#FBF5F5")       # very light warm paper for fill-in
CODE_BG = colors.HexColor("#F8FAFC")
CODE_BORDER = colors.HexColor("#94A3B8")
INK = NAVY                                   # trees/drawings stay dark ink

# Syntax palette (no red; all >= 4.5:1 on CODE_BG)
CODE_DEFAULT = "#111827"
CODE_KEYWORD = "#1d4ed8"   # blue
CODE_FUNC = "#6d28d9"      # purple
CODE_BUILTIN = "#0f766e"   # teal
CODE_STRING = "#047857"    # green
CODE_NUMBER = "#b45309"    # amber/brown
CODE_COMMENT = "#64748b"   # slate
CODE_OP = "#334155"

_CODE_COLORS = {
    "default": CODE_DEFAULT,
    "keyword": CODE_KEYWORD,
    "func": CODE_FUNC,
    "builtin": CODE_BUILTIN,
    "string": CODE_STRING,
    "number": CODE_NUMBER,
    "comment": CODE_COMMENT,
    "op": CODE_OP,
}

# ---------------------------------------------------------------- styles
SOLUTION_STYLE = ParagraphStyle(
    "filled_solution", fontName="DV", fontSize=8.35, leading=10.65,
    textColor=SOLUTION_RED, spaceAfter=0,
)
SOLUTION_COMPACT = ParagraphStyle(
    "filled_solution_compact", fontName="DV", fontSize=8.05, leading=10.15,
    textColor=SOLUTION_RED, spaceAfter=0,
)
SOLUTION_MC = ParagraphStyle(
    "filled_solution_mc", fontName="DV", fontSize=7.95, leading=9.85,
    leftIndent=5 * mm, textColor=SOLUTION_RED, spaceAfter=0,
)
SOLUTION_LABEL = ParagraphStyle(
    "filled_solution_label", fontName="DV", fontSize=7.8, leading=9.6,
    textColor=SOLUTION_RED, spaceAfter=0,
)
LEGEND_STYLE = ParagraphStyle(
    "filled_legend", fontName="DV", fontSize=7.85, leading=9.7,
    textColor=SOLUTION_RED, spaceAfter=0,
)
SUBTITLE_STYLE = ParagraphStyle(
    "filled_subtitle", fontName="DV-B", fontSize=10.4, leading=12.4,
    textColor=SOLUTION_RED, spaceAfter=0,
)
CODE_STYLE_BASE = ParagraphStyle(
    "filled_code", fontName="DVM", fontSize=7.1, leading=8.6,
    textColor=colors.HexColor(CODE_DEFAULT),
)
CENTER_RED = ParagraphStyle(
    "filled_center_red", fontName="DV-B", fontSize=8.9, leading=10.2,
    textColor=SOLUTION_RED, alignment=TA_CENTER, spaceAfter=0,
)
CENTER_HEAD = ParagraphStyle(
    "filled_center_head", fontName="DV-B", fontSize=9, leading=10.5,
    textColor=colors.black, alignment=TA_CENTER, spaceAfter=0,
)


def filled_header(title, minutes=60, maximum=60, task_count=7):
    """Header matching the blank test geometry, marked as filled solution."""
    meta = (
        f"Čas: {minutes} minut &nbsp;&nbsp;|&nbsp;&nbsp; Maximum: {maximum} bodů "
        f"&nbsp;&nbsp;|&nbsp;&nbsp; Počet úloh: {task_count} &nbsp;&nbsp;|&nbsp;&nbsp; "
        "Pomůcky: propiska, kalkulačka (ne mobil)"
    )
    return [
        P("4EK153 Teoretické základy informatiky", "meta"),
        P(title, "title"),
        Paragraph("– vyplněné řešení (vzorové odpovědi, postup a komentáře)",
                  SUBTITLE_STYLE),
        Spacer(1, 0.5 * mm),
        P(meta, "meta"),
        Spacer(1, 2 * mm),
        P("Jméno a příjmení: ____________________________________ &nbsp;&nbsp; "
          "Skupina: ________", "body"),
        Spacer(1, 2 * mm),
        HRFlowable(width="100%", thickness=0.6, color=NAVY,
                   spaceBefore=1, spaceAfter=4),
        P(FINAL_INSTRUCTIONS.format(task_count=task_count), "small"),
        Spacer(1, 0.8 * mm),
        Paragraph(
            "<b>Vzorové řešení</b> je v tmavě červené; kód v úloze 4 je v "
            "barevně zvýrazněném bloku (barvy tokenů nejsou červené). Jiné "
            "správné postupy a tvary stromů jsou také přípustné.", LEGEND_STYLE),
    ]


# ---------------------------------------------------------------- solution flowables
def solution_panel(content, width=CONTENT_WIDTH, compact=False):
    """Light answer panel with a dark-red left rule (replace blank lines)."""
    if isinstance(content, str):
        st = SOLUTION_COMPACT if compact else SOLUTION_STYLE
        content = [Paragraph(content, st)]
    elif not isinstance(content, (list, tuple)):
        content = [content]
    else:
        content = list(content)
    tbl = Table([[content]], colWidths=[width], hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL_BG),
        ("LINEBEFORE", (0, 0), (0, -1), 1.8, SOLUTION_RED),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    return tbl


TRACE_STYLE = ParagraphStyle(
    "filled_trace", fontName="DV", fontSize=7.65, leading=9.2,
    textColor=SOLUTION_RED, spaceAfter=0,
)
TRACE_HEAD = ParagraphStyle(
    "filled_trace_head", fontName="DV-B", fontSize=7.65, leading=9.2,
    textColor=SOLUTION_RED, spaceAfter=0,
)


def solution_trace_table(rows, width=CONTENT_WIDTH, weights=None):
    """Compact red working/state table used inside a solution box."""
    if not rows:
        return Spacer(1, 0.1)
    ncols = len(rows[0])
    weights = weights or [1] * ncols
    cols_mm = column_widths(weights, total_mm=width / mm)
    data = []
    for ridx, row in enumerate(rows):
        st = TRACE_HEAD if ridx == 0 else TRACE_STYLE
        data.append([Paragraph(str(cell), st) for cell in row])
    tbl = Table(data, colWidths=[w * mm for w in cols_mm], hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#dcc6c6")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f6ecec")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
        ("TOPPADDING", (0, 0), (-1, -1), 1.3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
    ]))
    return tbl


_SUBSCRIPTS = str.maketrans("0123456789+-=()", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎")


def _plain_option(text):
    """Convert simple sub tags to Unicode subscripts, then strip any markup."""
    text = re.sub(r"<sub>(.*?)</sub>",
                  lambda m: m.group(1).translate(_SUBSCRIPTS), str(text))
    return re.sub(r"<[^>]+>", "", text)


def mc_solution(label, correct, option, reason):
    """One-line dark-red MC answer + reasoning under an item's options."""
    opt = html_mod.escape(_plain_option(option))
    why = html_mod.escape(_plain_option(reason))
    return Paragraph(
        f"<b>Řešení {html_mod.escape(str(label))}: {correct}) {opt}</b> – {why}",
        SOLUTION_MC)


# ---------------------------------------------------------------- code block
def _token_kind(ttype, tstr, prev_name):
    if ttype == tokenize.COMMENT:
        return "comment"
    if ttype == tokenize.STRING:
        return "string"
    if ttype == tokenize.NUMBER:
        return "number"
    if ttype == tokenize.OP:
        return "op"
    if ttype == tokenize.NAME:
        if tstr in keyword.kwlist:
            return "keyword"
        if prev_name in ("def", "class"):
            return "func"
        if tstr in {
            "len", "range", "print", "set", "dict", "list", "int", "str",
            "sum", "min", "max", "sorted", "enumerate", "zip", "abs", "bool",
            "float", "tuple", "get", "append", "add",
        }:
            return "builtin"
        return "default"
    return "default"


def _syntax_markup(code):
    """Return XPreformatted-compatible markup with per-token colours."""
    lines = code.split("\n")
    spans = [[] for _ in lines]  # (start, end, color, text_per_line)
    prev_name = None
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(code).readline))
    except tokenize.TokenError:
        return html_mod.escape(code)
    for tok in tokens:
        ttype, tstr, start, end, _line = tok
        if ttype in (tokenize.ENDMARKER, tokenize.NEWLINE, tokenize.NL,
                     tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING):
            continue
        if ttype == tokenize.ERRORTOKEN and tstr.isspace():
            continue
        kind = _token_kind(ttype, tstr, prev_name)
        color = _CODE_COLORS[kind]
        if ttype in (tokenize.NAME, tokenize.OP):
            prev_name = tstr if ttype == tokenize.NAME else None
        sr, sc = start
        er, ec = end
        if sr == er:
            spans[sr - 1].append((sc, ec, color))
        else:
            parts = tstr.split("\n")
            for off, part in enumerate(parts):
                row = sr - 1 + off
                if row >= len(spans):
                    break
                c0 = sc if off == 0 else 0
                c1 = (ec if off == len(parts) - 1 else len(lines[row]))
                spans[row].append((c0, c1, color))
    out = []
    for row, line in enumerate(lines):
        spans[row].sort(key=lambda x: x[0])
        pos = 0
        chunks = []
        for c0, c1, color in spans[row]:
            if c0 > pos:
                chunks.append(f'<font color="{CODE_DEFAULT}">'
                              f'{html_mod.escape(line[pos:c0])}</font>')
            seg = line[c0:c1]
            if seg:
                chunks.append(f'<font color="{color}">{html_mod.escape(seg)}</font>')
            pos = max(pos, c1)
        if pos < len(line):
            chunks.append(f'<font color="{CODE_DEFAULT}">'
                          f'{html_mod.escape(line[pos:])}</font>')
        out.append("".join(chunks) if chunks else " ")
    return "\n".join(out)


def syntax_code_block(code, width=CONTENT_WIDTH, font_size=7.1, leading=8.6):
    """Light code box with syntax-coloured monospaced Python tokens."""
    markup = _syntax_markup(code)
    st = ParagraphStyle(
        f"filled_code_{font_size}", fontName="DVM", fontSize=font_size,
        leading=leading, textColor=colors.HexColor(CODE_DEFAULT),
    )
    tbl = Table([[XPreformatted(markup, st)]], colWidths=[width], hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.5, CODE_BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 1.2, CODE_BORDER),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]))
    return tbl


# ---------------------------------------------------------------- answer boxes
def contained_box(height_mm, flowables, width=CONTENT_WIDTH, subtle=False):
    """Bordered answer box with exact height, matching the blank drawing_box."""
    tbl = Table([[list(flowables)]], colWidths=[width],
                rowHeights=[height_mm * mm], hAlign="LEFT")
    border = colors.HexColor("#cbb8b8") if subtle else RULE
    tbl.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.45, border),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return tbl


# ---------------------------------------------------------------- filled tables
def filled_truth_table(f_values, row_height_mm=8.2,
                       col_widths_mm=(18, 18, 18, 26)):
    """Truth table like the blank one, with f values filled in dark red bold."""
    if len(f_values) != 8:
        raise ValueError("need 8 truth values")
    head = ["x1", "x2", "x3", "f"]
    rows = [head]
    idx = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                rows.append([str(a), str(b), str(c),
                             Paragraph(str(f_values[idx]), CENTER_RED)])
                idx += 1
    tbl = Table(rows, colWidths=[w * mm for w in col_widths_mm],
                rowHeights=[row_height_mm * mm] * len(rows), hAlign="CENTER")
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eef2f6")),
        ("FONTNAME", (0, 0), (-1, 0), "DV-B"),
        ("FONTNAME", (0, 1), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return tbl


def filled_huffman_table(frequencies, codes, total_bits):
    """Huffman table with red codes, code lengths and total cost filled in."""
    data = [["Symbol", "Frekvence", "Kód", "Délka kódu (bity)"]]
    for sym, freq in frequencies:
        code = codes[sym]
        data.append([sym, str(freq),
                     Paragraph(code, CENTER_RED),
                     Paragraph(str(len(code)), CENTER_RED)])
    last = len(data)
    data.append(["Celkem bitů:", "", "",
                 Paragraph(f"{total_bits} bitů", CENTER_RED)])
    tbl = Table(data,
                colWidths=[w * mm for w in column_widths([22, 25, 57, 70])],
                rowHeights=[6.5 * mm] * len(data), hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.45, RULE),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eef2f6")),
        ("FONTNAME", (0, 0), (-1, 0), "DV-B"),
        ("FONTNAME", (0, 1), (-1, -1), "DV"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.6),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("SPAN", (0, last), (2, last)),
        ("ALIGN", (0, last), (0, last), "LEFT"),
        ("LEFTPADDING", (0, last), (0, last), 9),
    ]))
    return tbl


# ---------------------------------------------------------------- tree drawings
def _bst_layout(values):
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
    return root, left, right


def bst_drawing(values, width, height):
    """Draw the BST resulting from sequential insertion in dark ink."""
    root, left, right = _bst_layout(values)
    nodes = []

    def inorder(n, depth):
        if n is None:
            return
        inorder(left.get(n), depth + 1)
        nodes.append((n, depth))
        inorder(right.get(n), depth + 1)

    inorder(root, 0)
    depth_max = max(d for _, d in nodes) if nodes else 0
    n = len(nodes)
    margin_x = 24
    span_x = max(width - 2 * margin_x, 1)
    margin_top = 17
    margin_bottom = 14
    span_y = max(height - margin_top - margin_bottom, 1)
    gap_y = span_y / depth_max if depth_max else 0
    pos = {}
    for i, (val, depth) in enumerate(nodes):
        x = margin_x + (i + 0.5) * span_x / max(n, 1)
        y = height - margin_top - depth * gap_y
        pos[val] = (x, y)

    d = Drawing(width, height)
    for val in pos:
        x, y = pos[val]
        for child in (left.get(val), right.get(val)):
            if child is not None and child in pos:
                cx, cy = pos[child]
                d.add(Line(x, y, cx, cy, strokeColor=INK, strokeWidth=0.95))
    radius = 9.8
    for val, (x, y) in pos.items():
        d.add(Circle(x, y, radius, fillColor=colors.white,
                     strokeColor=INK, strokeWidth=1.05))
        d.add(String(x, y - 2.9, str(val), fontName="DV-B", fontSize=8.4,
                     fillColor=INK, textAnchor="middle"))
    return d


class _HNode:
    def __init__(self):
        self.children = {}
        self.symbol = None
        self.freq = 0


def _build_huffman(frequencies, codes):
    root = _HNode()
    for sym, freq in frequencies:
        code = codes[sym]
        node = root
        for bit in code:
            if bit not in node.children:
                node.children[bit] = _HNode()
            node = node.children[bit]
        node.symbol = sym
        node.freq = freq

    def total(node):
        if node.symbol is not None:
            return node.freq
        node.freq = sum(total(ch) for ch in node.children.values())
        return node.freq

    total(root)
    return root


def huffman_drawing(frequencies, codes, width, height):
    """Draw a Huffman tree in dark ink; edge 0/1 labels use dark ink."""
    root = _build_huffman(frequencies, codes)
    leaves = []
    pos = {}

    def assign(node, depth):
        if node.symbol is not None:
            leaves.append((node, depth))

    assign(root, 0)

    # Recursive leaf slots -> x positions, internal nodes at child midpoint.
    leaf_i = 0

    def layout(node, depth):
        nonlocal leaf_i
        if node.symbol is not None:
            x = (leaf_i + 0.5)
            leaf_i += 1
            pos[id(node)] = (x, depth)
            return x
        xs = []
        for bit in sorted(node.children):
            xs.append(layout(node.children[bit], depth + 1))
        x = (min(xs) + max(xs)) / 2.0 if xs else 0
        pos[id(node)] = (x, depth)
        return x

    layout(root, 0)
    max_depth = max(d for _, d in pos.values()) if pos else 0
    n_leaves = max(leaf_i, len(leaves), 1)
    margin_x = 22
    margin_top = 20
    margin_bottom = 16
    usable_w = max(width - 2 * margin_x, 1)
    usable_h = max(height - margin_top - margin_bottom, 1)
    depth_gap = usable_h / max_depth if max_depth else 0

    def xy(node):
        x, depth = pos[id(node)]
        px = margin_x + (x / n_leaves) * usable_w
        py = height - margin_top - depth * depth_gap
        return px, py

    d = Drawing(width, height)

    def draw(node):
        px, py = xy(node)
        for bit in sorted(node.children):
            child = node.children[bit]
            cx, cy = xy(child)
            d.add(Line(px, py, cx, cy, strokeColor=INK, strokeWidth=0.95))
            mx, my = (px + cx) / 2.0, (py + cy) / 2.0
            off_x = -5.5 if (cx < px) else 5.5
            d.add(String(mx + off_x, my + 1.8, bit, fontName="DV-B",
                         fontSize=7.0, fillColor=INK,
                         textAnchor="middle"))
            draw(child)
        if node.symbol is not None:
            d.add(Ellipse(px, py, 15.5, 8.8, fillColor=colors.white,
                          strokeColor=INK, strokeWidth=1.0))
            d.add(String(px, py - 2.2, f"{node.symbol}:{node.freq}",
                         fontName="DV-B", fontSize=7.0, fillColor=INK,
                         textAnchor="middle"))
        else:
            d.add(Circle(px, py, 9.2, fillColor=colors.white,
                         strokeColor=INK, strokeWidth=1.0))
            d.add(String(px, py - 2.7, str(node.freq), fontName="DV-B",
                         fontSize=7.6, fillColor=INK, textAnchor="middle"))

    draw(root)
    return d


def render_filled_doc(path, story, title):
    """Render with the same A4 geometry/footer/page numbers as the blank test."""
    render_doc(path, story, title)
