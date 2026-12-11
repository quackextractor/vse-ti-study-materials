# Review A, round 2 - `07-kalkulacka-cviceni.pdf`

Artifact: `C:\Projects\VŠE\TI\work\out\07-kalkulacka-cviceni.pdf` (28 pp.), sources `calc_data.py`, `build_calc_pdf.py`, `calc_figures.py`.
Method: all 28 pages rendered at 110 dpi, targeted 300-400 dpi crops of keys, screens and tables, full text extraction, page-by-page sequence and arithmetic check against the source data, base-state path check against `manual-fx991.txt` (Base-N section, pp. 23-25).

## Verdict: FIX

One blocker survives: 9-1 still cannot be typed after chapter 7 because Base-N is left in BIN and the table never selects DEC. The r1 drawing bug is fixed, but five majors remain (photo LCD, screen decimal marks, modular-arithmetic method, key-column wrapping, the p3 base explanation) plus one systematic grammar error.

## Verified fixed since r1

- **Key circles (r1 B2): closed.** `calc_data.py:55` `eq` is now `(600, 1267)` and sits on the `=` key face; `MENU (532, 570)` and `OPTN (150, 678)` sit on their key faces. Checked at 300 dpi on p4, p10, p19 and p25; no ring is on `Ans`, the gap or a printed label instead of a key.
- **LCD mask (r1 M1): spreadsheet gone, fill still wrong.** `calc_figures.py:59-60` and `:81-82` mask `(150,278)-(635,448)`; no `B C D` header row or `=Mean(D1:D40)` tail survives. But the fill is still `#20261F` (M1 below).
- **Screen wrapping: works.** p24's 10-2 expression wraps to two lines at 28 px and stays inside the 760 px box; p23's 39-character expression fits one line. No clipping or overlap at print size.
- **Example 10: renamed and renumbered correctly.** TOC, page 23 and p27 now say `Huffmanova délka a entropie`; practice 10 is lengths 1, 2, 3, 3 with answer `1,75 bitu` (`calc_data.py:699`); p27 solution 1 matches.
- **Practice 8: corrected.** p21 and p27 now use 2 097 151 nodes, with `log(2,2097152)-1` and 1 048 576 leaves.
- **Example 11: honest display.** p25 shows `227760.4286`, `0.428571429`, `3.000000003`; p26 trap 2 explains why 3.000000003 is not a different remainder. The numbers are now all displayable.
- **Screen decimals: partial.** Result values use dots (`1.903701696`, `3.000000003`); expression strings on p23/p24 still use commas (M2).
- **New screen strings** on p4-p22 contain no decimal marks, so no new comma/dot conflict outside example 10.

## Blockers

**B1 - p22 (9-1) step 4 cannot type a `3` in BIN; the table never selects DEC.**
`calc_data.py:466` is `Step(("1", "3", "eq"), "13", "Zadej celé číslo 13.")`. The sequential path leaves Base-N in BIN: 7-1 ends with `log` (`calc_data.py:402`) which sets BIN; chapter 8 is Calculate (`calc_data.py:425`, `:438`) and never touches Base-N; 9-1 step 3 is `MENU 3` (`calc_data.py:465`), which returns to Base-N with the remembered BIN. On that state the `3` key does nothing, step 4 shows `1`, and step 5 prints `0001`, not `1101`.

Fix: make step 4 `Step(("x2", "1", "3", "eq"), "13", "DEC: vstup je desítkový.")` (one extra keystroke; the photo and table rebuild automatically). For readers who jump in from a later chapter, do the same at 1-2 (`calc_data.py:156`, currently `("1", "4", "eq")`) and add one sentence to p3: "Base-N si pamatuje poslední soustavu; po přechodu z Calculate zkontroluj první řádek displeje." This also makes the `[Dec] -> [Bin]` mock on p5/p22 always true.

Note: this is the surviving half of r1 B3. The 1-2 half is withdrawn: 1-1 step 6 is `x2` / DEC (`calc_data.py:146`), not HEX; the HEX press is step 3. 1-2's `14 -> 1110` is correct after 1-1. r1 read the wrong row.

## Majors

