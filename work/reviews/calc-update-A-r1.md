# Review A, round 1 — `07-kalkulacka-cviceni.pdf`

Artifact: `C:\Projects\VŠE\TI\work\out\07-kalkulacka-cviceni.pdf` (28 pp.), sources `calc_data.py`, `build_calc_pdf.py`, `calc_figures.py`.
Method: every page rendered at 120 dpi, targeted 300–400 dpi zooms on keys/screens, text extraction, page-by-page arithmetic check, baseline comparison against the official Casio fx-991EX manual (`work/manual-fx991.txt`, `manual-p6.png`, `manual-p25.png`).

## Verdict: FIX

The structure, the Czech and the arithmetic are sound: every key path but 11-1 reaches the number it prints, the TOC and PDF outline are page-accurate, and the Base-N/OPTN naming matches the official manual. What keeps it from shipping is one wrong method in example 11, one systematic drawing bug in every photo, and two cases (`1-2`, `9-1`) whose paths only work if the calculator happens to be in the right base.

## Blockers

**B1 · p25, p27, p28 — 11-1 cannot produce the screens it prints.**
`calc_data.py:545-548` teaches divide → drop the integer part → multiply back, and prints `227760.4286` → `0.4285714286` → `3` (also `:550` `result="3"`, practice `:698`, tahák `p28` "Zbytek po dělení", solution `p27` 11.1).
On a 15-significant-digit ClassWiz: 1594323 ÷ 7 = 227760.428571429; Ans − 227760 = **0.428571429**; × 7 = **3.000000003**. The printed `0.4285714286` and `3` are double-precision values that this machine never shows. Same for practice 11.1: 5^11 ÷ 13 = 3756009.61538462, decimal part × 13 = **8.00000006**, not 8. (Practice 11.2, 7^8 mod 100 = 1, does work.) The p26 trap "počítej z hodnoty, kterou displej opravdu ukazuje" makes it worse, because 0.4286 × 7 = 3.0002.
Fix: make 11-1 use the exact route already taught on p26 — after 3^13 = 1594323, `Ans − 7 × 227760 =` → 3 (one step, no rounding). Do the same in practice 11.1 (`Ans − 13 × 3756009 =` → 8) and in the tahák row. Then rewrite trap 2 as "u velkých mocnin zkontroluj, že rozdíl je celé číslo; když ne, odečti násobek znovu".

**B2 · p1, p3–p26 — the "=" key is never circled.**
`calc_data.py:55` has `"eq": (541, 1267)`. In the 760×1422 photo the `Ans` key is x 473–538 and `=` is x 554–647 (centre 600), so the ellipse spans 513–569: two thirds of it sit on Ans and on the gap between the keys. Every case ends with an `=` step, so on all 23 photos (p4, p5, p23, p24, p26 checked at 300 dpi) the last circled key reads as "Ans", and the guide's own promise on p3 — "kroužky v příkladech vždy odpovídají tabulce kroků" — is broken at the step where a wrong key costs most.
Fix: `"eq": (600, 1267)`.
Same class, lower stakes: `"MENU": (539, 545)` (`:16`) and `"OPTN": (147, 632)` (`:20`) sit on the printed labels, not the key faces — the MENU ring visibly circles the word MENU with the button half outside. Move them ~20–25 px down (key centre around y 570 / 660).

**B3 · p5 (1-2) and p22 (9-1) — decimal input with no guarantee the base is Dec.**
Base-N is a sticky setting: the official manual presses `(DEC)`/`(BIN)` explicitly in each Base-N example, which is the habit to copy, and nothing in the guide resets it. 1-1 ends in **Hex** (p4 step 6), so a reader who goes straight to 1-2 presses `MENU 3` (still Hex), types `14` = 20 dec, and `log` shows `00000014` = 10100 — not the printed `1110`. In 9-1 the same problem is worse: case 7-1 (p19 step 5) leaves the base on **Bin**, so `1 → 3` at p22 step 4 types a `3` that Bin refuses.
Fix: add the explicit select in both tables — 1-2 step 2 becomes `x² → 1 → 4 → =` with Proč "Dec je vstupní soustava", and 9-1 step 4 becomes `x² → 1 → 3 → =`, or a one-line note in "Jak na to": "Base-N si pamatuje poslední soustavu; vstup vždy začni klávesou pro vstupní soustavu." (One keystroke either way; verify on the device, the failure mode is identical.)

