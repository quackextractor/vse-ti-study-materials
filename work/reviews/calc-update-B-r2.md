# Review B, round 2: calculator guide update

Target: `C:\Projects\VŠE\TI\work\out\07-kalkulacka-cviceni.pdf` (28 pages)
Checked: `work/scripts/calc_data.py`, `work/scripts/check_calc_data.py`, `work/scripts/check_calc_pdf.py`,
`work/scripts/calc_figures.py` (screen mock source), `work/scripts/build_calc_pdf.py` (caption source),
`work/out/README.md`, top-level `README.md`, `work/content/4a.md`, `work/content/5b.md`,
`AGENT-INSTRUCTIONS-CALCULATOR-UPDATE.md`, manual `C:\Users\Soul\Downloads\fx-570_991EX_EN.pdf` pp. 8, 11-15, 41-43.

## Verdict: FIX

No blockers. The r1 blockers are genuinely fixed: the 3^13 chain is now device-accurate and reproduces
exactly on a 15-digit machine, and practice 8 part 2 is arithmetically right. What remains is a set of
majors, all cheap to fix: the figure on p. 25 now contradicts its own new caption, p. 25 still says the
calculator "počítá se spojitými čísly", the decimal mark is still mixed, and the p. 23 display cell still
wraps inside `0.15`.

## Gates run (pass)

```
python work/scripts/check_calc_data.py  -> OK calc data: 11 examples, 23 cases, 10 practice sets
python work/scripts/check_calc_pdf.py   -> PDF1 (28, 38, 38, 23, {}) / PDF2 (82, 83, {}) / OK calculator PDFs
```

Gates still do not assert intermediate screen strings, so they cannot catch a wrong p. 25 figure or the
p. 23 wrap (see "Checker gaps").

## Fixes from r1: verified

### 1. `3^13 mod 7` display chain is now correct and reproducible (was blocker B1)

p. 25 step table now prints `1594323` -> `227760.4286` -> `0.428571429` -> `3.000000003`, and the result
line reads `3^13 ≡ 3 (mod 7); displej 3.000000003`.

Simulated at the device's stated internal precision (manual p. 41: "Number of Digits for Internal
Calculation 15 digits"):

```
decimal prec=15
3^13                = 1594323
1594323/7           = 227760.428571429   display 227760.4286
- 227760            = 0.428571429        display 0.428571429
* 7                 = 3.000000003        display 3.000000003
```

So the table is consistent with what the keys actually produce, and the 15-digit truncation is the true
cause. Mathematically sound: 3^13 = 1594323 = 7*227760 + 3, and 3/7 = 0.428571428... does not terminate,
so the stored fraction is already rounded and ×7 exposes 3e-9.

Pedagogically it is nearly there, with two gaps:
- The trap says "1/7 se na 15 míst nevejde" (`calc_data.py:572`). The fraction actually kept is **3/7**,
  not 1/7. The statement is true but off-target; a sharp student will ask why 1/7 when the screen shows
  3/7.
- Nothing says that `Ans` holds 15 digits while the display shows 10, so step 3 -> step 4 looks like the
  guide pulled four extra digits out of nowhere. One clause in step 4's "Proč" ("Ans počítá s 15 místy,
  displej ukazuje 10") closes it.

### 2. Practice 8 part 2 is fixed (was blocker B2)

p. 21 prompt: 2 097 151 uzlu; p. 27 answer: `h = 20; listů 1 048 576 · klávesy: log(2,2097152)-1 = a 2^20 =`.
`2 097 151 = 2^21 - 1`, so h = 21 - 1 = 20, leaves 2^20 = 1 048 576. Keys evaluate to 21 - 1 = 20. Correct.
Part 1 (63 -> h = 5, 32 leaves) still correct. No stale `1 048 575` / `h = 19` / `524 288` strings anywhere
in the PDF (full-text search).

### 3. Practice 10 is fixed and now internally consistent with Huffman

p. 25: lengths 1, 2, 3, 3 with p = 0.5 / 0.25 / 0.15 / 0.1; p. 27 answers 1,75 and 1,742737649.

- `0.5*1 + 0.25*2 + 0.15*3 + 0.1*3 = 1.75` exact.
- Kraft: 0.5 + 0.25 + 0.125 + 0.125 = 1, valid prefix code.
- Entropy = 1.7427376486136672 -> 1.742737649. Correct.
- These weights genuinely produce those lengths under Huffman (merge 0.1+0.15=0.25, 0.25+0.25=0.5,
  0.5+0.5), so the r1 "lengths are not the Huffman code" objection no longer applies to practice 10.

### 4. Example 10 source citation is fixed

`calc_data.py:532` now reads `4a VYUKA s. 25; 4a PRE_READ s. 5`. Matches r1's finding (weighted length sum at
4a VYUKA p. 25, `5·1+2·2+2·3+1·4+1·4 = 23 bitů` at 4a PRE_READ p. 5). The PDF prints no per-example source,
only the generic footer, so this is provenance only.

### 5. Repeated-squaring warning is present