**M1 - p1, p4-p26: the LCD is a black block on every photo.**
`calc_figures.py:59-60` and `:81-82` fill `(150,278)-(635,448)` with `#20261F`. The spreadsheet is gone, but the glass is now a flat dark rectangle with a pale 28 px strip and the `D` on top; at 300 dpi (cover and p15) it reads as a dead or corrupt display, and the cover hero image looks broken. Fix: fill with the glass tone, e.g. `#DCE8DC` with a `#C9D6C4` or no outline, keeping the same region; or crop the LCD and paste a blank light panel. Two-line change in both `render_photo` and `render_cover`.

**M2 - p23/p24: screen expressions use Czech decimal commas while keys and results use dots.**
`calc_data.py:492` (`expression="0,4×1 + ..."`) is reused as the screen because 10-1 has no `screen_expr`; the p23 mock reads `0,4×1 + 0,2×2 ...` beside the table cell `0.4×1+0.2×2`. `calc_data.py:507-508` does the same for 10-2; p24's mock reads `−0,4 log2 0,4 ...` and the result in the same box is `1.903701696` (dot). A student comparing screen to keys sees two decimal marks in one image. Fix: add `screen_expr` with dots for both cases, keeping the comma `expression` for the Czech `Zadání` line; use `log(2, 0.4)` in the mock rather than `log2 0,4`, which is not what the device shows and not what the table types.

**M3 - p27 (11.1) and p28 tahák still teach divide-and-round, which p26 warns against.**
`calc_data.py:700` says `5 x□ 11 = ÷ 13 =, odečti celou část, ×13 =, zaokrouhli`. That produces `8.00000006` and hides it behind "zaokrouhli"; p26 trap 2 (`calc_data.py:572`) says 3.000000003 is not a remainder. `build_calc_pdf.py:358` (`Zbytek po dělení | a ÷ n =, odečti celou část, × n =`), `build_calc_pdf.py:150` and `calc_data.py:571` repeat the same instruction with no warning. Fix: use the exact one-step route already shown as 11-1's `Zadání`: `5 x□ 11 − 13×3756009 =` -> 8; `7 x□ 8 − 100×57648 =` -> 1; tahák row `a − n×q (q = celá část a÷n)`. Reword traps/HOWTO to "odečti celý násobek modulu". If the example keeps the divide route for teaching, practice and tahák must not present rounding as the method.

**M4 - key and display columns still split tokens across lines.**
`build_calc_pdf.py:83-84` joins keys with `" → "` (breakable spaces). Visible: p15 `×10^x → 1` / `0`; p8 the last `1` alone; p23 display `0.4×1+0.2×2+0.25×3+0.` / `15×3`; p26 `=` alone on line 2; p16/p18/p20 lines that begin with `→`. Fix: join with `"\u00a0→\u00a0"` and bind multi-character tokens with NBSP, or set the key column to 8 pt so 10-2's five-term rows fit.

**M5 - p3: "Přepínač mění jen výstup" is false and contradicts p4.**
`build_calc_pdf.py:238`: "Přepínač mění jen výstup; vstup musí být ve stejné soustavě, jakou píšeš." The DEC/HEX/BIN/OCT keys set the whole number mode (input and output); 1-1 itself presses `x□` before typing `3F9`, and `build_calc_pdf.py:140` correctly says "Vstupní soustavu zvol klávesou DEC/HEX/BIN/OCT". As written, a reader can think the base key only converts a finished result, which is exactly the failure mode behind B1. Fix: "Klávesy DEC/HEX/BIN/OCT přepnou režim Base-N (vstup i výstup); po výpočtu jimi výsledek převedeš. Base-N si pamatuje poslední soustavu, proto zkontroluj první řádek displeje."

**M6 - "vstup desítková" is ungrammatical on p4, p5, p6, p7, p10, p22.**
`build_calc_pdf.py:172` builds `f"vstup {left} → výstup {right}"` from `BASE_NAME` ("desítková", "dvojková", "osmičková"); `:175` and `:177` hardcode the same. `vstup` is masculine, so every assignment line opens with a gender error ("vstup desítková", "výstup dvojková"). Fix: use the label form `vstup: desítková (Dec) → výstup: dvojková (Bin)` (colon makes the ellipsis acceptable), and `vstup i výstup: dvojková (Bin)` for 2-1; or write "vstup v desítkové soustavě".

