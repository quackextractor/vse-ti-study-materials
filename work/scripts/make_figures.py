#!/usr/bin/env python3
"""Generate all figures for the six guides. Deterministic, offline, 220 dpi."""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle, Polygon, Rectangle, Wedge
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "work" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": "#5B6B7B",
    "axes.labelcolor": "#1B2A3A",
    "text.color": "#1B2A3A",
    "xtick.color": "#5B6B7B",
    "ytick.color": "#5B6B7B",
})

BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
VERM = "#D55E00"
PURPLE = "#CC79A7"
SKY = "#56B4E9"
GREY = "#8A97A5"
INK = "#1B2A3A"


def save(fig, name, balance=False):
    path = OUT / name
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    bg = Image.new("RGB", im.size, "white")
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        # Trim the uneven white margins `tight` leaves, then add the same
        # border on every side. The drawing is centred and never looks clipped.
        im = im.crop(bbox)
        canvas = Image.new("RGB", (im.size[0] + 56, im.size[1] + 56), "white")
        canvas.paste(im, (28, 28))
        canvas.save(path)
    print("wrote", name)


def box(ax, x, y, w, h, text, fc="white", ec=BLUE, fs=9, tc=INK, lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc)


def arrow(ax, a, b, color=INK, lw=1.3, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=10,
                                 color=color, lw=lw, connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------- 1a-1
def fig_1a_1():
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 2.7); ax.axis("off")
    digits = ["3", "F", "9", ",", "0", "C"]
    weights = ["16²", "16¹", "16⁰", "16⁻¹", "16⁻²"]
    vals = ["768", "240", "9", "0", "0,046875"]
    xs = [0.45, 1.45, 2.45, 3.55, 4.55, 5.55]
    for i, (x, d) in enumerate(zip(xs, digits)):
        if d == ",":
            ax.text(x + 0.1, 1.55, d, ha="center", va="center", fontsize=26, color=GREY)
            continue
        box(ax, x, 1.05, 0.72, 0.95, d, fc="#EAF2F9", ec=BLUE, fs=20)
    for x, w, v in zip([0.45, 1.45, 2.45, 4.55, 5.55], weights, vals):
        ax.text(x + 0.36, 2.18, w, ha="center", fontsize=10, color=BLUE)
        ax.text(x + 0.36, 0.72, v, ha="center", fontsize=8.5, color=GREY)
    ax.text(3.2, 0.28, "3·256 + 15·16 + 9·1 + 0/16 + 12/256 = 1017,046875",
            ha="center", fontsize=10, color=INK)
    ax.annotate("", xy=(6.35, 0.55), xytext=(6.35, 1.5),
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1))
    ax.text(6.45, 1.0, "váha\nklesá", fontsize=8, color=GREY, va="center")
    save(fig, "1a-1.png")


# ---------------------------------------------------------------- 1a-2
def fig_1a_2():
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 3.0); ax.axis("off")
    rows = [
        ("znak–velikost", ["1", "1", "0", "1"], VERM, "−5"),
        ("dvojkový doplněk", ["1", "0", "1", "1"], BLUE, "−5"),
        ("aditivní kód", ["0", "0", "1", "1"], GREEN, "−5 + 8 = 3"),
    ]
    for r, (label, bits, color, note) in enumerate(rows):
        y = 2.15 - r * 0.8
        ax.text(0.05, y + 0.28, label, fontsize=10, color=color, fontweight="bold")
        for i, b in enumerate(bits):
            box(ax, 2.0 + i * 0.55, y, 0.45, 0.5, b, fc="white", ec=color, fs=13)
        ax.text(4.45, y + 0.25, note, fontsize=9, color=GREY, va="center")
    ax.text(3.2, 0.18, "stejné číslo −5, tři různé čtyřbitové kódy",
            ha="center", fontsize=9, color=GREY)
    save(fig, "1a-2.png")