p. 26, third bullet: "U velkých exponentů použij square-and-multiply a redukuj modulo po každém kroku."
(`calc_data.py:573`). Present as required by the brief line 39, but see M4: the brief asks to explain *why*.

## Counts, TOC, links, READMEs: all confirmed

| Claim | Actual | Status |
|---|---|---|
| 28 pages | 28 | ok |
| TOC 38 entries | 38 (15 level 1 + 23 cases) | ok |
| TOC 38 links | 38 LINK_GOTO, all on p. 2, none extra | ok |
| every TOC target | `link.page + 1 == toc.page`, no missing | ok |
| 23 case pages | 23 pages with "Zadání:" | ok |
| 10 practice sets | "Zkus sám" on pp. 7, 9, 11, 14, 16, 18, 19, 21, 25, 26 | ok |
| no practice for 9 | absent, matches cover "u deseti z nich i cvičení" | ok |
| 11 examples / 23 cases / 12 topics / 70 sections | 11 / 23 / 12 / 70 | ok |
| merged theory 82 pages, 83 TOC | 82, 83 | ok |
| `work/out/README.md:48` | 23 cases, 11 topics, 10 sets, 28 pages | ok |
| `README.md:12` | 23 cases across 11 topics | ok |

TOC body targets spot-checked: 10-1/p. 23, 10-2/p. 24, 11-1/p. 25, 11-2/p. 26, solutions/p. 27, tahak/p. 28.
No stale "19 cases", "9 témat" or "osmi" strings in either README.

## Blockers

None.

## Majors

### M1. p. 25 figure still shows `3`, while the caption and result line say `3.000000003`

`Obr. 11-1` mocks the expression `3^13 − 7×227760` with a hard `3` bottom-right. The caption directly
under it reads "displej ukazuje výsledek 3^13 ≡ 3 (mod 7); displej 3.000000003", and the "Výsledek:" line
repeats `3.000000003`. Image and caption contradict each other on the one page that teaches this exact
number.

Mechanism: `calc_figures.py:118` draws `case.screen_expr or case.expression` and `:126` draws
`case.result` (= `3`), while `build_calc_pdf.py:294-295` builds the caption from
`case.answer or case.result` (`3^13 ≡ 3 (mod 7); displej 3.000000003`). Every other mock in the guide
reproduces the printed final screen; this one reproduces the one-shot exact route instead.

Fix: set `screen_expr="Ans×7"` for this case (the real final screen) and keep `result="3"`, or drop
`screen_expr` so the mock shows the same expression the table ends on. If you keep the exact route,
label the figure "zadání" and stop calling it the display of the result.

### M2. p. 25 still claims the calculator "počítá se spojitými čísly"

