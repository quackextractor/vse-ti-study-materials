# Review B, round 1: calculator guide update

Target: `C:\Projects\VŠE\TI\work\out\07-kalkulacka-cviceni.pdf` (28 pages)
Sources checked: `work/scripts/calc_data.py`, `work/scripts/build_calc_pdf.py`, `work/scripts/calc_figures.py`,
`work/scripts/check_calc_data.py`, `work/scripts/check_calc_pdf.py`, `work/content/4a.md`, `work/content/5b.md`,
course PDFs in `moodle/TI-meterial-den4` and `moodle/TI-meterial-den5`,
manual `C:\Users\Soul\Downloads\fx-570_991EX_EN.pdf`, `work/out/README.md`, top-level `README.md`.

## Verdict: FIX

Two blockers. Both are printed values that a student cannot reproduce by pressing the printed keys.
Everything else (counts, TOC, links, the four headline numbers) is correct.

## Gates run

```
python work/scripts/check_calc_data.py  -> OK calc data: 11 examples, 23 cases, 10 practice sets
python work/scripts/check_calc_pdf.py   -> PDF1 (28, 38, 38, 23, {}) / PDF2 (82, 83, {}) / OK calculator PDFs
```

Gates pass, but see "Checker gaps": the gates do not assert the new final displays and cannot model
the device's 15-digit precision, which is why blocker B1 slipped through.

## Counts: all confirmed

| Claim | Actual | Status |
|---|---|---|
| 28 pages | 28 | ok |
| TOC 38 entries | 38 | ok |
| TOC 38 links | 38 LINK_GOTO on pp. 2, all `link.page + 1 == toc.page` | ok |
| 23 case pages | 23 pages contain "Zadání:" | ok |
| 10 practice sets | "Zkus sám" on 10 pages | ok |
| 11 examples / 23 cases | 11 `Example`, 23 `Case` | ok |
| 12 theory topics / 70 sections | 12 / 70 | ok |
| merged theory 82 pages | 82 | ok |
| cover: "11 témat ... u deseti z nich i cvičení" | practice for 1-8, 10, 11; none for 9 | ok |
| `work/out/README.md`: 23 cases, 11 topics, 10 sets, 28 pages | matches | ok |
| top-level `README.md`: 23 cases, 11 topics, 82 pages | matches | ok |

TOC targets verified against the body, including 10-1/23, 10-2/24, 11-1/25, 11-2/26, solutions/27, tahák/28.
No stale "19" or "9 témat" strings in either README.

## Arithmetic: confirmed

- Average code length `0.4*1 + 0.2*2 + 0.25*3 + 0.15*3 = 2.0`; Kraft `0.5+0.25+0.125+0.125 = 1`, so the
  lengths are a valid prefix code.
- Entropy `-sum(p log2 p) = 1.903701696057348`; displays `1.903701696` and `1.9037`. The four running
  sums in `calc_data.py:510-519` all check: `-0.528771238`, `-0.9931568569`, `-1.493156857`, `-1.903701696`.
- `3**13 = 1594323 = 7*227760 + 3`; `2**10 = 1024 = 1000 + 24`.
- Practice: `2.0`; `1.74273764861 -> 1.742737649`; `5**11 % 13 = 8`; `7**8 % 100 = 1`.
- Existing cases spot-checked and correct: 3F9=1017, 7254_8=3756, 101101011=363=553_8=16B,
  1101+1011=11000, 101101+111011=1101000, -19=FFFFFFED and AND FF=ED, 6403 AND 2054=2050=0x802,
  log2(16)-1=3, 2^31=2147483648, 0.8125*16=13, 2^50/3^40/50!/2^40 mantissas,
  11.57407407, 19.93156857, 1012, 1024.

## Blockers

### B1. `3^13 mod 7` case prints a display sequence that cannot happen (p. 25)

`calc_data.py:545-548`:

- row 3 -> `227760.4286`
- row 4 -> `0.4285714286`
- row 5 -> `3`

`227760.4286 - 227760 = 0.4286`, not `0.4285714286`. The table is inconsistent using only the digits it
prints, before any device behaviour is considered.

