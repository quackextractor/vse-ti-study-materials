# Implementation review A (as-is: usability + visuals), round 1

Reviewer A. Date 2026-11-30. Method: rendered all 24 pages of
`work/out/07-kalkulacka-cviceni.pdf` at 110 dpi (`work/review-render/07-*.png`), zoomed
crops of the keypad, PyMuPDF extraction of text/outline/links/images, and pages 2–4 plus
content pages of `work/out/08-teorie-vse.pdf`. Read `calc_data.py`, `calc_figures.py`,
`build_calc_pdf.py`, `merge_theory.py` and the plan. No file was edited.

## Verdict: REVISE

**Score: 24 / 50**

| # | Dimension | Score |
|---|---|---|
| 1 | Numbers and key paths correct | 4 / 5 |
| 2 | Rings land on the right keycaps | 1 / 5 |
| 3 | Screen mock shows the case it belongs to | 1 / 5 |
| 4 | Part 1 genuinely worked | 4 / 5 |
| 5 | Part 2 open, answers only at the end | 3 / 5 |
| 6 | PDF 1 TOC dotted and clickable | 3 / 5 |
| 7 | PDF 2 TOC correct and clickable | 2 / 5 |
| 8 | Layout, overflow, orphan pages | 2 / 5 |
| 9 | Czech language | 3 / 5 |
| 10 | Budget, no bloat, glyph/stamp gates | 1 / 5 |

The numbers are right. I recomputed 1017, 3756, 553/16B, 2050 = 0x0802, 11.574, 19.93,
1012, 1024, h = 3 / 8 leaves, 2147483648, and the exercises 759 / 101110111, 110100 = 34,
2040, 2104, {2,7} = 132 = 00000084, h = 4 / 16. All match. The failure is in the
presentation layer: the picture points at the wrong keys, and the picture of the display
shows a different example.

---

## Blockers

### B1. Screen mock lies on 10 of the 18 case pages
Pages **5, 6, 7, 9, 12, 13, 14, 16, 18, 21** each show the *first* case's screen.
Confirmed two ways: the embedded image xref is identical to the family's first page
(p4/p5/p6/p7 all use xref 7; p11–p14 all use xref 20; p15/p16 xref 26; p17/p18 xref 30;
p20/p21 xref 37), and the caption contradicts the picture on the same page.

Worst examples:
- p5 (`1-2 · 14₁₀ → binárně`) displays `[Hex→Dec] 3F9 → 1017`; caption says
  "displej ukazuje výsledek 0000 … 1110".
- p13 (`4-3 · 50!`) displays `2^50 → 1.125899907×10^15`; caption says `3.04140932×10^64`.
- p21 (`8-2 · 2^31 uzlů`) displays `2^3 → 8`; caption says `2147483648`.

Cause: `calc_figures.render_screen(example)` takes `example.cases[0]`, and
`build_calc_pdf.screen(code)` is keyed by example code only.
**Fix:** key the figure on the case index (`f"{code}-{i+1}-screen.png"`) and pass the
`Case` into `render_screen(case, mode, ...)`. Secondary cases that do not deserve a
picture should drop the screen cell entirely (see B6) — but they must never show another
case's result.

### B2. Rings are off-centre and sit on printed shift labels
Pages 4–21. The visual test at 100 % shows rings that are ambiguous or plainly on the
wrong spot:
- `x²`, `x□`, `log`, `ln` (all at `y = 800` in `calc_data.KEYS`) land in the shift-label
  row `x! C · sin⁻¹ D · cos⁻¹ E`, i.e. ~50 px above the keycap centre (grid crop
  `work/review-render/grid.png` puts those keycaps at y ≈ 745–790).
- `(−)`, `°' "`, `x⁻¹`, `sin`, `cos`, `tan` (`y = 860`) sit ~28 px below the keycap centre,
  on the bottom shadow; on p10 the ring intended for `sin` visually straddles the gap
  between `x⁻¹` and `sin`.
- Digits are also horizontally off: on p11 the `5` ring is centred on the 4/5 boundary and
  the `2` ring on the left edge of `2` (crop `zoom-p11pad.png`).
- `MENU` (524, 526) is on the printed word `MENU`, not on the round key below it.
- `=` (601, 1263) is on the `≡ ≈` label above the `=` key.

This breaks the one thing the photo exists for. The plan (§3.2, Task 2) promised a crop
test that asserts each ring centre lies inside the keycap and not on a shift label; it is
not in `check_calc_data.py`.
**Fix:** re-measure every key as a keycap bounding box (x0, y0, x1, y1) rather than a
centre, derive centres from the boxes, and assert in `check_calc_data.py` that
`centre ± (34, 28)` stays inside the box and does not overlap the label band above it.
Plot the boxes over the photo once and check all 41 keys before rebuilding.