# ---------------------------------------------------------------- 1a-3
def fig_1a_3():
    """32-bit REAL layout only; the truncation is a separate figure."""
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.set_xlim(0, 7.37); ax.set_ylim(0, 2.5); ax.axis("off")
    x0, y0, h = 0.25, 1.05, 0.55
    w1, w2, w3 = 1.72, 4.95, 0.45
    ax.add_patch(Rectangle((x0, y0), w1, h, fc="#E6F4EC", ec=GREEN, lw=1.2))
    ax.add_patch(Rectangle((x0 + w1, y0), w2, h, fc="#E3F0FA", ec=BLUE, lw=1.2))
    ax.add_patch(Rectangle((x0 + w1 + w2, y0), w3, h, fc="#FDE7D6", ec=VERM, lw=1.2))
    ax.text(x0 + w1 / 2, y0 + h / 2, "exponent 8", ha="center", va="center",
            fontsize=10, color=GREEN)
    ax.text(x0 + w1 + w2 / 2, y0 + h / 2, "mantisa 23 bitů", ha="center", va="center",
            fontsize=11, color=BLUE)
    ax.text(x0 + w1 + w2 + w3 / 2, y0 + h / 2, "s", ha="center", va="center", fontsize=14, color=VERM)
    ax.text(x0 + w1 / 2, y0 + h + 0.12, "0–7", ha="center", fontsize=8, color=GREEN)
    ax.text(x0 + w1 + w2 / 2, y0 + h + 0.12, "8–30", ha="center", fontsize=8, color=BLUE)
    ax.text(x0 + w1 + w2 + w3 / 2, y0 + h + 0.12, "31", ha="center", fontsize=8, color=VERM)
    ax.text(3.685, 2.18, "32 bitů = 4 bajty: bit 0 vlevo, bit 31 vpravo",
            ha="center", fontsize=10, color=INK)
    ax.text(0.25, 0.55, "8 bitů: exponent", fontsize=8.5, color=GREEN, ha="left")
    ax.text(2.55, 0.55, "23 bitů: zlomek za „0,“", fontsize=8.5, color=BLUE, ha="left")
    ax.text(5.35, 0.55, "1 bit: znaménko", fontsize=8.5, color=VERM, ha="left")
    save(fig, "1a-3.png", balance=True)


def fig_1a_4():
    """Normalised 28-bit mantissa truncated to the stored 23 bits."""
    bits = list("1101100110000100011011101001")
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 2.7); ax.axis("off")
    bw, bh = 0.215, 0.42
    x0, y1, y2 = 0.25, 1.72, 1.12
    for i, bit in enumerate(bits):
        row, col = divmod(i, 14)
        x = x0 + col * bw
        y = y1 if row == 0 else y2
        kept = i < 23
        ax.add_patch(Rectangle((x, y), bw * 0.92, bh,
                               fc="#E3F0FA" if kept else "#FDE7D6",
                               ec=BLUE if kept else VERM, lw=0.9))
        ax.text(x + bw * 0.46, y + bh / 2, bit, ha="center", va="center",
                fontsize=7.2, color=INK)
    ax.text(x0, 2.45, "normalizovaná mantisa: 28 bitů", fontsize=9.5, color=INK)
    ax.text(x0, 0.78, "prvních 23 bitů se uloží", fontsize=8.5, color=BLUE)
    ax.text(x0 + 14 * bw, 0.78, "zbytek se zahodí", fontsize=8.5, color=VERM)
    ax.annotate("", xy=(x0 + 14 * bw + 5 * bw, 0.98), xytext=(x0 + 14 * bw, 0.98),
                arrowprops=dict(arrowstyle="<->", color=VERM, lw=1.1))
    ax.text(3.6, 0.34, "0,1101 1001 1000 0100 0110 1110 1001  →  0,1101 1001 1000 0100 0110 111",
            ha="center", fontsize=8.2, color=INK)
    save(fig, "1a-4.png")


def fig_1a_5():
    """Three arithmetic paths: what happens to mantissas and exponents."""
    rows = [
        ("Sčítání", "srovnej exponenty", "sečti mantisy", "normalizuj"),
        ("Násobení", "vynásob mantisy", "sečti exponenty", "normalizuj"),
        ("Dělení", "vyděl mantisy", "odečti exponenty", "normalizuj"),
    ]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 3.0); ax.axis("off")
    for r, (name, s1, s2, s3) in enumerate(rows):
        y = 2.35 - r * 0.75
        ax.text(0.05, y + 0.18, name, fontsize=10, color=INK, weight="bold")
        xs = [1.15, 3.05, 4.95]
        for x, text in zip(xs, (s1, s2, s3)):
            ax.add_patch(FancyBboxPatch((x, y), 1.65, 0.42,
                                        boxstyle="round,pad=0.03,rounding_size=0.06",
                                        fc="#E3F0FA" if r == 0 else "#E6F4EC",
                                        ec=BLUE if r == 0 else GREEN, lw=1.0))
            ax.text(x + 0.825, y + 0.21, text, ha="center", va="center", fontsize=8.4)
            if x < xs[-1]:
                ax.annotate("", xy=(x + 2.05, y + 0.21), xytext=(x + 1.68, y + 0.21),
                            arrowprops=dict(arrowstyle="->", color=GREY, lw=1.0))
    ax.text(0.05, 0.28, "Exponent se u sčítání jen srovnává; u násobení a dělení se s ním počítá.",
            fontsize=8.6, color=INK)
    save(fig, "1a-5.png")