`calc_data.py:537`, printed as the example 11 promise: "Klávesa mod není: kalkulačka počítá se spojitými
čísly." One page later the trap explains the 3e-9 error by 15-digit truncation (`calc_data.py:572`). The
two statements cannot both be true: a machine with 15 internal digits is discrete, and that discreteness
is exactly why `3.000000003` appears. The claim also invites the wrong mental model ("continuous, so
exact") on the page whose whole point is display error.

Fix: "kalkulačka počítá v desetinné soustavě s 15 místy, ne v celých číslech."

### M3. Decimal mark is still mixed, now visibly inside single pages

- p. 24 trap: "log2 p zadej jako log(2; p)" (`calc_data.py:529`) — semicolon separator, i.e. Comma mode.
- p. 27 practice 10: `0,5×1+0,25×2+...` and `log(2;0,5)` (`calc_data.py:694-695`).
- p. 27 practice 5, same page: `log(2,1×10^8)` (`calc_data.py:670`) — comma separator, Dot mode.
- p. 28 tahak: `log(a,b)` (`calc_data.py` tahak row) — Dot mode.
- p. 23: figure mock prints `0,4×1 + 0,2×2 + ...` while the step table under it prints `0.4×1+0.2×2`.

Manual p. 8: "Decimal Mark Dot◆; Comma ... When dot is selected as the decimal mark, the separator for
multiple results is a comma (,). When comma is selected, the separator is a semicolon (;)." Page 3 of the
guide never tells the reader to change the setting, so the default is Dot.

Impact: a student who follows p. 24 literally types `log(2;0,5)`; in Dot mode the comma is the
multi-result separator, not a decimal mark, and `0,5` fails. The key hint (`SHIFT+)`) is correct, so
nobody is truly stuck, but the guide contradicts itself twice on p. 27 and once between p. 23 figure and
table.

Fix: one configuration everywhere. Keep table screens in Dot (they are device-accurate), so convert the
prose: `0.5`, `log(2,0.5)`, `log(2,p)`, and regenerate the p. 23 mock from a dot-decimal expression.

### M4. The precision/squaring story is stated but not explained

Brief line 39: "Explain why large modular powers need repeated squaring and reduction after each step: the
raw power loses precision and `Ans - n*floor(Ans/n)` is only safe while the intermediate is exact."
Present now: the rule ("square-and-multiply ... redukuj modulo po každém kroku", `calc_data.py:573`).
Missing: the *because*. And step 4's display (`0.428571429` after a `227760.4286` screen) is unexplained
without the 15-vs-10-digit note.

Fix (two clauses, no new page): step 4 "Proč" -> "Odečti celou část; Ans má 15 míst, displej 10." and the
third trap -> "Surová mocnina se do 15 míst nevejde, proto po každém násobení zmenši modulo."

### M5. p. 23 step 3 display cell still wraps inside a number

Rendered at 140 dpi the cell reads `0.4×1+0.2×2+0.25×3+0.` / `15×3`, splitting `0.15`. The string is 25
characters and passes `check_calc_data.py:93` (`len(step.screen) <= 44`), but the Display column fits about
22 at the current font. r1 M2, unfixed.

Fix: shrink the screen font for long screens (or widen the Display column), and replace the 44-char data
limit with a measured-width check, otherwise the gate cannot see this.

## Minors

1. p. 26 trap says "1/7 se na 15 míst nevejde" (`calc_data.py:572`); the kept fraction is 3/7. Use "3/7 =
   0,428571428... se na displej nevejde".
2. Example 10 still sells 2.0 as the Huffman average (`calc_data.py:491` "Průměrná délka kódu", :487
   promise "Huffmanova délka"). For p = 0.4/0.2/0.25/0.15 Huffman gives 0.4->1, 0.25->2, 0.2->3, 0.15->3
   and average 1.95; the printed lengths (1,2,3,3) are valid but not optimal. Practice 10 avoids this by
   saying "Kódy mají délky"; example 10 does not. Add "délky jsou zadané, ne optimální" or print 1.95.
   r1 minor 3, unresolved for example 10 (resolved for practice 10).
3. `calc_data.py:496` reason "Dvě nejčastější délky: 0,4×1 a 0,2×2." — 0.4 and 0.2 are probabilities, not
   lengths. r1 minor 4, unfixed.
4. Practice 11 part 1 answer is `8` but the device ends on `8.00000006` (verified: 5^11/13 =
   3756009.61538462, *13 = 8.00000006). "zaokrouhli" was appended (`calc_data.py:700`), which is a hint, not
   the display. Better: `8 (displej 8.00000006)`. r1 minor 1, partially fixed.
5. p. 24 caption says "displej ukazuje výsledek 1,9037" while the mock shows `1.903701696`. Same class of
   caption/mock mismatch as M1, smaller because it is only rounding.
6. p. 28 tahak row "Zbytek po dělení: a ÷ n =, odečti celou část, × n =" has no caveat for non-terminating
   quotients; add "(u necelého podílu displej ukáže 3.000000003, zbytek zaokrouhli)".
7. `work/out/README.md:51-58` build block omits `python work/scripts/check_calc_data.py`, the only gate that
   checks the new numbers.

## Checker gaps (r1 list, status)

- `check_calc_data.py:103-119` now covers all four new cases — fixed, but it asserts only `case.result`, not
  the intermediate screens, so `0.428571429` / `3.000000003` and the p. 25 mock are unguarded.
- `check_calc_data.py:67` still uses 53-bit float (`abs(((3**13 / 7) - 227_760) * 7 - 3) < 1e-9`); it cannot
  see a 15-digit device error. Not fixed.
- `check_calc_data.py:61` still asserts the stale `2**5 - 1 == 31 and 2**4 == 16`; neither practice 8 answer
  (63 -> h = 5 / 32 leaves, 2 097 151 -> h = 20 / 1 048 576 leaves) is asserted. Not fixed.
- `check_calc_pdf.py:24,31` still accept `>= 33` TOC entries/links while the file has 38. Not fixed.

## Manual facts re-verified

- p. 41: "Number of Digits for Internal Calculation 15 digits"; "Precision ... ±1 at the 10th digit".
  Supports the p. 26 trap and the 15-vs-10-digit explanation.
- p. 8: Decimal Mark Dot◆/Comma; input always uses a dot; separator is `,` in Dot mode and `;` in Comma
  mode. Confirms M3.
- p. 14: Ans memory holds the last result. p. 11: S⇔D toggles fraction/decimal (would have given an exact
  route).
- p. 15: `log(a,b)` entered as log, base, SHIFT+(,), value, ). Matches the guide's key path.
- No `mod` / remainder / `Int` function in the manual; the guide's "no mod key" statement remains correct.

## Evidence

- p. 25 step table and `Obr. 11-1`: extracted text plus 140 dpi render; figure reads `3^13 − 7×227760` and
  `3`, caption reads `displej 3.000000003`.
- p. 23 step 3 render: `0.4×1+0.2×2+0.25×3+0.` / `15×3`.
- p. 23 figure: `0,4×1 + 0,2×2 + 0,25×3 + 0,15×3` (commas) vs table dots.
- p. 26 traps and p. 27 solutions text, quoted above.
- Decimal simulation (`decimal.getcontext().prec = 15`) reproducing every screen in example 11-1 and
  practice 10/11.
