from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from calc_data import CALC_IMAGE, EXAMPLES, KEYS, KEY_LABEL

OUT = Path(__file__).resolve().parents[1] / "calc-fig"
FONT = "C:/Windows/Fonts/DejaVuSans.ttf"
MONO = "C:/Windows/Fonts/DejaVuSansMono.ttf"
MONO_B = "C:/Windows/Fonts/DejaVuSansMono-Bold.ttf"

VERMILLION = "#D55E00"
GREEN_BG = "#D8E8C8"
GREEN_INK = "#17351A"
GREEN_EDGE = "#6F7F63"


def _font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def _wrap_text(draw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    """Wrap a long expression at spaces, then hard-break very long words."""
    lines: list[str] = []
    current = ""
    for paragraph in text.split("\n"):
        for word in paragraph.split(" "):
            trial = word if not current else f"{current} {word}"
            if draw.textlength(trial, font=font) <= max_width:
                current = trial
                continue
            if current:
                lines.append(current)
            while draw.textlength(word, font=font) > max_width:
                cut = len(word)
                while cut > 1 and draw.textlength(word[:cut], font=font) > max_width:
                    cut -= 1
                lines.append(word[:cut])
                word = word[cut:]
            current = word
        if current:
            lines.append(current)
            current = ""
    return lines or [""]


def _mask_lcd(im: Image.Image, draw: ImageDraw.ImageDraw) -> None:
    """Cover the unrelated table with a plausible switched-off LCD."""
    scale = 760 / Image.open(CALC_IMAGE).width
    sx0, sy0, sx1, sy1 = [round(v * scale) for v in (150, 278, 635, 448)]
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((sx0, sy0, sx1, sy1), radius=10, fill=255)
    gradient = Image.new("RGB", im.size, "#20261F")
    gd = ImageDraw.Draw(gradient)
    top, bottom = (54, 66, 50), (24, 31, 22)
    for y in range(sy0, sy1 + 1):
        t = (y - sy0) / max(1, sy1 - sy0)
        color = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom))
        gd.line((sx0, y, sx1, y), fill=color)
    im.paste(gradient, (0, 0), mask)
    draw.polygon(
        [(sx0 + 8, sy0 + 6), (sx1 - 42, sy0 + 6), (sx0 + 74, sy1 - 8), (sx0 + 8, sy1 - 8)],
        fill=(255, 255, 255, 10),
    )
    draw.rounded_rectangle((sx0, sy0, sx1, sy1), radius=10, outline="#6F7F63", width=2)


def render_photo(example, index: int, out_dir: Path = OUT) -> Path:
    """Annotate every key press in one case."""
    case = example.cases[index - 1]
    presses = [(key, step_i) for step_i, step in enumerate(case.steps) for key in step.keys]
    im = Image.open(CALC_IMAGE).convert("RGB")
    scale = 760 / im.width
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    draw = ImageDraw.Draw(im, "RGBA")
    # the owner's photo has an unrelated statistics table on the LCD; mask it
    _mask_lcd(im, draw)
    font = _font(FONT, 54)
    done: set[str] = set()
    for key, _step_i in presses:
        if key in done:
            continue
        done.add(key)
        x, y = KEYS[key]
        x, y = round(x * scale), round(y * scale)
        draw.ellipse((x - 28, y - 23, x + 28, y + 23), outline=VERMILLION, width=4)
    out = out_dir / f"{example.code}-{index}-photo.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=88, optimize=True, dpi=(220, 220))
    return out


def render_cover() -> Path:
    im = Image.open(CALC_IMAGE).convert("RGB")
    scale = 760 / im.width
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    draw = ImageDraw.Draw(im, "RGBA")
    _mask_lcd(im, draw)
    out = OUT / "cover-photo.jpg"
    im.save(out, quality=88, optimize=True, dpi=(220, 220))
    return out


