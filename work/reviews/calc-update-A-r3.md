# Review A, round 3 - `07-kalkulacka-cviceni.pdf`

Artifact: `C:\Projects\VŠE\TI\work\out\07-kalkulacka-cviceni.pdf` (28 pp., built 10. 12. 2026 14:15). Method: 115 dpi renders of pp. 1, 3-5, 7-8, 15-16, 20, 22-28, 300 dpi LCD crops, full text extraction with page numbers, base-state replay of every Base-N sequence, and a 15-significant-digit decimal model of the device calibrated on 11-1's `3.000000003`.

## Verdict: FIX

No blocker left. 9-1 is closed and M2/M6 are closed, but M1 and M5 still stand and the M3 fix introduced one wrong display value on p27.

## Blockers

None. 9-1 (p22): step 4 is `x^2` / `Dec` (`calc_data.py:466`) before `1 -> 3 -> =` (`calc_data.py:467`); path 2 -> Calculate, 3 -> Base-N (BIN remembered), 4 -> DEC, 5 -> `13`, 6 -> `log` -> `1101`. Table, photo and reason text agree, result `0,1101_2` is right.

## Majors still standing

**M1 - p1, p4-p26: the LCD is still a near-black block.**
`calc_figures.py:60` and `calc_figures.py:82` still fill `(150,278)-(635,448)` with `#20261F`. At 300 dpi (cover and p22) the glass is a flat dark rectangle with the pale 28 px strip and the `D` floating on it; on the cover it reads as a dead or corrupt display. The r2 fix was only the surrounding frame. Fix: fill with the glass tone `#DCE8DC`, outline `#C9D6C4` or none, same rect, both `render_photo` and `render_cover`.

**M5 - p7: the false switch sentence survives as the first Chytráky bullet.**
`calc_data.py:189` still prints "Přepínač mění jen výstup; vstup musí být ve stejné soustavě, jakou píšeš." p3 is fixed (`build_calc_pdf.py:238`), so the guide now contradicts itself: p7 step 2, two rows above the bullet, is `log | Bin | Přepni vstup na binární`. This is the same misconception that made 9-1 untypeable, and it sits on the page where the reader first picks a base for input. Fix: "Klávesy DEC/HEX/BIN/OCT přepnou vstup i výstup (x² DEC, x□ HEX, log BIN, ln OCT); po přepnutí piš číslo v nové soustavě."

## New major

**N1 - p27, solution 11.1: the printed remainder display is arithmetically wrong.**
`calc_data.py:703`: "… ÷ 13 =, odečti celou část, ×13 =, displej 7,999999995 → 8". 5^11 = 48 828 125; 48 828 125 ÷ 13 = 3 756 009.61538462 (15 sig. digits), fraction 0.61538462, ×13 = **8.00000006**. `7.999999995` is 0.615384615 × 13, i.e. a 16-digit fraction; the same 15-digit model reproduces p25's `3.000000003` to the digit, so the device cannot show the printed value. A student following p27 gets 8.00000006 in the one section that teaches display precision. Fix: write `displej 8,00000006 → 8`, or replace the row with the exact route `5 x□ 11 − 13×3756009 =` → 8 (13 × 3 756 009 = 48 828 117), which needs no rounding at all.

## Minors

- **p24 mock:** screen still reads `log2 0.4` while the table types `log(2, 0.4)`; r2 asked for `log(2, …)` in the mock. Only M2 leftover - dots are in.
- **M4 residual, three spots:** p8 step 3 second line is a lone `1`; p15 step 3 second line is a lone `0`; p20 step 2 second line begins with `→`. Everything else now breaks at token boundaries.
- **p5 (1-2):** the only Base-N case with no explicit base select (`calc_data.py:156`-ish, step 2 is `1 -> 4 -> =`); it works only because 1-1 ends in DEC. One `x^2` row would make it self-contained like 9-1 and 3-1.
- **p3 legend:** still no `x²` row although 9-1 step 4, 3-1 step 2, 7-1 step 2 and 4-1 depend on it; `°' "` still renders as a stray quote.
- **p27:** no chapter 9 entry between 8 and 11.
- **p28:** `Převod soustavy` row is still `MENU 3 → HEX/DEC/BIN/OCT → zadej → =`; name the four keys. `Zbytek po dělení` row is the rounding route.
- **p1 and p28:** still "manuál Casio fx-570/991EX".
- **p10 step 3, p13 step 2:** Base-N suffixes still leak into Calculate keys (`(−) A`, `x^-1 C`).
- **p25/p26 wording:** "odečti celou část" beside 11-2's "odečti násobek modulu"; p26 trap 1 keeps "square-and-multiply".

## Checked and correct (do not re-open)

9-1 base path and 0,1101_2; p5 1110; p9 1101000 = 104; p10 000000ED; p22 step 3/5/6; p23 2 bity, dots on screen; p24 term-by-term values, Ans×(−1) = 1.903701696, optimal Huffman 1.95 and 2.0 against 1.9037; p25 227760.4286 / 0.428571429 / 3.000000003; p26 24 and the 3.000000003 trap; p27 all other solutions (679, 45_8/25_16, FFFFFFDB, 2^60, 30!, 115740.7, 2657.5, 3056, 3120, 4100, 4613, 32, 1 048 576, 1.75, 1.742737649); p28 tahák rows except the two above; TOC and bookmarks.