# ---------------------------------------------------------------- 1b-1
def fig_1b_1():
    n = np.arange(1, 21)
    fig, ax = plt.subplots(figsize=(7.2, 3.3))
    curves = [
        ("O(1)", np.ones_like(n), GREY),
        ("log₂ n", np.log2(n), GREEN),
        ("n", n, BLUE),
        ("n log₂ n", n * np.log2(n), PURPLE),
        ("n²", n ** 2, ORANGE),
        ("2ⁿ", 2.0 ** n, VERM),
    ]
    for label, y, color in curves:
        ax.plot(n, y, color=color, lw=2, label=label,
                ls="--" if label == "n²" else "-")
        ax.text(n[-1] + 0.4, y[-1], label, color=color, fontsize=9, va="center")
    ax.set_yscale("log")
    ax.set_xlim(1, 23.5)
    ax.set_ylim(1, 3e6)
    ax.set_xlabel("velikost vstupu n")
    ax.set_ylabel("počet operací (log)")
    ax.grid(True, which="major", color="#E3E8ED", lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=8, ncol=2)
    ax.annotate("2²⁰ ≈ 1,0·10⁶", xy=(20, 1.048e6), xytext=(12.0, 5.0e5),
                fontsize=9, color=VERM, arrowprops=dict(arrowstyle="->", color=VERM, lw=1))
    save(fig, "1b-1.png")


# ---------------------------------------------------------------- 1b-2
def fig_1b_2():
    n = np.linspace(0, 10, 400)
    f = 3 * n ** 2 + 2 * n - 5
    g = 4 * n ** 2
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    ax.plot(n, f, color=BLUE, lw=2, label="f(n) = 3n² + 2n − 5")
    ax.plot(n, g, color=ORANGE, lw=2, label="g(n) = 4n²")
    ax.axvspan(1, 10, color="#FDF0E3", zorder=0)
    ax.axvline(1, color=GREY, lw=0.9, ls="--")
    ax.text(1.2, 250, "n₀ = 1", color=GREY, fontsize=9, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.text(5.4, 60, "zde je f(n) ≤ 4n²", color=VERM, fontsize=9, rotation=8)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 420)
    ax.set_xlabel("n")
    ax.set_ylabel("operace")
    ax.legend(loc="upper left", frameon=False, fontsize=9)
    ax.grid(True, color="#E3E8ED", lw=0.6)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "1b-2.png")


# ---------------------------------------------------------------- 2a-1
def fig_2a_1():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.2, 3.8),
                                   gridspec_kw={"height_ratios": [1, 1.25]})
    for ax in (ax1, ax2):
        ax.set_xlim(0, 7.2); ax.set_ylim(0, 1.6); ax.axis("off")
    ax1.text(0.05, 1.42, "pole: prvky leží za sebou", fontsize=10, fontweight="bold", color=BLUE)
    for i in range(5):
        box(ax1, 0.35 + i * 1.05, 0.55, 0.95, 0.55, f"A[{i}]", fc="#EAF2F9", ec=BLUE, fs=9)
        ax1.text(0.82 + i * 1.05, 0.3, f"{1000 + 4 * i}", ha="center", fontsize=7.5, color=GREY)
    ax1.text(5.9, 1.28, "adresa roste o s = 4", fontsize=8, color=GREY, ha="right")
    ax2.text(0.05, 1.42, "spojový seznam: uzly jsou rozeseté, spojuje je ukazatel",
             fontsize=10, fontweight="bold", color=GREEN)
    coords = [(0.35, 0.30), (2.2, 0.70), (4.05, 0.22), (5.9, 0.62)]
    for i, (x, y) in enumerate(coords):
        box(ax2, x, y, 0.85, 0.55, f"uzel {i}", fc="#E6F4EC", ec=GREEN, fs=8.5)
        ax2.text(x + 0.42, y - 0.14, f"{2040 + i * 512}", ha="center", fontsize=7, color=GREY)
        if i < 3:
            nx, ny = coords[i + 1]
            arrow(ax2, (x + 0.85, y + 0.28), (nx, ny + 0.28), color=GREEN, rad=-0.18)
    ax2.text(0.35, 1.00, "zac", fontsize=9, color=VERM)
    arrow(ax2, (0.45, 0.94), (0.60, 0.87), color=VERM)
    ax2.text(6.8, 0.5, "None", fontsize=8, color=GREY)
    save(fig, "2a-1.png")


