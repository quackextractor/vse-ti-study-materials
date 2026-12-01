# Implementation review B (against the plan), round 1

Reviewer B. Date 2026-11-30. Timeboxed to 10 minutes, read-only (no source edits).

Method: PyMuPDF extraction of outline, TOC-page spans and their positions, every
LINK_GOTO rect with its target page, per-page text, image xrefs plus MD5 of each
embedded image, span bounding boxes vs page rect, and span-vs-span overlap. Rendered
pages 3, 22, 23 at 100 dpi and zoomed 150-300 dpi crops of the photos and screen mocks
on pages 3, 4, 5, 10, 13, 19, 21. Cross-checked against
`docs/superpowers/plans/2026-11-30-calculator-pdf.md` (revision 3) and
`work/scripts/check_calc_pdf.py`.

## Verdict: REVISE

**Score: 29 / 50**

| # | Dimension | Score |
|---|---|---|
| 1 | Numbers and display strings correct | 4 / 5 |
| 2 | Rings land on the right keycaps | 1 / 5 |
| 3 | Screen mock matches its own case | 4 / 5 |
| 4 | Part 1 families genuinely worked | 4 / 5 |
| 5 | Part 2 open, split, answers at the end | 2 / 5 |
| 6 | PDF 1 TOC numbers, dots, links | 4 / 5 |
| 7 | PDF 2 TOC numbers, dots, links | 4 / 5 |
| 8 | Layout, overflow, page balance | 2 / 5 |
| 9 | Czech, reading order | 3 / 5 |
| 10 | Plan budget and gates | 1 / 5 |

What passes cleanly: TOC integrity on both files, all six spot numbers, the 18 case
screens, and text-layer geometry. What fails is the photo overlay and the Part 2 /
answer layout.

---

## 1. Tables of contents

**PDF 1 (`07-kalkulacka-cviceni.pdf`, 24 pages, page 2).** 34 entries, 34 `LINK_GOTO`
rects, 0 problems. For every entry the printed number, the link target and the page
where the heading text actually appears are the same value:

- first "Jak číst tento průvodce" 3 / 3 / 3
- "1 · Převody mezi soustavami" 4 / 4 / 4
- "4-3 · 50!" 13 / 13 / 13
- "8-2 · 2^31 uzlů" 21 / 21 / 21
- last "Tahák" 24 / 24 / 24

No entry is missing a page number, no entry lacks a link, no dots are missing.

**PDF 2 (`08-teorie-vse.pdf`, 38 pages, pages 2-3).** 38 entries (6 topics + 32
sections), 38 `LINK_GOTO` rects, 0 problems. All 32 section entries were paired
number-to-link automatically: printed number == link target for 32/32, and the heading
really sits on that page (matched on a >=13 pt span, first occurrence from page 4).
The 6 topic rows (4, 10, 15, 21, 27, 33) also match their links. Total 38 = 1 cover +
2 TOC + 35 guide pages, exactly as §4.2 predicts.

Caveat, not a defect: the 6 topic entries point at each guide's first page, where
"1a · Čísla a numerické datové typy" exists only as the small running header, not as an
H2. Clicking lands correctly; the label just is not a visible heading on the target page.

Outline: PDF 1 has 34 entries (levels 1/2). PDF 2 has 39 = 7 level-1 (cover title
"Teorie TI" + 6 topics) + 32 level-2; §8.2 and Task 4 say 6 top-level.

## 2. Six spot numbers

All six pass, each on the expected page and with the padded device string:

| Check | Expected | Found |
|---|---|---|
| 3F9_16 | 1017 | "Výsledek: 1017", p4 |
| 7254_8 | 3756 | "Výsledek: 3756", p6 |
| 101101011_2 | 16B_16 | p7 shows `00000000553` (OCT, 11 digits) then `0000016B` (HEX, 8 digits), callout "553_8 = 16B_16" |
| −19 low byte | ED | p10 `FFFFFFED` -> `OPTN 3` + `tan tan` -> `000000ED`, plus "bajt ED = 1110 1101" |
| n^2 at 1e6 | 11.57 days | p15 screen `11.57407407`, callout "11,574 dne" |
| A[3] | 1012 | p17 `1000+3×4` -> `1012` |

Independent recomputation agrees: 0x3F9=1017, 0o7254=3756, 0b101101011=0o553=0x16B,
0xFFFFFFED & 0xFF = 0xED, 10^12/86400/10^6 = 11.57407407, 1000+3*4 = 1012. The five
other worked results I sampled are also right (11000, 1101000, 1.125899907e15,
1.215766546e19, 3.04140932e64, 19.93156857, 1024, 2050 = 00000802).

## 3. Case pages: screens and geometry