## Minors

- **p3 legend** (`build_calc_pdf.py:246-256`): no `x²` row although it is used in nearly every case; `x□` and `x^-1` omit their Base-N DEC/HEX roles; `log / ln` says "přepne výstup na BIN" without "v Base-N"; `°' "` should be `°′″` (the row label currently renders as a stray quote).
- **p24 and p27, semicolons:** "log(2; p)" (`calc_data.py:529`), p27 "log(2;0,5)" etc., while p16/p28 use `log(2, …)`. The device types a comma with `SHIFT )`; unify on the comma.
- **p25 caption and answer line** (`calc_data.py:554`): "displej ukazuje výsledek 3^13 ≡ 3 (mod 7); displej 3.000000003" repeats "displej" and reads as if the result were 3.000000003. Use "výsledek 3; displej 3.000000003".
- **p25 promise** (`calc_data.py:537`): "kalkulačka počítá se spojitými čísly" is not what the machine does; say "s reálnými čísly na 15 platných číslic".
- **p28 tahák rows:** `Převod soustavy | MENU 3 → HEX/DEC/BIN/OCT → zadej → =` (`build_calc_pdf.py:349`) reads like a menu entry that does not exist; name the keys (`x² DEC, x□ HEX, log BIN, ln OCT`). `Zbytek po dělení` is the M3 row.
- **p1 and p28:** "manuál Casio fx-570/991EX" (`build_calc_pdf.py:220`, `:374`); the guide is for the 991EX. Use fx-991EX and label the date as a version date.
- **p27:** no chapter 9 entry between 8 and 10; add "9 · (bez cvičení)" or a one-liner. Solutions also switch notation ("MENU 3, HEX, 2 (-) 7 =", `x^-1`, `00001004_16`) instead of the PDF's `→` form.
- **p10 step 3 and p13 step 2:** the hex suffix leaks into Calculate steps ("(−) A", "x^-1 C", `build_calc_pdf.py:74`). Strip the suffix outside Base-N.
- **p23-24, Huffman setup:** the chapter title and practice now say Huffman, but 10-1 still gives 1/2/3/3 without saying they come from a Huffman tree. One sentence in 10-1 ("kódy z Huffmanova stromu pro 4a mají délky 1, 2, 3, 3") would close r1 M4 fully.
- **p26 trap 1:** "po dělení odečti celou část" should be "odečti celý násobek modulu"; "square-and-multiply" is English in a Czech guide (use "binární umocňování").
- **p11 and p25:** "Zkus sám · 3" and "Zkus sám · 10" open the next page before the following chapter; they are labelled, but moving them to the bottom of the preceding page or adding a chapter tag would avoid the lead-in reading.
- **p23 title:** "Huffmanova délka a entropie" is elliptical; "Délka Huffmanova kódu a entropie" reads better.
- **Layout:** density is much better than r1 (p25 97 %, p19 99 %); p28 is a standalone tahák at 36 %, which is acceptable; p12/p13 at 67-70 % are single-case pages with a large photo.

## Checked and found correct (do not re-open)

All numeric results: 3F9 = 1017, 7254_8 = 3756, 101101011_2 = 553_8 = 16B, 1101+1011 = 11000, 101101+111011 = 1101000, FFFFFFED / ED, 2^50 / 3^40 / 50! / 2^40 including the dropped mantissa zeros and the exact 65-digit 50!, 11.57407407 and 19.93156857, 3056 / 3120, 6403 AND 2054 = 2050 = 00000802, 2^31, 0.8125 -> 1101, 3^13 = 1594323 and the 3.000000003 display, 2^10 - 1000 = 24, 10-1 = 2, 10-2 = 1.903701696, practice 10 = 1.75 and 1.742737649, practice 8 = 2 097 151. Running sums on p24 are right to the digit. TOC page numbers and PDF bookmarks match. `MENU 1/3`, `OPTN 2=Not, 3=and`, `log(2, x)` argument order and the 32-bit signed offsets match the official manual. The 11-1 trap is honest and the practice-11.2 result (1) is exact.
