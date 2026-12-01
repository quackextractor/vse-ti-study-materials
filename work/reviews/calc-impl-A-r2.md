# Implementation review A (as-is quality) - round 2

Reviewer A. 2026-11-30. Read-only. Method: `PyMuPDF` text/links/outline extraction,
130-900 dpi renders in `work/render/calcA2-*.png`, plus a geometric overlay of
`calc_data.KEYS` and the exact ring ellipse on the source photo. Checked all 24 pages
of `07`, the TOC and sample content pages of `08`. No source file or PDF was edited.

Deliverables reviewed:
- `work/out/07-kalkulacka-cviceni.pdf` - 24 pages, 34 TOC entries, 34 internal links
- `work/out/08-teorie-vse.pdf` - 38 pages, 39 outline entries, 38 internal links

## Verdict: REVISE

**Score: 37 / 50** (was 24 / 50 in r1 - real improvement)

| # | Dimension | Score |
|---|---|---|
| 1 | Correctness of numbers and answers | 8 / 10 |
| 2 | Figure fidelity (rings, screens, LCD mask) | 7 / 10 |
| 3 | Layout and readability | 4 / 8 |
| 4 | TOC and navigation | 7.5 / 8 |
| 5 | Czech language | 5 / 7 |
| 6 | Exam usefulness | 5.5 / 7 |

The three big r1 failures are gone: every case screen now belongs to its own case, the
photo LCD is covered, the 08 TOC no longer has a wrong page number, and 08 finally has
its `PDF s. N` stamp. What is left is one wrong ring on a key that two cases press, a
crude LCD mask, and a mathematical falsehood inherited from guide 1a.

---

## Verified fixed (do not re-raise)

- **Screens.** All 18 screen images are distinct xrefs (7, 9, 12, 15, 19, 21, 24, 27,
  30, 32, 36, 38, 42, 44, 47, 50, 54, 57). Visually checked 11 pages (4, 5, 6, 7, 8,
  10, 11, 13, 15, 19, 20, 21): each screen shows its own expression and result.
  `p13` now shows `3.04140932×10^64` for `50!`, `p21` shows `2147483648`, `p5` shows
  `14 → 1110`. r1 B1 is fixed.
- **Forbidden sub/sup glyphs.** Scan of U+2070-209C, U+00B2/B3/B9 over all pages of both
  PDFs: **0 hits**. r1 B3 is fixed.
- **08 TOC numbers.** 38 entries, printed number = link target = heading page for all 38
  (verified by matching the first 20 characters of each title inside the target page).
  `Spojový seznam v Pythonu 16` is now followed by `Zásobník a fronta 16`, pages
  increase inside each topic, and the page break sits at the end of topic `2a`. r1 B4
  and the split minor are fixed.
- **08 page stamp.** `PDF s. N` present on pages 2-38 (N == page index); cover carries
  `PDF s. 1`. The TOC page explains `Čísla stran jsou strany tohoto sloučeného PDF`, so
  the two numbering systems (guide-local `strana 1 / 6` + merged `PDF s. 4`) are now
  documented. r1 B5 is fixed.
- **Cover typo.** `Obsah követuje` is now `Obsah pokračuje`. r1 major 6 is fixed.
- **PDF1 TOC.** 34 entries, both dotted leaders and page numbers align to a single right
  edge (leaders end at x = 538.4, numbers at 545); all 34 printed numbers equal the link
  target and the heading page. r1's "TOC structure" objection is moot under the amended
  34-entry plan.
- **1017 / 3756 / 553-16B / 24 / 104 / ED / 1.125899907e15 / 1.215766546e19 /
  3.04140932e64 / 1.099511628e12 / 11.57407407 / 19.93156857 / 1012 / 1024 / 2050 /
  8 / 2147483648** - all 18 final displays recomputed correctly, and every answer on
  `p23` (759, 1011110111, 110100, 34, 1.099511628e12 with 1 099 511 627 776, 1.551121004e25
  with 15 511 210 043 330 985 984 000 000, 1 157,4 dne, 2040, 2104, {2,7} = 132 = 0x84,
  h = 4 / 16, and the helper values 17541 AND 644) matches. E1-2's key path is no longer
  spliced. r1 major 7 is fixed.