With the real key path (`Ans - 227760`), the calculator keeps 15 significant digits (manual p. 14, "Answer
Memory (Ans)"):

```
1594323 / 7      = 227760.428571429
- 227760         = 0.428571429
* 7              = 3.000000003      (not 3)
```

So both row 4 and row 5 are wrong, and the figure on p. 25 prints a hard `3`.

The trap on p. 26 makes it worse: "Zbytek počítej z hodnoty, kterou displej opravdu ukazuje." Computing from
the rounded display gives `0.4286 * 7 = 3.0002`, a larger error than `Ans`.

Fix (pick one, then update the tahák row on p. 28 to match):

1. Device-accurate, minimal: row 4 `0.428571429`, row 5 `3.000000003`, reason "rozdíl 3e-9 je jen
   zaokrouhlení displeje; zbytek je 3".
2. Exact route, better teaching: `3^13 = 1594323`, `÷ 7` shows the mixed fraction `227760 3/7`
   (manual p. 12, S⇔D toggles ab/c), remainder = numerator = 3. This uses only existing keys
   (`sd` is already in `KEYS`) and is exact.
3. Replace the case with one whose quotient terminates or whose error stays below the display
   (e.g. `3^5 mod 7`; 243/7 -> 4.9999999999999 displays `5`).

Also: the brief (AGENT-INSTRUCTIONS-CALCULATOR-UPDATE.md line 39) requires an explanation of repeated
squaring and reduction after each step. The page has only "Vyděl, odečti celou část a desetinnou část
vynásob modulem" (p. 25) and no squaring note anywhere. Add it, or the whole `mod` method remains
unjustified exactly where it fails.

### B2. Practice 8, part 2: answer is off by one level (p. 27)

Prompt p. 21: "Dokonale vyvážený strom má 1 048 575 uzlů."
Solution p. 27: "2. h = 20; listů 1 048 576 · klávesy: log(2,1048576)-1 = a 2^20 ="
`calc_data.py:683-686`.

`1 048 575 = 2^20 - 1`, so `h = log2(n+1) - 1 = 20 - 1 = 19` and leaves `= 2^19 = 524 288`.
`h = 20` / `2^20` leaves belongs to `n = 2^21 - 1 = 2 097 151`. The guide's own key step
(`log(2,1048576)-1`) evaluates to 19, so the answer contradicts its own keys.

Fix: "h = 19; listů 524 288 · klávesy: log(2,1048576)-1 = a 2^19 =".
Part 1 (63 uzlu -> h=5, 32 leaves) is correct.

## Majors

### M1. Decimal mark is mixed across the guide (pp. 23-24, 27 vs pp. 25-26, 28)

`calc_data.py:495-519` and `688-694` write Czech commas and `log(2;0,4)`; the rest of the guide writes
dots and `log(a,b)`. Manual p. 8: "Decimal Mark  Dot(diamond); Comma ... When dot is selected as the
decimal mark, the separator for multiple results is a comma." So `log(2;0,4)` is correct only in the
Comma configuration, `log(a,b)` only in Dot. Nothing on p. 3 tells the reader to change the setting,
and examples 1-9 all use Dot.

Evidence: p. 23 `0,4×1+0,2×2`; p. 24 `−0,528771238`, `log(2; 0,4)`; p. 27 `log(2;0,5)`; but p. 25
`227760.4286`, p. 27 `log(2,1×10^8)`, p. 28 `log(a,b): log, základ, SHIFT+), číslo, )`.

Fix: convert example 10 and practice 10 to Dot (`0.4`, `log(2,0.4)`), or add an explicit
"SETUP > Decimal Mark > Comma" step and convert the whole guide. One configuration, everywhere.

### M2. p. 23, step 3 display cell wraps inside a number

Rendered at 110 dpi the cell reads `0,4×1+0,2×2+0,25×3+0,` / `15×3`. The string is 30 characters and
passes `check_calc_data.py:93` (`len(step.screen) <= 44`), but the Display column fits about 22.
Fix: shorten the shown expression (e.g. `…+0,25×3+0,15×3` or split the step) or widen the column; lower
the checker limit or measure rendered width.

### M3. Wrong source page claim for example 10 (`calc_data.py:531`)

Claim: `4a VYUKA s. 18–21; 4a PRE_READ s. 5–8`.
Reality: `4a_Huffman_halda_VYUKA_BEZ_RESENI.pdf` pp. 18-21 are the Huffman section title, a prefix-code
exercise and two decode examples. No average code length, no entropy. "entrop" occurs in none of the
three 4a PDFs (and in no course PDF under `moodle/`). The weighted length sum is at 4a VYUKA p. 25
(table with `li`, "celkový počet nul a jedniček") and 4a PRE_READ p. 5 (`5·1+2·2+2·3+1·4+1·4 = 23 bitů`).

Fix: `4a VYUKA s. 25; 4a PRE_READ s. 5`, and mark entropy as an extension outside the source (or drop
the claim that it is exam material). Not printed in the PDF (only the generic footer on p. 28), so no
student impact, but it is a false provenance claim.

Example 11's `5b VYUKA s. 3–9; 5b PRE_READ s. 2–6` does check out (5b VYUKA p. 3 division with
remainder, p. 5 remainders of sum/product; PRE_READ p. 2 negative remainders, p. 3 congruence).