# ---------------------------------------------------------------- 2a-2
def fig_2a_2():
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.9),
                             gridspec_kw={"width_ratios": [1.0, 1.0, 1.15]})
    for ax in axes:
        ax.set_xlim(0, 2.3); ax.set_ylim(0, 2.3); ax.axis("off")
    ax = axes[0]
    ax.text(1.15, 2.15, "zásobník (LIFO)", ha="center", fontsize=10, fontweight="bold", color=BLUE)
    for i, t in enumerate(["C", "B", "A"]):
        box(ax, 0.45, 0.35 + i * 0.45, 1.25, 0.4, t, fc="#EAF2F9", ec=BLUE, fs=10)
    ax.annotate("", xy=(1.95, 1.55), xytext=(1.95, 0.55),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.1))
    ax.text(2.05, 1.05, "push\npop", fontsize=7.5, color=BLUE, va="center")
    ax = axes[1]
    ax.text(1.15, 2.15, "fronta (FIFO)", ha="center", fontsize=10, fontweight="bold", color=GREEN)
    for i, t in enumerate(["A", "B", "C"]):
        box(ax, 0.25 + i * 0.62, 0.85, 0.55, 0.45, t, fc="#E6F4EC", ec=GREEN, fs=10)
    arrow(ax, (2.06, 1.07), (2.26, 1.07), color=GREEN, rad=0.0)
    ax.text(2.26, 0.55, "enqueue", fontsize=7, color=GREEN, ha="right")
    arrow(ax, (0.24, 1.07), (0.04, 1.07), color=GREEN, rad=0.0)
    ax.text(0.04, 0.55, "dequeue", fontsize=7, color=GREEN)
    ax = axes[2]
    ax.text(1.15, 2.15, "kruhová fronta", ha="center", fontsize=10, fontweight="bold", color=PURPLE)
    cx, cy, r = 1.15, 1.02, 0.62
    for i in range(8):
        th = 2 * np.pi * i / 8
        x, y = cx + r * np.cos(th), cy + r * np.sin(th)
        ax.add_patch(Circle((x, y), 0.17, fc="white", ec=PURPLE, lw=1))
        ax.text(x, y, str(i), ha="center", va="center", fontsize=7, color=INK)
    ax.annotate("front", xy=(cx + r, cy), xytext=(cx + 1.0, cy + 0.55),
                fontsize=7.5, color=VERM, arrowprops=dict(arrowstyle="->", color=VERM))
    ax.annotate("rear", xy=(cx + r * np.cos(-np.pi / 4), cy + r * np.sin(-np.pi / 4)),
                xytext=(cx + 0.95, cy - 0.55), fontsize=7.5, color=VERM,
                arrowprops=dict(arrowstyle="->", color=VERM))
    ax.text(cx, cy, "mod 8", ha="center", va="center", fontsize=8, color=PURPLE)
    save(fig, "2a-2.png")


# ---------------------------------------------------------------- 2b-1
def fig_2b_1():
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.set_xlim(0, 7.37); ax.set_ylim(0, 2.5); ax.axis("off")
    ax.text(3.6, 2.25, "adresa(A[i]) = 1000 + i · 4", ha="center", fontsize=12, color=INK)
    for i in range(5):
        x = 0.55 + i * 1.25
        fc = "#FDF0E3" if i == 3 else "#EAF2F9"
        ec = ORANGE if i == 3 else BLUE
        box(ax, x, 0.9, 1.05, 0.55, f"A[{i}]", fc=fc, ec=ec, fs=10)
        ax.text(x + 0.52, 0.62, str(1000 + 4 * i), ha="center", fontsize=8.5,
                color=ORANGE if i == 3 else GREY)
    ax.annotate("", xy=(4.6, 1.62), xytext=(0.55, 1.62),
                arrowprops=dict(arrowstyle="<->", color=GREY, lw=0.9))
    ax.text(2.6, 1.75, "+4 bajty za každý index", ha="center", fontsize=8.5, color=GREY)
    ax.text(3.6, 0.22, "A[3] je na 1012, bez ohledu na to, jak je pole dlouhé",
            ha="center", fontsize=9, color=ORANGE)
    save(fig, "2b-1.png")


