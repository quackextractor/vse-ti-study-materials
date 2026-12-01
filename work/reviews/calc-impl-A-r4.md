# Implementation review A (as-is: usability + visuals), round 4

Reviewer A. Date 2026-11-30. Read-only (no source or deliverable edits).
Reviewed build: `work/out/07-kalkulacka-cviceni.pdf`, 22 pages, 4 809 609 B,
mtime 17:02:18; `work/out/08-teorie-vse.pdf`, 37 pages, mtime 16:55:17.
Method: PyMuPDF text, links and outline extraction; page-by-page contact sheet
at 110 dpi plus 1:1 crops; numeric recomputation of every printed result and of
all eight practice sets; comparison of `calc_data.py` with the rendered pages;
both project checks executed on this build.

## Verdict: REVISE

**Score: 42 / 50**

| # | Dimension | Score |
|---|---|---|
| 1 | Merge: exercise after each family, no separate Part 2 | 5 / 5 |
| 2 | Exercise solutions and key sequences correct | 4 / 5 |
| 3 | Worked cases: results, exact values and key paths | 5 / 5 |
| 4 | Rings land on the keycap named in the table | 4 / 5 |
| 5 | Screens match the key sequence and the printed result | 4 / 5 |
| 6 | PDF 1 TOC: entries, page numbers, links, leaders | 4 / 5 |
| 7 | PDF 2 merged TOC: one page, numbers, links | 5 / 5 |
| 8 | Forbidden glyphs and math typography | 4 / 5 |
| 9 | Layout, no split exercise, page balance | 4 / 5 |
| 10 | Czech language and typography | 3 / 5 |

The structural goal is now met. All eight families end with a `Zkus sám` block
directly after their traps (p7, p9, p10, p14, p16, p18, p19, p21), there is no
second part, and the answers are collected once under `Řešení cvičení` on p22.
The TOC has 30 rows and every link lands on a page that contains its title; the
merged theory TOC still fits on one page. No exercise block is split across
pages. What keeps this from shipping is a small set of truthfulness and polish
defects: menu names printed as LCD text on the first three families, two
internal key ids leaked into the answer key, and ASCII `_`/`^` notation used
throughout instead of real sub/superscripts.

## Blockers

None.

## Majors

1. **p4, p5, p6, p7, p8 and p10: the `Displej` column prints menu labels, not
   LCD strings.** p4 step 1 says `Main Menu`, p4 step 2 and p5/p6/p7/p8 step 1
   say `Base-N`, p10 step 1 says `Base-N`. `Base-N` is a menu tile, not a text
   the glass ever shows; the device shows `[Dec]`/`[Hex]` indicators. This
   contradicts p3: “Režim poznáš podle prvního řádku displeje: Math … [Dec],
   [Hex], [Bin] a [Oct]”. Fix: for these rows either rename the column to
   `Režim` and keep `Main Menu`/`Base-N` as status, or replace the cells with
   the real first line (`[Main Menu]`, `[Dec]`, `[Hex]`) and move “vstup do
   Base-N” into `Proč`. The second option is better for a guide whose selling
   point is exact reproduction.

2. **p22: two solution key paths use internal identifiers instead of keycaps.**
   Answer 4.1 reads `klávesy: 2 xbox 60 =` and answer 4.2 reads
   `30 SHIFT inv =`. Neither `xbox` nor `inv` is printed on the calculator; the
   keycaps are `x□` and `x^-1`. Fix: `work/scripts/calc_data.py:513` change the
   two steps to `2 x□ 60 =` and `30 SHIFT x^-1 =`. While there, normalize the
   `(-)` spelling to `(−)` in all answer paths so the solutions match the
   worked-case tables.

3. **p2, p4–p21: the mathematical notation is ASCII throughout.** Headings and
   the TOC read `3F9_16`, `2^50`, `n^2`, `x^-1`, `A[2][3]`; only the body prose
   occasionally uses `−19`. It looks like plain text, not a typeset guide, and
   `3F9_16` is ambiguous to a beginner. The forbidden-glyph gate is clean, but
   the fix is ReportLab markup, not Unicode: emit
   `3F9<sub>16</sub> → desítková`, `2<super>50</super>`,
   `x<super>−1</super>` in `Paragraph` strings and strip tags before the
   `check_calc_pdf.py` substring assertions. At minimum do this in headings,
   TOC rows, `Zadání` and the `Výsledek` lines; table cells may stay ASCII.

## Minors

- p2: the 30-row TOC has no row for any of the eight `Zkus sám` blocks. The
  existing rows and links are correct, and `Řešení cvičení` is listed, but a
  reader cannot jump directly to an exercise. Add eight `Cvičení · N` rows
  after the families; 38 rows at 12.6 pt leading is about 480 pt and still fits
  on p2.