18 case pages (p4-p21), 18 distinct screen PNGs: xrefs 7, 9, 11, 13, 16, 18, 21, 24,
26, 28, 30, 33, 35, 38, 40, 43, 46, 48 with 18 distinct MD5s, no repeat. I opened the
rendered mocks on p5 and p13 and they show their own case, not a family sibling
(p5 `[Dec→Bin] 14 -> 0000 0000 0000 1110`; p13 `Math 50! -> 3.04140932×10^64`).

Review A's blocker B1 ("screen mock lies on 10 of 18 pages", same xref per family) does
not reproduce: the embedded images are byte-distinct per page and the pixels are correct.

Text geometry: 0 spans outside the page box on either PDF (no negative coordinates, no
overflow past 595.28 x 841.89 pt), 0 span-over-span overlaps above 28-30 % of the
smaller box, no image drawn outside the page. No text sits under an image rect either.

---

## Blockers

### B1. The ring overlay points at the wrong keys on the photo (all 18 case pages, p4-p21, and p3)

The photo is the same annotated bitmap per family (p4-p7 xref 3, p8-p9 xref 15, p11-p14
xref 23, p15-p16 xref 32, p17-p18 xref 37, p20-p21 xref 45), so the defect is systematic,
not per page.

Evidence from the 200 dpi crop of p10 (case 3-1, path `MENU 3, DEC, (−)A 1 9, =, HEX,
OPTN 3, tan tan, =`):

- rings are drawn in the **left margin, outside the calculator body** (x ≈ 6-8 mm, two
  of them, at the height of the `OPTN` row and the `1` row);
- rings sit on **printed shift labels, not keycaps**: `ALPHA`, the `10^x / e^x / log`
  label row (two overlapping ellipses), `RCL`, `ENG`;
- every key the table actually asks for is **unringed**: `9`, `tan`, `x□ (HEX)`, `=`,
  `3`, `(−) A`.

Same on p4 (case 1-1, `3F9 -> DEC`): rings on `7`, `1`, `0`, `.`, `ALPHA`, `ENG` and the
label row, no ring on `MENU`, `3`, `x□`, `tan`, `9`, `=` or `x²`.