## Minors

1. Practice 11, part 1 (p. 27): answer `8` is mathematically right, but the printed path ends at
   `8.00000006` (`48828125/13 = 3756009.61538462`, `0.61538462*13`). Add "(displej 8.00000006;
   zbytek 8)" or use the fraction route. `calc_data.py:695-699`.
2. Fig. 11-1 (p. 25) mocks `3^13 − 7×227760` with result `3`, an expression the step table never
   enters; the last real screen is the result of `Ans×7`. Every other mock shows the actual final
   screen. Make it `Ans×7` or label it "zadání".
3. The lengths `1,2,3,3` for `p = 0.4/0.2/0.25/0.15` are a valid prefix code but not the Huffman code
   for those weights: Huffman merges 0.15+0.20=0.35, 0.25+0.35=0.60, 0.40+0.60, giving 0.4->1, 0.25->2,
   0.2->3, 0.15->3 and average 1.95. Add "délky jsou zadané" (or use the Huffman lengths and 1.95), so a
   student who builds the tree does not think the guide is wrong.
4. p. 23 step 2 reason "Dvě nejčastější délky: 0,4×1 a 0,2×2." — 0.4 and 0.2 are probabilities, not
   lengths (`calc_data.py:496`). Use "dva nejpravděpodobnější znaky".
5. p. 25 intro "kalkulačka počítá se spojitými čísly" — it computes with 15-digit decimal floats, not
   continuous numbers. "v desetinné soustavě, ne v celých číslech" is accurate.

## Manual facts (verified)

- No `mod`, remainder, quotient, `Int` or `Intg` function anywhere in the 46-page fx-570/991EX manual
  (full-text search). The single "remainder" hit on p. 10 is about a fraction template and unrelated.
  The guide's "Kalkulačka nemá klávesu mod ani funkci zbytku" is correct.
- `log(a,b)`: p. 15 "Use log to input log(a,b) ... log 2 SHIFT(,) 16 ) = 4". The guide's
  `log -> 2 -> SHIFT -> ) -> ...` path is right.
- `OPTN 3 = and`, `OPTN 2 = Not`: p. 24 key lines `1010 OPTN 3 (and) 1100 =` and `OPTN 2 (Not)`. The
  p. 3 legend and cases 3 and 7 are right.
- `Ans` memory: p. 14. The `Ans` chaining in example 10 is correct.
- `Rnd` exists (pp. 17-18) and would have made the `mod` case exact at display precision; unused.

## Checker gaps

- `check_calc_data.py:103-115` `expected_displays` omits all four new cases (Průměrná délka kódu,
  Entropie, 3^13 mod 7, 2^10 mod 1000), contrary to the brief. This is why B1 passed.
- `check_calc_data.py:67` `abs(((3**13 / 7) - 227_760) * 7 - 3) < 1e-9` runs in 53-bit float and cannot
  see the 15-digit device error. Simulate with `decimal.getcontext().prec = 15`:
  `0.428571429 * 7 == 3.000000003`.
- `check_calc_data.py:61` `2**5 - 1 == 31 and 2**4 == 16` is stale and covers neither practice 8 part;
  add `63 -> h=5, 32 leaves` and `1048575 -> h=19, 524288 leaves`.
- `check_calc_pdf.py:24,31` accept TOC >= 33 while the file has 38; the count is not pinned.