- p2 of both PDFs: TOC link rectangles cover only the title text (for example
  x 69–172 pt), so clicking the dot leader or the page number does nothing.
  `build_calc_pdf.py:307-316` uses `search_for(title)`. Fix: take the row's
  y-extent and insert one link from x = 56 to x = 556 pt, not the title bbox.
- p2 of `08-teorie-vse.pdf`: leaders stop 21–26 pt before the right-aligned
  numbers. The old 76 pt gap is fixed, but a visible notch remains. Make the
  fill width `number_x − title_end − 2`.
- p21 is about 15 % blank below “Řešení najdeš na konci průvodce.” while p22
  carries all eight answer groups plus the Tahák. The page is still readable,
  but moving the `Řešení cvičení` heading, the intro and the first answer group
  to p21 would balance the spread. If you do, update the TOC entry to 21.
- p10: exercise 3 writes `-37` and `-1` with ASCII hyphen, while the worked case
  above uses `−19`. Use U+2212 in prompts and answers.
- p10, p22: `dolní byte` (exercise 3, answers, Tahák) against `bajt` in the same
  page's prose. Czech prose should use `bajt`; keep `byte` only if the English
  term is quoted as such. Same for `nízký bajt` versus `dolní bajt`.
- p7: the trap `B je °' "` reads as a broken quotation because the key label
  itself ends in a quote. Rewrite as `B je klávesa °' "` or `B je uvozovka
  (klávesa °' ")`.
- p3: the legend says `log / ln — logaritmus; v Base-N přepínač BIN / OCT`.
  Make it exact: `log` is the base-10 logarithm and switches the output to BIN;
  `ln` is the natural logarithm and switches to OCT. A beginner will otherwise
  look for a `BIN` key that does not exist.
- p11/p12: `Deset platných číslic` versus `10 platných číslic` elsewhere. Unify
  numerals in prose.
- p22: `log o základu` is awkward; use `logaritmus o základu` or `log se
  základem`.
- All pages: footers read `strana N`, not `strana N / 22` as the plan's
  convention asked. Pick one and apply it globally.
- p4/p5: family 1 starts with 3F9, the plan starts with 14. Harmless, but the
  plan and the file still disagree; update the plan rather than the PDF.
- `work/scripts/check_calc_pdf.py`: the tuple `PDF1 (22, 30, 30, 18, {})`
  counts links but does not assert that each TOC target page contains its
  title. Add that assertion; it is the check that would catch a wrong
  `Řešení cvičení` page if the build order changes again.

## What is verified

- **Both checks pass on this build.** `python work/scripts/check_calc_data.py` →
  `OK calc data: 8 examples, 18 cases, 3 exercises, 8 practice sets`.
  `python work/scripts/check_calc_pdf.py` → `PDF1 (22, 30, 30, 18, {})`,
  `PDF2 (37, 39, {})`, `OK calculator PDFs`.
- **Merge.** Families 1–8 occupy p4–p21; each has `Zkus sám` after its last
  case and `Chytáky` (p7, 9, 10, 14, 16, 18, 19, 21). No separate Part 2, no
  duplicate exercise section, no `Odpovědi` or `Příloha` page, and no `Část 1`
  / `Část 2` string. The eight answers are on p22 under `Řešení cvičení`; the
  inline pages say `Řešení najdeš na konci průvodce.` No exercise block is split
  across pages.
- **Worked cases.** All 18 results recomputed and found on the correct case
  page: 2^50, 3^40 (20 digits, `1.215766546×10^19`), 50! (all 65 digits),
  2^31, 11.574 days, 19.93 s, 2050/0802, 1012, 1024, h = 3/8.
  Exact values and displayed values agree with the rounding rule stated on p3.
- **Exercises.** All eight practice sets recomputed: 2A7 = 679 = 1010100111;
  100101 = 45_8 = 25_16; 1101 + 1001 = 10110 = 22; 2A + 3F = 69_16 = 105;
  −37 → FFFFFFDB, low byte DB; −1 → low byte FF; 2^60 =
  1 152 921 504 606 846 976; 30! = 265 252 859 812 191 058 636 308 480 000 000;
  (1×10^8)^2 = 115 740.7 days; n log₂ n = 2657.5 s; A[7] = 3056;
  A[2][3] = 3120; M = 4613, N = 4108, AND = 4100 = `0x1004`; 63 → h = 5,
  32 leaves; 1 048 575 → h = 20, 1 048 576 leaves. Key paths match the plan and
  are executable on the fx-991EX; the only defects are the two leaked ids in
  major 2.
