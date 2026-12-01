# Implementation review B (against the plan), round 2b

Reviewer B. Date 2026-11-30. Read-only. Method: PyMuPDF 2.2 on both deliverables
(page boxes, span sizes/positions, LINK_GOTO rects vs printed numbers vs heading
pages, image xref + MD5 + placement rect, outline, glyph scan); pixel analysis of
all 18 annotated photos (vermillion `#D55E00` mask vs the `KEYS` table in
`work/scripts/calc_data.py`) plus 3x/4x page crops of p3, p4, p10; manual check in
`work/manual-fx991.txt`; both checkers run.

## Verdict: REVISE

**Score: 38 / 50** (r1: 29/50)

| # | Dimension | r1 | now |
|---|---|---|---|
| 1 | Numbers and display strings correct | 4 | 4 |
| 2 | Rings land on the right keycaps | 1 | 5 |
| 3 | Screen mock matches its own case | 4 | 4 |
| 4 | Part 1 families genuinely worked | 4 | 4 |
| 5 | Part 2 open, split, answers at the end | 2 | 2 |
| 6 | PDF 1 TOC numbers, dots, links | 4 | 5 |
| 7 | PDF 2 TOC numbers, dots, links | 4 | 4 |
| 8 | Layout, overflow, page balance | 2 | 3 |
| 9 | Czech, reading order | 3 | 4 |
| 10 | Plan budget and gates | 1 | 3 |

## Checker output (as requested)

```
PDF1 (23, 34, 34, 18, {})
PDF2 (38, 39, {})
OK calculator PDFs
OK calc data: 8 examples, 18 cases, 3 exercises, 16 TOC entries
```

Both pass. Caveat: the gates are weaker than the plan (see m5).

## Closed from r1

- **B1 rings**: fixed. All 18 case photos (`work/calc-fig/{code}-{n}-photo.png`,
  760x1422) carry a ring at every distinct key of that case's path: 100 % of the
  18x(6-11) expected ellipses hit vermillion on the perimeter; stray vermillion
  outside the expected rings is 1.9-3.5 % (antialiasing only). Visual check of
  p4 (1-1: MENU, x^2, x^□, tan, 9, 3, =) and p10 (3-1: those plus OPTN, (-), 1)
  confirms `KEYS` is now measured on the rendered photo, not on the old
  759x1420 label space. p8/p9 share one photo MD5 because 2-1 and 2-2 use the
  identical key set; rings are right for both.
- **B2 LCD**: fixed. The owner's spreadsheet is fully covered by the dark
  rounded mask on p1, p3 and p4-p21; nothing legible leaks. The red `CLASSWIZ`
  print above the bezel is calculator branding, not owner data.
- **Part 2 layout**: Part 2 intro + E1-E3 on p22, answers + Tahák + sources on
  p23, 23 pp total, as amended.
- **TOC labels**: p3 heading is now "Jak číst tento průvodce", the last TOC
  entry prints "Tahák" (not the stale "Příloha - když kalkulačka neposlouchá"
  that `TOC_PDF1` still carries in data; cosmetic only, the page heading and the
  printed TOC agree).

## Blocker

### B1. p23: the E1 answer block still merges three different answers into one line

The exact printed lines, by y:

```
98.5  E1-1: 759; 1011110111_2
115.3 klávesy: MENU 3, HEX, 2F7 =, DEC
131.3 E1-2: 110100_2 = 34_16
148.1 klávesy: pak BIN. Součet: BIN, 11101 + 10111 =, HEX. B je °' ".
164.1 E1-3: °' " (klávesa B)
```

`pak BIN` is E1-1's second half (759 -> binary) but it is printed at the start of
E1-2's key line, so E1-1's BIN path is missing and E1-2's line reads as if `pak
BIN` were one of its keys. The same line also ends with E1-3's answer, which is
then repeated on the E1-3 line. This is the r1 M1 defect; the r1 note said it was
closed but the geometry shows it was not.

Fix: four separate lines - `E1-1: 759; 1011110111_2` / `klávesy: MENU 3, HEX,
2F7 =, DEC, pak BIN`; `E1-2: ...` / `klávesy: BIN, 11101 + 10111 =, HEX`;
`E1-3: °' " (klávesa B)`. One paragraph in `build_calc_pdf.py`.

## Majors

### M1. "Chytáky" missing on 10 of 18 case pages (p4, 5, 6, 8, 11, 12, 13, 15, 17, 20)

Only p7, 9, 10, 14, 16, 18, 19, 21 print the 2-bullet block (one per family, on
the last case). Plan §4.1 requires "Chytáky 2-3 bullets" on every case page and
the review brief lists a takeaway per case. Pages 5, 6, 12, 13 end at y=547-568
of 794 usable pt, so the space exists. Fix: add 1-2 case-specific bullets to the
10 pages (reuse the family traps only on the last case if space is tight, but do
not leave a page without a takeaway).

### M2. p3 "Jak číst" still shows the 1-1 ring photo against a 10-key legend