This is plan §7.1 ("ring centre inside the keycap, ring must not cover a printed shift
label") and review-round-2 closure B1 ("all key centres remeasured") failing in the
shipped PDF. Likely root cause: the embedded photo is 1500 x 1871 px, i.e. aspect 1.247,
while §3.1/§7.1 describe the source as 759 x 1420 (aspect 1.871). A `KEYS` table
measured in the 759x1420 space and applied to a 1871-px-tall render shifts every ring
up by roughly one key row - which is exactly the error visible.

### B2. The owner's unrelated LCD spreadsheet is still legible on every page that carries the photo (p1, p3, p4-p21)

§7.1 requires masking the owner's table with a dark rounded rectangle. The mask covers
only the left ~25 % of the display and juts past the bezel; the rest of the LCD is
untouched: the spreadsheet cells read `179 176 176 / 175 171 182 / 175 175 177 / 179,6
176,2 177,55` and the formula bar reads `mean(D1:D40)`. Visible on the cover, on the
explainer page and on all 18 case pages at 100 dpi.

Two problems in one: the figure contradicts the product (a Casio ClassWiz does not run a
spreadsheet), and the owner's unrelated document is printed in a handout.

---

## Majors

### M1. Part 2 is not split, and the answer page mis-attaches one key path (p22, p23)

Plan §4.1 wants p12 = Part 2 intro + E1, p13 = E2, p14 = E3. Actual: all three exercises
plus the Part 2 intro on **p22** (upper 40 % only, lower 55 % blank), all answers on
**p23** (upper 45 % only, lower 55 % blank). Two nearly empty pages next to each other is
the direct cause of the 24-page count.

On p23 the E1 answer block is broken: E1-1's path is printed in two pieces around E1-2's
answer.

```
E1-1: 759; 1011110111_2
MENU 3, HEX, 2F7 =, DEC        <- E1-1, part 1
E1-2: 110100_2 = 34_16
pak BIN. Součet: BIN, 11101 + 10111 =, HEX. B je °' ".   <- E1-1 part 2 + E1-2 path + E1-3
E1-3: °' " (klávesa B)
```

As printed, "pak BIN" reads as an instruction for E1-2, E1-2's own hex path is buried
mid-sentence, and E1-3's answer appears twice. The E2 and E3 blocks pair path-under-answer
correctly, so this is one broken paragraph, not the table design.

### M2. Page 3 "Jak číst" uses the case-1 annotated photo, contradicting its own legend (p3)

The image is byte-identical to p4 (xref 3, MD5 90fee3a973), so the legend page shows the
rings of the 3F9 case. The caption says "kroužky ukazují klávesy z tabulky", but the
"Legenda kláves" table lists MENU, SHIFT, OPTN, x□, x^-1, (−), °' ", log/ln, ×10^x, Ans -
none of which is ringed, while the ringed keys (7, 1, 0, ., ENG, ALPHA) are absent from
the table. §4.1 asked for key groups with a legend 1-8, which does not exist.

### M3. Page budget overrun (24 pages)

§9 says PDF 1 must be 14-18 pages; Task 3 says the builder asserts 16-22. Actual 24,
i.e. 2 over the builder's own upper bound and 6 over the plan. `check_calc_pdf.py` has no
page-count assertion at all (it only checks `len(toc) >= 30`, links, screen xrefs,
glyphs), so the gate silently passes a violation of its own plan.

### M4. TOC contract changed from 16 entries to 34 without updating the plan

§6 and Task 3 say `TOC_PDF1` is a 16-entry list and the check asserts "TOC has 16
entries". The shipped TOC has 34: the 16 structural entries plus one per case (18). The
result is better than the plan, but the plan, the checker (`>= 30`) and the PDF now
disagree, and §11's "TOC contract" bullet is unverifiable. Either the plan gets a revision
or the extra case entries get dropped.

---

## Plan mismatches (the four asked for, plus what surfaced)

1. **Page budget** - PDF 1: 24 vs 14-18 (§9) and 16-22 (Task 3). PDF 2: 38, matches §4.2
   exactly. No assert enforces the budget (M3).
2. **TOC contract** - 34 entries vs 16 in §6/Task 3 (M4). Links and numbers are correct,
   so this is bookkeeping, not breakage.
3. **Missing Part 2 split** - E1/E2/E3 share p22 and the answers share p23 (§4.1 wanted
   one page each), which is also where the M1 reading-order break appears.
4. **Base-N padding** - correct, no mismatch: BIN two 16-bit lines (p5, p8, p9, p19),
   HEX 8 digits (`0000016B`, `FFFFFFED`, `000000ED`, `00000802`), OCT 11 digits
   (`00000000553`), DEC unpadded (`1017`, `3756`, `2050`, `2147483648`). Only deviation is
   cosmetic: the mode tag on the mock is `[Dec→Bin]` instead of the device's `[Dec]` /
   `[Bin]` (§7.3), and `Math` is used correctly for Calculate.
5. **Exact vs display** - consistent where both appear (p23 prints both: "1.099511628×10^12
   (přesně 1 099 511 627 776)", "1.551121004×10^25 (přesně 15 511 210 043 330 985 984 000
   000)"). Two nits: Part 1 p11-p14 never prints the exact integer for 2^50 / 3^40 / 50! /
   2^40, so the reader cannot check the 10-digit rounding; and p15 step 3 shows
   "÷ 8.64×10^10" in the "Displej" column where the device would show the whole expression.

Further mismatches outside the four:

- **Appendix replaced** (p24): §4.1 p16 asked for error messages, mode reset, 32-bit range
  and a pre-exam checklist. p24 is a one-page "Tahák" reference table. Error messages, mode
  reset and the checklist are missing; the 32-bit range only appears as "32 bitů".
- **Family 4 gained a 4th case**: `4-4 · 2^40` (p14) is not in §4.1's list (2^50, 3^40,
  50!) and duplicates exercise E2-1 verbatim, which weakens both.
- **Family 1 order flipped**: primary is 3F9 (p4), 14→bin is second (p5). §3.5 makes 1a-1
  the 14→bin case; harmless but the outline no longer matches §4.1's order.
- **Case 8-1 result loosened**: the primary screen ends on `8` (leaves) while the case is
  "n = 15 -> h = 3"; caption "displej ukazuje výsledek 8" and callout "h = 3, listů 8" do
  not agree on what the final screen shows.
- **`work/scripts/check_merged_pdf.py` does not exist** (§5, Task 5). The merged-PDF
  assertions were folded into `check_calc_pdf.py`, whose merged branch checks neither link
  targets nor the 6+32 outline, so §8.2's "every link target equals the recorded page" is
  not gated.
- **PDF 2 outline level 1 = 7** (cover title + 6 topics) vs "6 top-level" (§8.2, Task 4).
- **PDF 2 page stamp** is `PDF s. N` on every page, no `/ TOTAL` as §4.2/§8.2 specify.
  Position bottom-right and 7 pt gray are right.

---

## Could not verify

- Ring placement on the remaining 4 distinct photos (families 2, 5, 6, 8; p8, p15, p17,
  p20). I checked the two byte-identical families on p4/p10 and the shared p3/p19 image;
  the coordinate error is systematic, so I did not re-crop all of them.
- Whether the actual fx-991EX pads OCT to 11 digits and wraps BIN into exactly two 16-bit
  lines. Manual text was not re-opened inside the timebox; the PDF's variant is at least
  internally consistent.
- Grayscale print output of the mock screens and of the orange rings (raster only).
- Whether `1a-4`'s nine-digit BIN entry (`101101011`) is accepted without a leading zero on
  the device.