# ---------------------------------------------------------------- 2b-2
def fig_2b_2():
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 3.0); ax.axis("off")
    ax.text(0.1, 2.55, "délka 4 / kapacita 4", fontsize=10, fontweight="bold", color=BLUE)
    for i in range(4):
        box(ax, 0.35 + i * 0.6, 1.75, 0.5, 0.45, str(10 + i), fc="#EAF2F9", ec=BLUE, fs=9)
    ax.text(2.75, 1.95, "plno", fontsize=9, color=VERM)
    arrow(ax, (2.95, 1.95), (3.65, 1.95), color=VERM)
    ax.text(3.3, 2.4, "append(14)", fontsize=8, color=VERM, ha="center")
    ax.text(4.05, 2.55, "délka 5 / kapacita 8", fontsize=10, fontweight="bold", color=GREEN)
    for i in range(8):
        filled = i < 5
        box(ax, 4.15 + i * 0.36, 1.75, 0.3, 0.45, str(10 + i) if filled else "",
            fc="#E6F4EC" if filled else "white", ec=GREEN if filled else GREY, fs=7.5)
    arrow(ax, (2.2, 1.35), (4.8, 0.7), color=GREY, rad=-0.12)
    ax.text(3.45, 0.62, "realokace: nové pole, kopie referencí", fontsize=8.5, color=GREY, ha="center")
    ax.text(0.1, 0.3, "append je O(1) amortizovaně: jen občas se celé pole zkopíruje",
            fontsize=9, color=INK)
    save(fig, "2b-2.png")


# ---------------------------------------------------------------- 2b-3
def fig_2b_3():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.3))
    for ax, title, order, color, formula in [
        (axes[0], "row-major", "row", BLUE, "1000 + (i·4 + j)·4"),
        (axes[1], "column-major", "col", GREEN, "1000 + (j·3 + i)·4"),
    ]:
        ax.set_xlim(0, 4.6); ax.set_ylim(0, 4.6); ax.axis("off")
        ax.text(2.3, 4.35, title, ha="center", fontsize=11, fontweight="bold", color=color)
        for i in range(3):
            for j in range(4):
                idx = i * 4 + j if order == "row" else j * 3 + i
                addr = 1000 + idx * 4
                fc = "#FDF0E3" if (i, j) == (1, 2) else ("#EAF2F9" if order == "row" else "#E6F4EC")
                ax.add_patch(Rectangle((0.35 + j * 0.9, 2.55 - i * 0.8), 0.82, 0.72,
                                       fc=fc, ec=color, lw=1))
                ax.text(0.76 + j * 0.9, 3.02 - i * 0.8, f"A[{i}][{j}]", ha="center", fontsize=7)
                ax.text(0.76 + j * 0.9, 2.72 - i * 0.8, str(addr), ha="center", fontsize=6.8, color=GREY)
        ax.text(2.3, 0.15, formula, ha="center", fontsize=8.5, color=GREY)
    axes[0].text(2.3, 0.55, "A[1][2] → 1024", ha="center", fontsize=9, color=ORANGE)
    axes[1].text(2.3, 0.55, "A[1][2] → 1028", ha="center", fontsize=9, color=ORANGE)
    save(fig, "2b-3.png")


# ---------------------------------------------------------------- 3a-2
def _gate_and(ax, x, y, s=1.0, color=BLUE):
    ax.add_patch(Rectangle((x, y), 0.5 * s, 0.55 * s, fc="white", ec=color, lw=1.4))
    ax.add_patch(Wedge((x + 0.5 * s, y + 0.275 * s), 0.275 * s, -90, 90,
                       fc="white", ec=color, lw=1.4))
    ax.plot([x + 0.5 * s, x + 0.5 * s], [y, y + 0.55 * s], color=color, lw=1.4)


def _gate_or(ax, x, y, s=1.0, color=GREEN, xor=False):
    from matplotlib.path import Path as MPath
    from matplotlib.patches import PathPatch
    w, h = 0.55 * s, 0.55 * s
    verts = [
        (x, y + h), (x + 0.18 * s, y + h), (x + 0.55 * s, y + h / 2),
        (x + 0.18 * s, y), (x, y), (x + 0.18 * s, y + h / 2), (x, y + h),
    ]
    codes = [MPath.MOVETO, MPath.CURVE3, MPath.CURVE3, MPath.CURVE3, MPath.LINETO,
             MPath.CURVE3, MPath.CURVE3]
    ax.add_patch(PathPatch(MPath(verts, codes), fc="white", ec=color, lw=1.4))
    if xor:
        verts2 = [(x - 0.12 * s, y + h), (x + 0.06 * s, y + h / 2), (x - 0.12 * s, y)]
        ax.add_patch(PathPatch(MPath(verts2, [MPath.MOVETO, MPath.CURVE3, MPath.CURVE3]),
                               fc="none", ec=color, lw=1.4))