The image is xref 3, MD5 `de20dfbac9`, byte-identical to nothing else in the PDF
but carrying exactly the 7 rings of case 1-1 (MENU, x^2, x^□, tan, 9, 3, =). The
"Legenda kláves" table lists MENU, SHIFT, OPTN, x^□, x^-1, (-), °' ", log/ln,
x10^x, Ans; only MENU and x^□ are ringed, and 5 ringed keys are absent from the
table. The caption was changed ("kroužky v příkladech vždy odpovídají tabulce
kroků") but the r1 M2 mismatch itself remains. Fix: regenerate a neutral photo
(no rings) for p3 and p1, or ring exactly the legend keys on this one figure.

### M3. p14 (4-4, 2^40) prints no exact value while its three siblings and E2-1 do

p11/p12/p13 carry `Přesně: ...`; p14 stops at `Výsledek: 1.099511628x10^12`.
The brief asks exact vs display to be distinct; 2^40 is the one case where the
reader cannot check the 10-digit rounding, and the answer key (E2-1) does print
`přesně 1 099 511 627 776`. Fix: add `Přesně: 1 099 511 627 776` on p14.

## Minors

1. **p23 answer paths lack the final `=`**: E3-1 `2000+5x8`, E3-2 `2000+(2x5+3)x8`,
   E3-3 `17541 AND 644` (also no `, HEX`), E3-4 `log(2,32)-1 a 2^4.`. The plan's
   answer list has `=`. Add it so the printed path is exactly what returns the
   printed result.
2. **p16 (5-2)**: the path computes `log(2,1e6)` = 19.93, i.e. log2 n, yet the
   result is labelled seconds and the "why" says "us/op x n". The number is right
   (1e6 * 19.93 us = 19.93 s) but the screen never shows the x n step. Conforms
   to plan §3.5; add one clause to the "why" or the screen expression.
3. **p13 step 2** shows `x^-1 C`: the `C` hex label is noise in Calculate mode.
4. **p4-p21 captions** carry only "co je vidět"; §7.4 wants a second takeaway
   sentence. Low value, skip if M1 adds bullets.
5. **Footers/stamps deviate from plan §10**: PDF1 header is "Kalkulačka ve
   cvičeních / Casio fx-991EX ClassWiz" and footer "strana N" (plan: header
   "TI / cvičení s kalkulačkou", footer "strana X / Y"); PDF2 stamp is
   "PDF s. N", not "PDF s. N / TOTAL" (§4.2, §8.2).
6. **PDF2 outline has 7 top-level entries** (cover title + 6 topics), plan §8.2
   says 6. Cover entry is harmless; either drop it or amend the plan.
7. **Gates weaker than plan**: `work/scripts/check_calc_pdf.py:24` only asserts
   `len(toc) < 30`, has no page-count assertion (Task 3 wants 22-26), never
   compares printed number to link target or to the heading page, and its merged
   branch checks neither links nor the 6+32 outline; `work/scripts/check_merged_pdf.py`
   is a 342-byte stub. `work/scripts/check_calc_data.py:61` asserts
   `len(TOC_PDF1) >= 14` and prints "16 TOC entries" while §6/Task 1 say 34 (the
   builder adds the 18 case entries at build time). All four gaps let the
   violations above pass silently - tighten before calling the gate green.
8. **Plan text is stale**: §9 still says PDF1 14-18 pages against the amended
   22-26; §10 Task 1 still expects 34 `TOC_PDF1` entries. Bookkeeping, but the
   next reviewer will re-flag it.

## Verified clean

**Numbers** (recomputed independently): 0x3F9=1017; 0o7254=3756;
0b101101011=363=0o553=0x16B; -19&0xFFFFFFFF=0xFFFFFFED; 2^50=1125899906842624;
3^40=12157665459056928801; 50! is 65 digits and the printed grouped string matches
`math.factorial(50)` exactly; 2^40=1099511627776; 1e12/86400/1e6=11.57407407;
19.93156857; 1012; 1024; 6403&2054=2050=0x802; h=3/leaves 8; 2^31=2147483648;
E1 0x2F7=759=0b1011110111; 11101+10111=110100=0x34; 25!=15511210043330985984000000;
1e14/86400/1e6=1157.4; 2040; 2104; 132=0x84; 33 nodes -> h=4/16 leaves.

**Key paths** match §3.5 (`GOLDEN` in `work/scripts/check_calc_data.py:8-27`), and
every sequence is reachable on the fx-991EX: the photo confirms DEC/HEX/BIN/OCT
are the shift labels over x^2/x^□/log/ln, A-F are (-)/°' "/x^-1/sin/cos/tan,
factorial is SHIFT+x^-1, log(a,b) uses SHIFT+), and 2^31/2^40/2^50/3^40 stay in
Calculate (Base-N is signed 32-bit; the guide says so on p3 and p10).

**Rings on the six named cases** all pass: 1-1 (p4), 2-1 (p8), 3-1 (p10), 4-3
(p13), 5-2 (p16), 7-1 (p19) - numeric ellipse hit 100 %, visual on p4/p10 clean,
no ring on a printed shift label at the 3x crops.

**TOC1**: 23 pp; 34 entries, 34 links, printed == link target for all 34, and the
heading really sits on that page for all 34 (18 H3 cases + 8 family H2 + 8
part/answers/tahák, 0 mismatches). **TOC2**: 38 pp, 38 links (17+21), printed ==
target 38/38, every L1 title present on its target page, 2a lands on p15 where
"Datové struktury" is the H2, all 38 pages stamped. **Structure**: cover/TOC/
legend/Part1 18 cases/Chytáky (where present)/Part2 p22/answers p23/tahák/sources
- no section is missing, Part 2 is one sheet as amended.

**Legibility**: no span outside the page, no forbidden sub/superscript glyphs
(`check_calc_pdf.py` glyph scan empty), Czech throughout, min body size >= 8 pt,
photos 68 mm and screens 80 mm wide.