### B3. Forbidden Unicode sub/superscript glyphs in the text layer
65 occurrences on 12 pages: `₁` ×9, `₂` ×19, `₆` ×5, `₀` ×4, `₈` ×3, `²` ×9, `⁻` ×8,
`¹` ×7, `⁶` ×1 (pages 2, 4–11, 13, 15, 16, 19, 21–24). The plan (§9) and
`study-guide-authoring` both ban U+2080–U+209C, U+2070–U+207F and U+00B2/B3/B9 in the
final text layer. The TOC and every heading carry `3F9₁₆`, `14₁₀`, `n²`, `x⁻¹`.
**Fix:** convert at the point of building a `Paragraph`/`Heading` (regex
`([₀-₉]) → <sub>\1</sub>` mapped back to ASCII, `² → <super>2</super>`), keep the raw
subscript form only in `calc_data.py` labels, and add the glyph scan to
`check_calc_pdf.py` so the gate cannot regress.

### B4. PDF 2 TOC has a wrong, non-monotonic page number
`08-teorie-vse.pdf` p2 prints `Spojový seznam v Pythonu …. 16` immediately followed by
`Zásobník a fronta …. 15`; the heading is really on merged page 16 (verified by text
search). The link also goes to 15.
Cause: `merge_theory.section_page()` accepts spans with `size >= 10`, so body text on the
previous page wins the match — exactly the failure the plan warned about (§8.2: "accept
only spans whose font size is >= 13 pt").
**Fix:** raise the threshold to the H2 size (13 pt), search from the first content page,
match the first 30 characters, and assert in the checker that pages within one topic are
strictly increasing.

### B5. PDF 2 promises a page stamp it does not have
No page of `08` contains `PDF s.` (checked all 38). The cover says "je přidán otisk strany
v celku", and the merged pages still foot with the original `strana 3 / 6`. A student who
reads "Semilogaritmický tvar a REAL …. 6" in the TOC opens page 6 and finds `strana 3 / 6`
and no "6" anywhere. The plan requires a 7 pt gray `PDF s. N / TOTAL` at
`(width-58, 16)` on every merged page (§8.2).
**Fix:** stamp in `merge_theory.main()` before writing (PyMuPDF `insert_text` per page),
and either keep the cover wording accurate or replace it with one line that explains the
two numbering systems.

### B6. 24 pages of which about ten are half empty; the planned appendix is missing
The plan (§9) sets 14–18 pages; Task 3 asserts 16–22. The build emits one full block
(photo + screen + table + result) per *case*, so 18 cases inflate the file to 24 pages.
Measured whitespace: p3 ~80 % empty, p5 ~35 %, p6/p7 ~40 %, p12 ~55 %, p13 ~60 %,
p22 ~75 %, p24 ~85 %. The same photo is reprinted 4× for family 1 and 4× for family 4,
pointing at keys that do not belong to those cases (B1/B2).
Also promised and absent: the appendix "Příloha – když kalkulačka neposlouchá" (error
messages, mode reset, 32-bit range, exam checklist — plan §4.1 p16) and the legend /
screen legend that p3 announces ("Jak číst").
**Fix:** follow §4.1 literally — one page per family: photo once for the primary case,
then a compact "Další případy" table (task | key path | display) for the other 1–3 cases.
Add the appendix page. That lands at 14–16 pages with no information lost.

---

## Majors

1. **Key labels carry a mode that is not active** (p11, p12, p13, p14, p15, p16, p21).
   In Calculate mode the table prints `x□ (HEX)`, `x² (DEC)`, `log (BIN)` — e.g. p15
   step 2 reads `1 → ×10ˣ → 6 → x² (DEC)` for a squaring, and p16 `log (BIN)` for a
   decimal log. `KEY_LABEL` in `build_calc_pdf.py:57` is global; the Base-N function of
   each key must only be shown when `example.mode == "Base-N"`, otherwise `x□`, `x²`,
   `log`, `ln` plain.
2. **The "Displej" column shows state names, not screen text** (every step table). Values
   like `Main Menu`, `Base-N`, `Hex`, `Dec`, `Calculate` are not strings the device ever
   prints; the real screen shows the icon menu and a status line. A student comparing the
   column with the LCD finds nothing. Rename the column `Stav` or replace the values with
   what the LCD shows (icon name / `[Hex]` indicator).
3. **Part 2 breaks mid-exercise** (p21→p22). `E2` heading and `E2-1` sit at the bottom of
   p21, `E2-2`, `E2-3` and all of `E3` on p22, leaving p22 75 % empty. Each exercise
   should be one `KeepTogether` on its own page, as the plan (§4.1) lays out.
4. **PDF 2 dotted TOC is not a leader.** Dots are a fixed-count string appended to the
   text (34 − len(text) − 4·level), so they stop 20–90 mm short of the number, differ in
   length between neighbours, and two entries end in a stub `..`. On p2 the `1a` and `2a`
   rows visibly truncate. Use the same `reportlab` `TableOfContents` (or a right-aligned
   dot `.` fill) that works in PDF 1.
5. **PDF 1 TOC structure deviates from the contract.** 34 entries (every case) instead of
   the 16 in `TOC_PDF1`/§9, and `TOC_PDF1` is dead code — the TOC is generated from
   `Heading` flowables, so `Příloha` and `Jak číst tento tahák` in the data never appear.
   Listing `1-1 … 8-2` turns a 14-page guide into a book index. Keep the 16-entry shape and
   delete or wire up `TOC_PDF1` so the two cannot drift.
6. **Czech error on the cover of 08:** "Obsah **követuje** na další straně."
   (Hungarian `követ`). Correct: "Obsah **pokračuje** na další straně." Also
   "jen je přidán otisk strany v celku" is not Czech an ordinary student parses; write
   "číslo v obsahu je strana tohoto spojeného PDF".
7. **Answers E1 path is spliced wrongly** (p23). `answer_steps` has two chunks for three
   answers, so `E1-2` is followed by "pak BIN. Součet: …", which is the second half of
   `E1-1`'s path, and `E1-3` gets no path line. Split `E1`'s path into three chunks or
   print the whole `answer_steps` once under `E1`.

## Minors

- p5 caption widow: the last line is `1110.` alone; p8 `1000.`; p19 `0010.` — the caption
  is centred but too long for one line at 8 pt with `<b>` values. Shorten to
  "Obr. 1-2: kroužky = klávesy z tabulky. Displej: 1110.".
- `Low byte ED = …` (p10) mixes English into Czech; use "nízký bajt".
- `Výsledek:` repeats the last row of `Displej` verbatim on 18 pages; it earns its place
  only when it adds the Czech answer (`11,574 dne`, `h = 3, listů 8`).
- Step 3 on p15 wraps the display cell onto a second line with a lone `0`
  (`÷ 8.64×10^10` / `0`). Widen the Displej column by 2 mm or shorten the string.
- Key-path cells wrap mid-arrow on p7 (`… → 1 →` / `1 → =`) and p16
  (`… → 1 →` / `×10ˣ → 6 → )`); a hanging indent or `&nbsp;` before each arrow fixes it.
- PDF 1 cover has no date (the plan asks for one); the date appears only in the Tahák
  sources line.
- PDF 1 TOC page 2 has ~25 % dead space at the bottom; with a 16-entry TOC it would fit
  comfortably (see major 5).
- PDF 2 TOC page 2 stops after two rows of `2b`, page 3 starts at `Statické a dynamické
  pole`; split at a topic boundary (`n = 17`) instead of an arbitrary `20`.
- Heading notation is inconsistent: `2^50`, `10^6`, `2^31` (caret) next to `n²`, `log₂ n`
  (glyphs). Pick one; caret everywhere is the safe choice until B3 is fixed.
- `08` outline has 39 entries and 38 links, and every printed number I spot-checked
  (4, 10, 15, 21, 27, 33) matches the outline — only B4 is wrong.

## What already works

- Every worked number and every exercise answer recomputes correctly; `calc_data.py` is a
  single source of truth and no number is retyped in the builder.
- PDF 1 TOC is a real dotted leader with 34 entries and 34 internal links; each link's
  target page equals the printed number (checked all 34 y-positions against the outline).
- PDF 1 Part 1 is genuinely worked: keys in order, why, display, result, 2 traps per
  family. Part 2 is genuinely open and answers sit on p23, separated from the prompts.
- No text overflows the frame on any of the 24 pages (block-bbox scan against the
  18 mm/12 mm margins is clean), and no `■`/`\ufffd` anywhere; the 12 `□` are all in
  `x□`.
- Mock screen styling is convincing: `[Hex]`/`[Bin]` tag, monospace expression,
  right-aligned bold result, 32-bit padding and two-line BIN exactly as the device shows.
- `08` keeps the six guides byte-for-byte and the outline has the right 6 + 32 shape.
