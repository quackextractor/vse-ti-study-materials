# Implementation review A (as-is: usability + visuals), round 2b

Reviewer A. Date 2026-11-30. Read-only (no source or deliverable edits).
Method: PyMuPDF text/links/outline/image-xref extraction on both files; every embedded
figure identified by pixel-hash against `work/calc-fig/*.png`; vermillion-ring centres
detected in all 18 photo PNGs and compared with `calc_data.KEYS` and with each case's
step-key set; 5x crops of the keypad; numeric recomputation of every printed value.

## Verdict: REVISE

**Score: 38 / 50**

| # | Dimension | Score |
|---|---|---|
| 1 | Numbers and key paths correct | 5 / 5 |
| 2 | Rings land on the keycap named in the table | 4 / 5 |
| 3 | Screen per case, differs where the result differs | 5 / 5 |
| 4 | Part 1 genuinely worked, display column truthful | 4 / 5 |
| 5 | Part 2 open, answers only at the end | 3 / 5 |
| 6 | PDF 1 TOC: 34 entries, numbers, links, leaders | 4 / 5 |
| 7 | PDF 2 TOC: 38 entries, numbers, leaders, stamp | 3 / 5 |
| 8 | Layout, overflow, orphans, page balance | 3 / 5 |
| 9 | Czech language | 3 / 5 |
| 10 | Budget 22–26, glyph and stamp gates | 4 / 5 |

Round-1 blockers that are now genuinely closed: per-case screens (all 18 pages show
their own figure), per-case rings, dashboard mask, Unicode sub/sup (0 hits in either
file), PDF 1 page count 24 → 23, PDF 2 stamps on all 38 pages, 2a TOC page (heading is a
real 21 pt H1 on p15), and the `követuje` typo.

## Blockers

None.

## Majors

1. **p23, E1 answer block is still spliced** (r1 major 7, not fixed). The E1-2 key line
   reads `klávesy: pak BIN. Součet: BIN, 11101 + 10111 =, HEX. B je °' ".` — three
   fragments in one cell: the tail of E1-1's path (`pak BIN.`), E1-2's path, and E1-3's
   answer, which then repeats verbatim on the next line `E1-3: °' " (klávesa B)`.
   Fix: E1-1 `MENU 3, HEX, 2F7 =, DEC; pak BIN`; E1-2 `BIN, 11101 + 10111 =, HEX`;
   E1-3 `°' " (B)`.
2. **p23, E1-1 key path does not produce the second printed value.** The answer states
   `759; 1011110111_2` but the path ends at `DEC`, so a student following it never sees
   the binary. Fix: append `; BIN`.
3. **p2 of `08-teorie-vse.pdf`, dot leaders stop ~76 pt short of the page number.**
   Every row's dots end at x = 463 (or 476), the number is right-aligned at x = 533–544,
   leaving a 2.5 cm blank gap visible at 200 dpi. PDF 1 does this correctly (dots run to
   x = 538, flush with the number). Fix: build the leader as a right-aligned fill whose
   width is `number_x − title_end − 2`, as in PDF 1's `TableOfContents`.
4. **"Displej" column prints mode names, not screen text.** `Base-N` (p5, p6, p8, p10),
   `Calculate` (p13 `Vstup do Calculate`, p16) are not strings the LCD ever shows; the
   device shows the icon menu. Only `Dec/Bin/Oct/Hex` are real indicators. Fix: rename the
   column `Stav` or print the actual indicator (`[Dec]`, `[Hex]` …) and put the menu icon
   name in the `Proč` cell.

## Minors

- p16, step 2 Displej wraps mid-arrow: `1 → ×10^x` / `→ 6 → )`. Add `&nbsp;` before each
  arrow or widen the cell 2 mm.
- p10 trap still says `Low byte ED = 1110 1101`; the result line above it correctly says
  `bajt ED`. Use `nízký bajt` in both.
- p22 is 55 % empty (last text at y = 377 of 842). All ten prompts of Part 2 are on the
  page, so nothing is missing, but the sheet reads as unfinished; either lift the type or
  move the E3 block down.
- Cover has no date (plan §4.1 asks for one); the only date is inside the Tahák sources
  line on p23.
- PDF 1 TOC link rectangles cover only the title text (e.g. 69→173 pt), not the dot
  leader or the page number, so clicking the number is dead. Wrap the whole row.
- Plan §4.1 orders family 1 as `14 → 3F9`; the PDF starts with 3F9 (p4) and puts 14 on
  p5. Harmless, but the plan and the file disagree.
- Family 4 gained a fourth case `4-4 · 2^40` (p14) to reach 18; the plan lists only three
  for that family while also claiming 18 total. Update the plan, not the PDF.

## What is verified

- **Rings, all 18 cases.** Detected ring centres equal `KEYS` for every case and the ring
  set equals the union of keys in that case's step table (7, 6, 9, 8, 7, 7, 10, 7, 7, 7,
  7, 11, 9, 8, 10, 11, 11, 6 rings). The nine requested cases — 1-1 p4, 1-2 p5, 1-3 p6,
  2-1 p8, 3-1 p10, 4-3 p13, 5-2 p16, 7-1 p19, 8-1 p20 — each land on the named keycap;
  5x crops show MENU, x², x□, tan and = fully inside their keys. Two cosmetic offsets:
  the x²/x□/log rings clip the shift-label row by ~6 px, and the `=` ring sits ~8 px
  left of the key centre.
- **Screens.** 18 distinct screen PNGs, one per case; every case page contains its own
  `Case.result` string; no page repeats a family-mate's figure. p9's photo is
  byte-identical to p8's only because 2-1 and 2-2 press the same key set — correct.
- **Numbers.** 2^50, 3^40, 50! (all 65 digits), 2^31 recomputed exactly; 19.93 s,
  11.574 d, 2050/0802, 1012, 1024, h = 3/8 and h = 4/16 all reproduce. Part 2: 759 and
  1011110111, 110100 = 34, 1 099 511 627 776, 25! = 1.551121004×10^25, 1157.4 d,
  2040, 2104, {2,7} = 132 = 00000084, h = 4/16.
- **PDF 1 TOC.** 34 rows, 34 links, printed = link = heading page for all 34; dots run
  flush to the number; leader is a real fill, not a fixed stub.
- **PDF 2 TOC.** 38 rows, printed = link = heading page for 38/38 (BST verified against a
  13 pt span on p35, not the 9.5 pt body mention on p33); `2a · Datové struktury` is a
  visible heading on p15; `PDF s. N` stamp on all 38 pages.
- **Gates.** 23 pages (within 22–26); zero U+2070–U+209C / U+00B2/B3/B9 / `■` / `\ufffd` /
  raw `<sub>` in either file; no content line outside the frame; no orphan heading or
  caption; no genuinely empty page.