def fig_3a_2():
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 3.4); ax.axis("off")
    _gate_and(ax, 0.35, 2.35, 0.9, BLUE)
    ax.text(0.75, 2.15, "AND", fontsize=7.5, ha="center", color=BLUE)
    _gate_or(ax, 2.0, 2.35, 0.9, GREEN)
    ax.text(2.4, 2.15, "OR", fontsize=7.5, ha="center", color=GREEN)
    _gate_or(ax, 3.7, 2.35, 0.9, PURPLE, xor=True)
    ax.text(4.1, 2.15, "XOR", fontsize=7.5, ha="center", color=PURPLE)
    ax.add_patch(Polygon([[5.7, 2.35], [6.25, 2.62], [5.7, 2.9]], closed=True,
                         fc="white", ec=ORANGE, lw=1.4))
    ax.add_patch(Circle((6.31, 2.62), 0.05, fc="white", ec=ORANGE, lw=1.4))
    ax.text(5.95, 2.15, "NOT", fontsize=7.5, ha="center", color=ORANGE)

    # half adder: the pair x, y feeds XOR (sum) and AND (carry)
    box(ax, 1.9, 1.05, 1.0, 0.42, "XOR", fc="white", ec=PURPLE, fs=9)
    box(ax, 1.9, 0.4, 1.0, 0.42, "AND", fc="white", ec=VERM, fs=9)
    for y in (1.38, 1.18):
        ax.text(1.42, y, "x" if y == 1.38 else "y", fontsize=8, color=INK,
                ha="right", va="center")
        arrow(ax, (1.47, y), (1.88, y), color=INK, lw=0.9)
    for y in (0.72, 0.52):
        ax.text(1.42, y, "x" if y == 0.72 else "y", fontsize=8, color=INK,
                ha="right", va="center")
        arrow(ax, (1.47, y), (1.88, y), color=INK, lw=0.9)
    arrow(ax, (2.9, 1.26), (3.55, 1.26), color=PURPLE)
    ax.text(3.65, 1.26, "součet = x ⊕ y", fontsize=9, color=PURPLE, va="center")
    arrow(ax, (2.9, 0.61), (3.55, 0.61), color=VERM)
    ax.text(3.65, 0.61, "přenos = x ∧ y", fontsize=9, color=VERM, va="center")
    save(fig, "3a-2.png")


# ---------------------------------------------------------------- 3a-3
def fig_3a_3():
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    ax.set_xlim(0, 7.2); ax.set_ylim(0, 2.7); ax.axis("off")
    steps = [
        ("ohodnocení\nx₁ x₂", "1 0", BLUE),
        ("řádek\ntabulky", "f = 1", BLUE),
        ("minterm\n(pro 1)", "x₁ ∧ ¬x₂", GREEN),
        ("UDNF\nOR mintermů", "x₁ ∧ ¬x₂", GREEN),
    ]
    xs = [0.2, 1.85, 3.55, 5.35]
    for (top, bottom, color), x in zip(steps, xs):
        box(ax, x, 0.75, 1.45, 1.05, "", fc="white", ec=color)
        ax.text(x + 0.72, 1.5, top, ha="center", va="center", fontsize=8.5, color=color)
        ax.text(x + 0.72, 1.0, bottom, ha="center", va="center", fontsize=9.5, color=INK)
    for x in [1.68, 3.38, 5.18]:
        arrow(ax, (x, 1.27), (x + 0.16, 1.27), color=GREY)
    ax.text(3.6, 2.3, "z pravdivostní tabulky k formule", ha="center", fontsize=10, color=INK)
    ax.text(3.6, 0.35, "pro UKNF se berou řádky s 0 a literály se obrátí",
            ha="center", fontsize=8.5, color=GREY)
    save(fig, "3a-3.png")


# ---------------------------------------------------------------- graphviz helper
def pad_png(path, margin=28):
    im = Image.open(path).convert("RGB")
    bg = Image.new("RGB", im.size, "white")
    bbox = ImageChops.difference(im, bg).getbbox()
    if bbox:
        im = im.crop(bbox)
        canvas = Image.new("RGB", (im.size[0] + 2 * margin, im.size[1] + 2 * margin), "white")
        canvas.paste(im, (margin, margin))
        canvas.save(path)


def dot_png(dot: str, name: str, width_hint=None):
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "g.dot"
        dst = Path(tmp) / "g.png"
        src.write_text(dot, encoding="utf-8")
        subprocess.run(["dot", "-Tpng", "-Gdpi=220", str(src), "-o", str(dst)],
                       check=True, capture_output=True)
        Image.open(dst).save(OUT / name)
    pad_png(OUT / name)
    print("wrote", name)


# ---------------------------------------------------------------- 3b-1
def fig_3b_1():
    dot = """
digraph G {
  graph [bgcolor="white", nodesep=0.45, ranksep=0.55];
  node [shape=circle, style=filled, fillcolor="#EAF2F9", color="#0072B2",
        fontname="DejaVu Sans", fontsize=11, width=0.55, fixedsize=true];
  edge [color="#5B6B7B", penwidth=1.2];
  10 -> 5; 10 -> 15; 5 -> 3; 5 -> 7; 15:sw -> 12:n; 3 -> 1;
  { rank=same; 5; 15; }
  { rank=same; 3; 7; 12; }
}
"""
    dot_png(dot, "3b-1.png")