def render_screen(example, index: int, out_dir: Path = OUT) -> Path:
    case = example.cases[index]
    w, h = 760, 300
    im = Image.new("RGB", (w, h), GREEN_BG)
    draw = ImageDraw.Draw(im, "RGBA")
    for x in range(0, w, 20):
        draw.line((x, 0, x, h), fill=(23, 53, 26, 16), width=1)
    for y in range(0, h, 20):
        draw.line((0, y, w, y), fill=(23, 53, 26, 16), width=1)
    draw.rectangle((0, 0, w - 1, h - 1), outline=GREEN_EDGE, width=3)
    arrow = "→" in case.tag
    if arrow:
        a, b = [x.strip() for x in case.tag.split("→", 1)]
        tag = f"[{a}] → [{b}]"
    elif case.tag:
        tag = case.tag.split('→')[-1]
    elif example.mode == "Calculate":
        tag = "Math"
    else:
        first = case.result.split("\n")[0]
        if first.startswith("0000 "):
            tag = "Bin"
        elif len(first) == 8 and all(ch in "0123456789ABCDEF" for ch in first):
            tag = "Hex"
        elif len(first) == 11 and all(ch in "01234567" for ch in first):
            tag = "Oct"
        else:
            tag = "Dec"
    label = tag if (tag == "Math" or arrow) else f"[{tag}]"
    draw.text((18, 10), label, font=_font(FONT, 28), fill=GREEN_INK)
    expr = case.screen_expr or case.expression
    size = 32 if len(expr) <= 24 else 28
    expr_font = _font(MONO, size)
    lines_expr = _wrap_text(draw, expr, expr_font, w - 36)
    y_expr = 66
    for line in lines_expr:
        draw.text((18, y_expr), line, font=expr_font, fill=GREEN_INK)
        y_expr += size + 6
    lines = case.result.split("\n")
    longest = max(len(x) for x in lines)
    rsize = 42 if longest <= 18 else (30 if longest <= 28 else 24)
    rsize = max(30, rsize)
    f = _font(MONO_B, rsize)
    y = h - 16 - rsize * len(lines)
    for line in lines:
        box = draw.textbbox((0, 0), line, font=f)
        draw.text((w - 18 - (box[2] - box[0]), y), line, font=f, fill=GREEN_INK)
        y += rsize + 4
    out = out_dir / f"{example.code}-{index+1}-screen.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=88, optimize=True, dpi=(220, 220))
    return out


def render_keycap(key: str, out_dir: Path = OUT) -> Path:
    x, y = KEYS[key]
    im = Image.open(CALC_IMAGE).convert("RGB")
    box = (max(0, x - 46), max(0, y - 38), min(im.width, x + 46), min(im.height, y + 38))
    crop = im.crop(box).resize((184, 152), Image.LANCZOS)
    out = out_dir / f"key-{key.replace('*', 'x')}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    crop.save(out, dpi=(220, 220))
    return out


def render_keymap(example, out_dir: Path = OUT) -> Path:
    presses = [(key, i) for i, (key, _step) in enumerate(
        [(k, None) for case in example.cases for step in case.steps for k in step.keys], start=1)]
    cell_w, cell_h = 104, 96
    cols = 7
    rows = (len(presses) + cols - 1) // cols
    im = Image.new("RGB", (cols * cell_w, rows * cell_h), "white")
    draw = ImageDraw.Draw(im, "RGBA")
    num_font = _font(FONT, 26)
    for n, (key, _i) in enumerate(presses, start=1):
        col = (n - 1) % cols
        row = (n - 1) // cols
        x0 = col * cell_w
        y0 = row * cell_h
        draw.rounded_rectangle((x0 + 4, y0 + 4, x0 + cell_w - 4, y0 + cell_h - 4), radius=8,
                               fill="#F4F1EA", outline="#C9C2B4", width=2)
        draw.text((x0 + 8, y0 + 4), str(n), font=num_font, fill=VERMILLION)
        kx, ky = KEYS[key]
        src = Image.open(CALC_IMAGE).convert("RGB")
        box = (max(0, kx - 46), max(0, ky - 36), min(src.width, kx + 46), min(src.height, ky + 36))
        crop = src.crop(box).resize((88, 64), Image.LANCZOS)
        im.paste(crop, (x0 + 10, y0 + 28))
        draw.text((x0 + 10, y0 + 94 - 18), KEY_LABEL[key], font=_font(FONT, 14), fill="#333333")
    out = out_dir / f"{example.code}-keys.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=88, optimize=True, dpi=(220, 220))
    return out


def render_all() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for ex in EXAMPLES:
        for i in range(len(ex.cases)):
            render_photo(ex, i + 1)
        for i in range(len(ex.cases)):
            render_screen(ex, i)
        for case in ex.cases:
            for step in case.steps:
                for key in step.keys:
                    render_keycap(key)


if __name__ == "__main__":
    render_cover()
    render_all()
    print(f"OK figures: {sum(len(ex.cases) for ex in EXAMPLES)} photos, {len(EXAMPLES)} screens, keycaps in {OUT}")