- **Rings.** Spot-checked at 1:1 on p4, p7, p10, p11, p14, p16, p19, p20 and
  p21: every ring sits on the key named in that page's step table, no ring
  obscures a label, and the `x□`, `tan`, `OPTN`, `log`, `ln` rings include the
  full keycap. The `=` ring is about 8 px left of centre, as in earlier rounds;
  cosmetic.
- **PDF 1 TOC.** 30 rows, 30 links, printed number = link target = heading page
  for 30/30 (1-1 = 4 … 1-4 = 7, 2-1 = 8, 3-1 = 10, 4-1 = 11, 5-1 = 15, 6-1 =
  17, 7-1 = 19, 8-1 = 20, 8-2 = 21, `Řešení cvičení` = 22, Tahák = 22). Every
  target page contains its title; leaders run flush to the numbers. The
  omission is coverage, not accuracy: no exercise rows.
- **PDF 2 TOC.** 37 pages = 1 cover + 1 TOC + 35 guide pages. The TOC is one
  page with 38 rows (6 topics + 32 sections), 38 links, and 38/38 targets
  contain their title; printed numbers match links (1a = 3, 1b = 9, 2a = 14,
  2b = 20, 3a = 26, 3b = 32). All 32 section headings are at least 13 pt on
  the target page. The one-page requirement passes.
- **Gates.** Zero U+2070–U+209F, U+00B2/B3/B9, `■` and U+FFFD in either file;
  zero raw `<sub>`/`<super>`; `□` appears 13 times only as the key name `x□`.
  All 37 theory pages stamp `PDF s. N`; the cover carries 30. 11. 2026 and
  “37 stran včetně obsahu”.
- **Czech.** The prose is fluent and the traps are didactically sound. The
  remaining issues are lexical consistency (`byte`/`bajt`), ASCII minus, the
  broken key-quote trap, and the ambiguous legend wording listed above, not
  grammar.

## Addendum po opravě

Překontrolován build `07-kalkulacka-cviceni.pdf` 22 stran, 4 809 827 B,
mtime 17:06:26; `08-teorie-vse.pdf` 37 stran, mtime 16:55:17. Oba checkery
procházejí: `OK calc data: 8 examples, 18 cases, 8 practice sets`;
`PDF1 (22, 30, 30, 18, {})`, `PDF2 (37, 39, {})`, `OK calculator PDFs`.

1. **Potvrzeno.** Všech osm rodin končí pouze textem
   `Řešení najdeš na konci průvodce.` (8 výskytů, žádná odpověď pod zadáním).
   Odpovědi jsou na p22 pod `Řešení cvičení`, před tabulkou `Tahák`.
2. **Potvrzeno.** Rodina 3 má cvičení na p10, rodina 7 na p19; p11 už začíná
   rodinou 4, p20 rodinou 8. Žádné osiřelé ani rozdělené cvičení.
3. **Potvrzeno.** Na p14 je cvičení `1. Vypočítej 2^60.`; duplicate 2^40 zmizel.
4. **Potvrzeno.** Na p20 má krok 2 v sloupci Displej `3`, výsledek `h = 3,
   listů 8`; mock displeje ukazuje `2^3` a `8`.
5. **Zamítnuto, pouze částečně.** `Math` je správně na stránkách Calculate
   (p11–p21), ale p4 krok 1 stále tiskne `Main Menu`, p4 krok 2 a p5/p6/p7/p8/
   p10 krok 1 tisknou `Base-N`. To jsou názvy menu, ne řádky LCD, a p3 stále
   slibuje první řádek `Math` / `[Dec]` / `[Hex]` / `[Bin]` / `[Oct]`. R4 major
   1 tím není vyřešen: přejmenovat sloupec na `Režim`, nebo do buněk dát
   skutečný první řádek displeje.

TOC: 30 položek, 30 odkazů, vytištěná čísla a cíle sedí
(3, 4, 4, 4, 5, 6, 7, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 15, 15, 16, 17,
17, 18, 19, 19, 20, 20, 21, 22, 22); `Řešení cvičení` = 22 a `Tahák` = 22.
Osm cvičení v TOC stále chybí. Odpovědi na p22 jsou správně číslované po
skupinách 1–8, každá má `1.` a `2.`, všech 16 odpovědí je před Tahákem.

**Verdict: REVISE.** Blockery žádné. Zůstávají tři majory: (a) mode labels
`Main Menu`/`Base-N` na p4–p8 a p10, (b) na p22 stále `2 xbox 60 =` a
`30 SHIFT inv =` místo `2 x□ 60 =` a `30 SHIFT x^-1 =`
(`calc_data.py:513`), (c) ASCII `_`/`^` notation. Skóre zůstává 42/50.
