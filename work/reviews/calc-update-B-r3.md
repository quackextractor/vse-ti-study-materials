# Kalkulačka guide - verification pass B, round 3

Verdict: FIX

Inputs checked: `work/out/07-kalkulacka-cviceni.pdf` (rebuilt 10. 12. 2026 14:15, newer than `work/scripts/calc_data.py` at 14:15:06, so the PDF matches the data), `work/scripts/calc_data.py`, `check_calc_data.py`, `check_calc_pdf.py`, `work/out/README.md`, `README.md`. Gates pass: `OK calc data: 11 examples, 23 cases, 10 practice sets`; `OK calculator PDFs`, with PDF1 `(28, 38, 38, 23, {})` and PDF2 `(82, 83, {})`.

## Confirmed fixed since r2

- p. 25 figure now shows `Math` / `Ans×7` / `3.000000003`; caption, table and result line all agree on `3^13 ≡ 3 (mod 7); displej 3.000000003`.
- p. 24 promise: `kalkulačka má konečnou přesnost`.
- p. 25 step 3: `Displej 10 číslic; Ans drží 15.`; trap 3 names overflow at large exponents and square-and-multiply with per-step reduction.
- p. 22 (9-1) has an explicit `x2` -> `Dec` step.
- p. 24 trap no longer claims `1,95` is the entropy; practice 10 steps use dotted `0.5×1+...` and `log(2,0.5)`; tahák prints `log(a,b)`, base-16 digits and a rounding note.
- Counts: 28 pages, 38 TOC entries, 38 internal links, 23 `Zadání:` case pages, 10 `Zkus sám` blocks. TOC 11-1/11-2 point at p. 25/26, solutions p. 27, tahák p. 28. Both READMEs state 23 cases over 11 topics and 10 practice sets.

## Arithmetic re-verified

All computations were re-simulated at 15 significant digits, and all of them hold:

- `3^13 = 1594323`; `/7` -> `227760.428571429` (10-digit display `227760.4286`); `-227760` -> `0.428571429`; `×7` -> `3.000000003`. The chain is consistent at every step, including after the subtraction (the stored value keeps exactly 9 decimals).
- `2^10 mod 1000 = 24`; `5^11 = 48828125`, `mod 13 = 8`; `7^8 = 5764801`, `mod 100 = 1`.
- Practice 10: weighted length `1.75` exactly; entropy `1.7427376486` -> `1.742737649`. Example 10: entropy `1.903701696057348` -> `1.903701696`; the four partial sums `-0.528771238`, `-0.9931568569`, `-1.493156857`, `-1.903701696` are correct; probabilities sum to 1 and the Kraft sum is 1.
- Everything else on check: `2^50`, `3^40`, `50!`, `2^40`, `11.57407407` d, `19.93156857` s, `1012/1024`, `2050 = 0x802` (`6403 AND 2054`), `2^31`, `0.8125×16 = 13` -> `1101`, plus every practice answer on p. 27 (base conversions, `FFFFFFDB`, `FF`, `2^60`, `30!`, `115740.7`, `2657.5`, `3056`, `3120`, `4100/1004`).

## Remaining defects

### 1. Major - p. 3 and p. 7 give opposite rules for the base switch

- p. 3 (`build_calc_pdf.py:238`): `Přepínač mění soustavu vstupu i výstupu; číslo musíš zadat v právě zvolené soustavě.`
- p. 7 (`calc_data.py:189`): `Přepínač mění jen výstup; vstup musí být ve stejné soustavě, jakou píšeš.`

The p. 3 wording is the correct one. The tables on the very same spread press `HEX` before typing `3F9` and `BIN` before a binary number, which only works if the switch changes the input base too. The trap is left over from the old p. 3 text and now contradicts it.

Fix: reword `calc_data.py:189`, for example `Přepínač přepne vstup i výstup; po přepnutí piš číslice v nové soustavě.`

### 2. Major - p. 23 display cell still breaks a number across two lines (r2 M5, unfixed)

Rendered p. 23 step 3 reads

```
0.4×1+0.2×2+0.25×3+0.
15×3
```

The string is 28 characters. The Displej column is 38 mm (`build_calc_pdf.py:191`, `colWidths=[10*mm, 55*mm, 38*mm, 60*mm]`, cell assembled at `build_calc_pdf.py:189`), and mono 8 pt fits about 25 characters there. The figure above the table already handles the case by shrinking to 28 px on one line (`work/scripts/calc_figures.py:119`), so the table is the only broken copy. `check_calc_data.py:93` asserts `len(step.screen) <= 44`, a character count, so the gate cannot see it.

Fix: add a second mono style (about 6.2 pt) chosen by measured width with `pdfmetrics.stringWidth`, widen Displej to about 44 mm and take the 6 mm from Proč, then replace the length assert at `check_calc_data.py:93` with a measured-width check.

### 3. Major - p. 24 still prints `log(2; p)` (r2 M3, unfixed)

`calc_data.py:531`: `log na kalkulačce je desítkový; log2 p zadej jako log(2; p).` The same page's steps print `log(2, 0.4)`. The fx-991EX has no semicolon key, and in Dot mode the semicolon is not a valid separator, so the instruction cannot be typed.

Fix: `log(2,p)`.

### 4. Minor regression - p. 27 practice 11 rounding value is not reproducible

`calc_data.py:703`: `... ×13 =, displej 7,999999995 → 8`. At 15 digits the device computes `48828125/13 = 3756009.61538462`, drops `3756009` leaving `0.61538462`, and `×13` gives `8.00000006`. `7,999999995` corresponds to `0.615384615×13`, a 9-decimal truncation that the calculator does not produce.

Fix: `×13 =, displej 8.00000006 → 8`.

### 5. Minor residuals (accepted in r2)

- p. 24 caption result `1,9037` vs mock `1.903701696`.
- Example 10 label `Průměrná délka kódu` for a case whose answer is `2 bity na znak`; step why says `Dvě nejčastější délky: 0,4×1 a 0,2×2` although those factors are probabilities.
- `work/out/README.md:53-58` build block omits `python work/scripts/check_calc_data.py`.
- `check_calc_data.py:67` still uses 53-bit float; `check_calc_data.py:61` keeps the stale `2**5-1` assert; `check_calc_pdf.py:24,31` use `>= 33` thresholds.

## Bottom line

The arithmetic, the `3.000000003` chain, the counts and the TOC are all correct, and r2's M1/M2/M4 and the p. 22 DEC step are properly fixed. Two majors remain from r2 (p. 23 cell wrap, p. 24 semicolon), one new major came with the p. 3 rewording (p. 7 trap now contradicts it), and the new p. 27 rounding value is wrong. These are four small text or layout edits, no rework of the guide.