- **Legend caption, Part 2 on its own page, 24 pages inside 22-26, no text overflow**
  (block-bbox scan against the 18/12 mm frame is clean on all 24 pages), no `■`/U+FFFD.

---

## Blocker

### 1. `OPTN` ring is on the key *below* OPTN (p10, p19)
`calc_figures.render_photo` draws `KEYS["OPTN"] = (143, 705)`. On the photo the OPTN
keycap ends at about y = 690, so the ring (centre 705, radius 23) sits in the gap and
over the `∑` key underneath. Seen at 900 dpi on `calcA2-p10.png` and `calcA2-p19.png`:
the table says `OPTN → 3` and the picture points one key lower.
Both `3-1` (p10) and `7-1` (p19) press OPTN, so the guide teaches the wrong key twice.
**Fix:** `KEYS["OPTN"] = (143, 688)` (or measure the keycap box) and re-render; the same
row is also wrong for `CALC` (unused, but it rings the `∛` key).
**Also:** `KEYS["ON"] = (650, 560)` is ~35 px right of the ON keycap (lands on bare body
right of the key). Not pressed by any case, but fix it before it is.

Everything else rings correctly: I checked at high zoom MENU, SHIFT, x2, xbox, log, ln,
minus, dms, inv, sin, cos, tan, lparen, rparen, sd, mplus, all 20 digits/operators, and
the rings sit on the keycap - the r1 "rings on shift labels" defect is fixed. The function
row is ~8-10 px high (the ring's top edge touches the keycap edge) but stays on the key.

## Majors

1. **The LCD mask is crude and cuts the printed `CLASSWIZ` logo** (all 18 photo pages,
   e.g. `calcA2-p10.png` at 300 dpi). `render_photo` paints a rounded rect
   `(140,200)-(655,450)`; it covers the spreadsheet (good) but its top edge runs straight
   through the red `CLASSWIZ` wordmark, it overshoots the screen's right edge onto the
   bezel, and ~1-2 px of the green LCD is left showing at the left edge. It reads as a
   black rectangle pasted over the device, not as an off screen.
   **Fix:** clamp to the LCD glass (about `(160,238)-(612,505)`) and draw a slightly
   off-green `#1D2A1F` fill with a 1 px dark rim, or better, paste a real `fx-991EX`
   LCD crop of the correct state at the same size. Also start the mask 4 px above the
   spreadsheet header so no green is left at the left edge.
2. **Wrong mathematics on 08 p4 and p5** (inherited from `01-1a-cisla.pdf`, but printed
   in the deliverable): "`0,12 znamená 1/2 , 0,012 znamená 1/4`" and on p5
   "`0,12 = 1/2 , 0,012 = 1/4 , 0,0012 = 1/8`". As set, 0,12 -> 1/2 is false; the
   intended text was `0,1² = 1/10²`, `0,01² = 1/10⁴`, `0,001² = 1/10⁶` and the superscript
   exponents plus the `10` were lost when superscripts were flattened to plain digits.
   A student copying this gets the rule backwards.
   **Fix:** rewrite as `0,1² = 1/10² = 0,01` (and the two neighbours), using `<super>`
   markup so the exponent stays visible; re-check every `1/x` on 08 pages 4-7.
3. **Eighteen case pages carry a 20-30 % dead column.** The photo occupies the left
   half and the screen panel only the top right, so on every case page a ~200 x 250 pt
   void sits right of the photo above the table (`calcA2-p06.png`, `p13.png`,
   `p21.png`). Combined with `p22` (53 % blank) and `p24` (65 % blank) the guide reads
   airy rather than dense, even at 24 pages.
   **Fix:** move the screen panel down to sit beside the photo's lower half, or put the
   "Chytráky" block in that void. `p24` (Tahák, 8 rows) and the missing appendix
   (`Příloha - když kalkulačka neposlouchá`: error messages, mode reset, 32-bit range)
   would share one page naturally and remove the emptiest page of the document.

## Minors

- **Key-path cells still wrap mid-arrow** on `p7` (`… → 1 →` / `1 → =`) and `p15`
  (step 3 breaks `… → 1 →` / `0`), `p8`, `p16`. A hanging indent or a `&nbsp;` before
  each arrow fixes it.
- **Caption widows** on `p5`, `p8`, `p19`, `p21`: second line is only `1110.`, `1000.`,
  `0010.`. Shorten the caption to `Obr. 1-2: kroužky = klávesy z tabulky. Displej: 1110.`
- **`Low byte ED`** (p10 Chytráky) and **`low byte ED`** (p24 Tahák) are English inside
  Czech text; use `nízký bajt ED`.
- **`x-1` instead of `x^-1`** on `p11`, `p13`, `p24` (`SHIFT + x-1 je faktoriál`,
  `C je x-1`). The guide spells powers as `2^50` everywhere; use `x^-1` so it is not
  read as "x minus one".
- **08 cover wording** still says `jen je přidán otisk strany v celku` - assertively
  jargon. `číslo vpravo dole je strana tohoto spojeného PDF` is what a student parses.
- **08 TOC leaders stop 42 pt (15 mm) short of the page number** on all 38 rows
  (dots end x = 497, numbers start x = 539). Uniform and tidy now, but the number reads
  as floating in its own column. Widen the leader tab to 532 pt.
- **08 has six section-end pages that are 68-70 % blank** (`p9`, `p14`, `p20`, `p26`,
  `p32`, `p38`) - inherited from the single-guide PDFs, not a merge defect, but the
  merged file could be 34 pages by letting the next topic start on the same page.
- **`v Části 1`** (`p22`) - mid-sentence capital; `v části 1`.
- **E1-1 path style** (`p23`) reads `MENU 3, HEX, 2F7 =, DEC` (commas) while Part 1 uses
  `→`. Use arrows for consistency, and `2 → F → 7` so the reader sees the `tan` key map
  to F.
- **`E1-2` duplicates `B je °' "`** in its path line and again as `E1-3`; drop it from
  E1-2's path.
- **p3 legend photo still carries case 1-1's orange rings** (visible on
  `calcA2-p03.png`). A legend illustration should be a clean photo, or the caption must
  say `příklad označení`.
- **File size 8.5 MB** for 24 pages, because 18 photos are stored as ~694 KB PNGs
  (`work/calc-fig/*-photo.png`, 220 dpi). Exporting them as JPEG q = 85 would land the
  PDF near 2 MB with no visible loss at print size.
- **`Displej` column** still prints state names (`Main Menu`, `Base-N`, `Hex`,
  `Calculate`). Naming the column `Displej` promises screen text; either rename it
  `Stav` or show what the LCD really prints (`  [Hex] 3F9`). Cosmetic, not a
  comprehension blocker.

## What works

- TOC of 07 is flawless: 34 entries, real dot leader, every printed number equals the
  link target and the heading page (all 34 checked).
- Mock screen styling is convincing (`[Hex]`, `[Bin]`, 32-bit padding, two-line binary,
  right-aligned result) and every screen is now the right case.
- Part 1 step tables are genuinely worked (keys in order, why, display, result), the two
  `Chytráky` per family add the trap rather than repeat the answer, and Part 2 is open
  with answers only on p23.
- Arithmetic and units are correct everywhere I recomputed, including the four Part 2
  derivations and the two `AND` masks.
- Czech is clean apart from the items above; no `követuje`, no AI filler, no emoji.