# ---------------------------------------------------------------- 3b-2
def fig_3b_2():
    left = """
digraph G {
  graph [bgcolor="white", nodesep=0.3, ranksep=0.45];
  node [shape=circle, style=filled, fillcolor="#EAF2F9", color="#0072B2",
        fontname="DejaVu Sans", fontsize=10, width=0.48, fixedsize=true];
  edge [color="#5B6B7B", penwidth=1.1];
  11 -> 3; 11 -> 14; 3 -> 1; 3 -> 7; 7:se -> 10:n; 14:sw -> 12:n;
  11 [fillcolor="#FDF0E3", color="#D55E00"];
  3 [fillcolor="#FDF0E3", color="#D55E00"];
  7 [fillcolor="#FDF0E3", color="#D55E00"];
  10 [fillcolor="#FDF0E3", color="#D55E00"];
  { rank=same; 3; 14; }
}
"""
    right = """
digraph G {
  graph [bgcolor="white", nodesep=0.25, ranksep=0.35];
  node [shape=box, style="rounded,filled", fillcolor="#E6F4EC", color="#009E73",
        fontname="DejaVu Sans", fontsize=10, width=0.45, height=0.32];
  edge [color="#5B6B7B", penwidth=1.1];
  5 -> 10 -> 15 -> 20 -> 25;
}
"""
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i, dot in enumerate([left, right]):
            src = Path(tmp) / f"g{i}.dot"
            dst = Path(tmp) / f"g{i}.png"
            src.write_text(dot, encoding="utf-8")
            subprocess.run(["dot", "-Tpng", "-Gdpi=220", str(src), "-o", str(dst)],
                           check=True, capture_output=True)
            paths.append(dst)
        ims = [Image.open(p).convert("RGB") for p in paths]
        h = max(im.height for im in ims)
        ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
        gap = 30
        canvas = Image.new("RGB", (sum(im.width for im in ims) + gap, h), "white")
        x = 0
        for im in ims:
            canvas.paste(im, (x, 0))
            x += im.width + gap
        canvas.save(OUT / "3b-2.png")
    pad_png(OUT / "3b-2.png")
    print("wrote 3b-2.png")