## Majors

**M1 · p1, p3, p4, p5, p23, p24, p26 — the photo screens still show the masked spreadsheet.**
`calc_figures.py:43-45` masks the owner's `=Mean(D1:D40)` table with a dark rounded rect at (165,305)–(615,425), but the LCD glass runs roughly y 250–445, so the mask leaves the `B C D` header row above it and the `=Mean(D1:D40)` tail below it visible. At 300 dpi on p25 and on the cover it reads as a corrupted display. Fix: grow the mask to the glass (≈(158,252)–(622,442)), or fill it with the LCD's own light tone (≈#DCE8DC) so it reads as an empty screen rather than a black block.

**M2 · p23–p24 vs p15 — decimal separator flips between device and prose.**
The guide's established convention is a dot on screen and a comma in Czech text (p15: display `11.57407407`, prose "11,574 dne"). Example 10 breaks it in the other direction: the screens read `0,4×1+0,2×2` (p23) and `−0,9931568569` (p24), while the same row's Klávesy column types `0 → . → 4`. A student comparing screen to keys sees two different decimal marks.
Fix: use dots in every `screen` string (device output) and keep commas in prose, including p23's display cells (`:496`, `:498`) and p24's `:511-519`.

**M3 · p24 — the mock screen is unreadable.**
The green mock's first line is the whole 76-character formula squeezed into the 80 mm box (auto-fit in `calc_figures.py:105` lands near 4.5 pt) and it repeats the "Zadání" line word for word. Fix: show `Math` + the current term only (e.g. `+0,15 log(2, 0,15)`) and the result, or drop the expression line for this case; 10-1 on p23 has the same duplication.

**M4 · p23–p25 — example 10 is a Huffman exercise with no Huffman, and the practice lengths are wrong for Huffman.**
The word "Huffman" never appears in the book, yet the source is 4a ("Halda a Huffmanovo kódování", `calc_data.py:610-613`) and the lengths 1/2/3/3 come from a Huffman tree that is never shown. Practice 10 (`:689`) then gives "délky 1, 3, 3, 3" for p = 0.5/0.25/0.15/0.1 — Huffman gives 1/2/3/3 (average 1.75, which also sits much closer to the entropy 1.7427 than the printed 2.0). A reader who just built the tree will think the exercise is wrong.
Fix: one sentence of setup in 10-1 ("kódy z Huffmanova stromu pro 4a: 0,4 → 1 bit, 0,2 → 2 bity, 0,25 a 0,15 → 3 bity"), and change practice 10 to 1, 2, 3, 3 with answer 1,75 bitu.

**M5 · density — p28 uses 35 % of the page, p5/p6/p12/p13 66–68 %.**
Measured bottom of text against a 60–800 pt text block: p28 320 pt (Tahák alone on a page), p27 600 pt, p5 557 pt, p12 547 pt, p13 562 pt; average fill ≈ 81 %, i.e. about five pages of white. The cause is the fixed 68×127 mm photo plus `KeepTogether`, which makes every 3-step case take a full page.
Fix, cheapest first: move the orphaned practices (M7) to their own case pages, merge the Tahák onto p27 (about 7 cm is free there and the table takes ~4.5 cm), and for 3-step cases (1-2, 4-2, 4-3) drop the photo to ~55 mm so the next case can start.

**M6 · key column — numbers split across lines, arrows left dangling.**
p15 `×10^x → 1` / `0`; p23 display `…+0,` / `15×3`; p20 and p22 lines that begin with `→`; p26 step 3 with `=` alone on line 2. `build_calc_pdf.py:83-84` builds the cell as `" → ".join(...)`, so every arrow owns a breakable space on both sides.
Fix: join with non-breaking spaces (`" → "` → `"\u00a0→\u00a0"`) and keep the numeric tokens glued; or set the key column in a slightly smaller size so 10-2's five-term rows fit on one line.

**M7 · p25 top and p11 top — "Zkus sám" lands on the wrong page.**
"Zkus sám · 10" opens p25, after its own case (10-2 on p24) has already closed, so it reads as a lead-in to chapter 11 and a reader hunting for practice 10 finds it a page away from the case. "Zkus sám · 3" opens p11 the same way. Fix: keep the practice with its chapter — allow it to follow 10-2 on p24 (there is room once the photo is shorter), or start chapter 11 on a fresh page.

## Minors

- **p3 legend, `log / ln` and `OPTN` rows.** They describe Base-N behaviour without saying so; a reader in Calculate may think `log` switches the output to binary. Append "v Base-N".
- **p3 legend, `x²`/`x□`.** The Base-N roles (DEC/HEX) are missing from the legend even though the legend claims to cover repeated keys; add them to the `x□` row and give `x²` its own row.
- **p3 legend and p28 tahák, `°' "`.** Renders as an unclosed quote; use `° ′ ″` (or "stupeň, minuta, vteřina").
- **p10 step 3, p24 step 6 — `(−) A`.** The hex suffix leaks into Dec/Calculate steps (`(−) A → 1 → 9`). Strip the suffix outside Base-N (`KEY_LABEL` vs a Calculate-mode label).
- **p24/p27 — `log(2; p)` and `log(2;0,5)`** use a semicolon, while p16, p19, p20 and p27's own answer use `log(2,n)`. Unify on the comma, which is what `SHIFT )` types.
- **p27 — solutions use a second notation** (`MENU 3, HEX, 2 (-) 7 =`, `x^-1`, `00001004_16` vs `0000016B`). Reuse the PDF's `→` form and the real glyphs so page 27 matches the tables.
- **p27 — chapter 9 has no practice** and is silently skipped between 8 and 10; add "9 · (bez cvičení)" or a one-liner.
- **p28 — "Převod soustavy | MENU 3 → HEX/DEC/BIN/OCT"** reads like a menu entry that does not exist; name the keys (`x² DEC, x□ HEX, log BIN, ln OCT`) as the body does.
- **p15 — "n2 µs převedeš na dny"**: flattened superscript; write "n² µs".
- **p25 — "kalkulačka počítá se spojitými čísly"** is not what the machine does; say "s reálnými čísly na 15 platných číslic".
- **p1 and p28 — "manuál Casio fx-570/991EX"**: the guide is for the 991EX; 570EX is a different keyboard. Use fx-991EX, and label the floating "10. 12. 2026" as a version date.
- **p4 step 5** — `=` on `3F9` only redraws `3F9`; it teaches a keystroke that changes nothing. Drop it or fold it into step 6.
- **p5 — "Base-N" / "Hex" as display values.** p3 says the mode is read from the first line of the display; the tables write "Base-N" where the screen shows the base indicator. Acceptable as a "režim" cell, but say so once (p3) so the column is not read as a literal screenshot.
- **p24 ring density.** 16 circled keys (every digit) turn the photo into confetti; consider circling only non-digit keys and leaving digits to the table.

## Checked and found correct (do not re-open)

All numeric results (3F9=1017, 7254_8=1017, 101101011_2=553_8=16B, 1101+1011=11000, 101101+111011=1101000, FFFFFFED/ED, 2^50/3^40/50!/2^40 incl. the dropped mantissa zero and the exact 30! string, 11.57407407 and 19.93156857, 3056/3120, 6403 AND 2054 = 2050 = 00000802, 2^31, 0.8125→1101, 2^10−1000=24, 10-1=2, 10-2=1.903701696); the running sums on p24 are right to the digit; TOC page numbers and PDF bookmarks match; MENU 1/3 and OPTN 2=Not, 3=and match the official manual (Not correctly needs the closing `)`); `Chyby`/`Chytáky` wording is accurate; the 32-bit signed offsets are right.