# ---------------------------------------------------------------- 3b-3
def fig_3b_3():
    before = """
digraph G {
  graph [bgcolor="white", nodesep=0.55, ranksep=0.55];
  node [shape=record, style=filled, fillcolor="#EAF2F9", color="#0072B2",
        fontname="DejaVu Sans", fontsize=10];
  edge [color="#5B6B7B", penwidth=1.1];
  root [label="{10|12}"];
  child [label="{3|5|7}", fillcolor="#FDF0E3", color="#D55E00"];
  mid [label="…", style="filled,dashed", fillcolor="white", color="#8A97A5", fontcolor="#8A97A5"];
  right [label="…", style="filled,dashed", fillcolor="white", color="#8A97A5", fontcolor="#8A97A5"];
  root -> child; root -> mid; root -> right;
}
"""
    after = """
digraph G {
  graph [bgcolor="white", nodesep=0.55, ranksep=0.55];
  node [shape=record, style=filled, fillcolor="#EAF2F9", color="#0072B2",
        fontname="DejaVu Sans", fontsize=10];
  edge [color="#5B6B7B", penwidth=1.1];
  root [label="{5|10|12}"];
  left [label="{3}"];
  right [label="{7}"];
  mid [label="…", style="filled,dashed", fillcolor="white", color="#8A97A5", fontcolor="#8A97A5"];
  far [label="…", style="filled,dashed", fillcolor="white", color="#8A97A5", fontcolor="#8A97A5"];
  root -> left; root -> right; root -> mid; root -> far;
}
"""
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i, dot in enumerate([before, after]):
            src = Path(tmp) / f"g{i}.dot"
            dst = Path(tmp) / f"g{i}.png"
            src.write_text(dot, encoding="utf-8")
            subprocess.run(["dot", "-Tpng", "-Gdpi=220", str(src), "-o", str(dst)],
                           check=True, capture_output=True)
            paths.append(dst)
        ims = [Image.open(p).convert("RGB") for p in paths]
        h = max(im.height for im in ims)
        ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
        gap = 40
        top = 46
        canvas = Image.new("RGB", (sum(im.width for im in ims) + gap, h + top), "white")
        draw = ImageDraw.Draw(canvas)
        x = 0
        for label, im in zip(("před", "po"), ims):
            canvas.paste(im, (x, top))
            draw.text((x + im.width // 2 - 26, 8), label, fill="#333333", font=ImageFont.truetype("C:/Windows/Fonts/DejaVuSans.ttf", 26))
            x += im.width + gap
        canvas.save(OUT / "3b-3.png")
    pad_png(OUT / "3b-3.png")
    print("wrote 3b-3.png")


# ---------------------------------------------------------------- 3b-4
def _tnode(ax, x, y, label, color=BLUE, fill="#EAF2F9", r=0.048):
    ax.add_patch(Circle((x, y), r, facecolor=fill, edgecolor=color, lw=1.4, zorder=3))
    ax.text(x, y, label, ha="center", va="center", fontsize=9, zorder=4)


def _tedge(ax, a, b):
    ax.plot([a[0], b[0]], [a[1], b[1]], color="#5B6B7B", lw=1.2, zorder=1)


def fig_3b_4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.2))
    for ax in (ax1, ax2):
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    pos = {
        "4": (0.50, 0.80), "2": (0.27, 0.52), "6": (0.73, 0.52),
        "1": (0.14, 0.24), "3": (0.40, 0.24), "5": (0.60, 0.24), "7": (0.86, 0.24),
    }
    for a, b in [("4", "2"), ("4", "6"), ("2", "1"), ("2", "3"), ("6", "5"), ("6", "7")]:
        _tedge(ax1, pos[a], pos[b])
    for k, (x, y) in pos.items():
        hot = k in ("4", "2", "1")
        _tnode(ax1, x, y, k, color=VERM if hot else BLUE,
               fill="#FDF0E3" if hot else "#EAF2F9")
    ax1.set_title("vyvážený: výška 2", fontsize=10, color=BLUE, pad=2)
    ax1.text(0.5, 0.04, "hledání 1: 3 porovnání", ha="center", fontsize=8.5, color=INK)

    for i, k in enumerate("1234567"):
        y = 0.84 - i * 0.112
        if i:
            _tedge(ax2, (0.5, 0.84 - (i - 1) * 0.112), (0.5, y))
        _tnode(ax2, 0.5, y, k, color=VERM, fill="#FDF0E3", r=0.042)
    ax2.set_title("degenerovaný: výška 6", fontsize=10, color=VERM, pad=2)
    ax2.text(0.5, 0.02, "hledání 1: 7 porovnání", ha="center", fontsize=8.5, color=INK)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.04, wspace=0.12)
    save(fig, "3b-4.png")


# ---------------------------------------------------------------- 3b-5
def fig_3b_5():
    fig, ax = plt.subplots(figsize=(7.2, 2.8))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    def node(x, y, label, color, fill):
        ax.scatter([x], [y], s=560, facecolors=fill, edgecolors=color,
                   linewidths=1.4, zorder=3)
        ax.text(x, y, label, ha="center", va="center", fontsize=9, zorder=4)

    # before: 3 -> 2 -> 1 (left chain), heights differ by 2
    bp = {"3": (0.30, 0.72), "2": (0.18, 0.44), "1": (0.06, 0.16)}
    for a, b in [("3", "2"), ("2", "1")]:
        _tedge(ax, bp[a], bp[b])
    for k, (x, y) in bp.items():
        node(x, y, k, VERM, "#FDF0E3")
    ax.text(0.18, 0.92, "před: rozdíl výšek 2", ha="center", fontsize=9, color=VERM)

    # after: 2 root, 1 left, 3 right (balanced)
    ap = {"2": (0.72, 0.55), "1": (0.60, 0.25), "3": (0.84, 0.25)}
    for a, b in [("2", "1"), ("2", "3")]:
        _tedge(ax, ap[a], ap[b])
    for k, (x, y) in ap.items():
        node(x, y, k, GREEN, "#E6F4EC")
    ax.text(0.72, 0.92, "po: rozdíl výšek 0", ha="center", fontsize=9, color=GREEN)

    ax.add_patch(FancyArrowPatch((0.38, 0.48), (0.52, 0.48), arrowstyle="-|>",
                                 mutation_scale=14, lw=1.5, color=GREY))
    ax.text(0.45, 0.53, "rotace vpravo", ha="center", fontsize=8, color=GREY)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02)
    save(fig, "3b-5.png")


def main():
    fig_1a_1(); fig_1a_2(); fig_1a_3(); fig_1a_4(); fig_1a_5()
    fig_1b_1(); fig_1b_2()
    fig_2a_1(); fig_2a_2()
    fig_2b_1(); fig_2b_2(); fig_2b_3()
    fig_3a_2(); fig_3a_3()
    fig_3b_1(); fig_3b_2(); fig_3b_3(); fig_3b_4(); fig_3b_5()


if __name__ == "__main__":
    main()
