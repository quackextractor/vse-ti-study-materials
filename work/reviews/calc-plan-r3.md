# Plan review r3: calculator guide PDF

Reviewer: r3 plan reviewer (subagent)
Date: 2026-11-30
Plan: `C:\Projects\VŠE\TI\docs\superpowers\plans\2026-11-30-calculator-pdf.md` (revision 3)
Artifacts checked: `work/reviews/calc-plan-r1.md`, `work/reviews/calc-plan-r2.md`, `work/scripts/calc_data.py`, `work/scripts/check_calc_data.py`, `work/scripts/calc_figures.py`, all `work/calc-fig/*.png`, `work/manual-p5.png`, `work/manual-p6.png`, `work/manual-p24.png`, `work/manual-p25.png`, the source photo `C:\Users\Soul\Downloads\fx-991EX_F.png`, and the six guide PDFs under `work/out/`.
No source, data, figure or PDF was edited. Checker run:

```
python work\scripts\check_calc_data.py
OK calc data: 8 examples, 18 cases, 3 exercises, 16 TOC entries
```

## Verdict

**REVISE. 35/50 (closure re-check 2026-11-30; R4-R8 closed, R1-R3 still open).**

The architecture is sound and several blockers are genuinely closed: PDF 1 now uses native reportlab anchors, PDF 2 has 32 sections and a dynamic front-page offset, the 13 pt heading filter works, E2(c) uses 10^6, the two Base-N results are padded, and the screen expressions are fixed. But the deliverable is still not executable as written: the key coordinates do not match the measured grid and the photos show rings on shift labels, `answer`/`exact` are not the promised prose/numeric fields, and the final Base-N step screens do not match the two-line results that Task 3 requires. This remains a data-and-figure correction pass, not a redesign.

Score breakdown:

| Area | Score |
|---|---|
| Data and numeric correctness | 11/15 |
| Figure geometry and legibility | 5/10 |
| PDF 1 build and TOC | 8/10 |
| PDF 2 merge, links, outline | 7/10 |
| Task tests and executability | 4/5 |
| **Total** | **35/50** |

## Closure re-check (R1-R8, 2026-11-30)

Re-checked only the eight r3 blockers against plan revision 3, `calc_data.py`, `check_calc_data.py`, `calc_figures.py` and the regenerated `work/calc-fig/*.png`.

| Blocker | Status | Evidence and residual |
|---|---|---|
| R1 coordinates / rings | **OPEN** | Plan §3.2 line 38 is now one table (good), but `calc_data.py` lines 15-56 still is not the measured grid: `MENU` 590 vs measured 522, `ON` 690 vs 607, `ALPHA` 228 vs 285; function rows 780/830 vs 767/822; lower columns 352/510 vs 379/490. `calc_figures.py` line 44 draws rings at these values and has no crop assert, despite §3.2 promising one. `1-photo.png` puts the MENU ring between MENU and ON; `3-photo.png` puts the 3 and 9 rings over `Ran#` and `CONST`. |
| R2 screen_expr / answer / exact | **OPEN** | `screen_expr` is now present and `3-screen.png` / `8-screen.png` show the correct final expressions (`FFFFFFED AND FF` and `2^3`). But `Case.answer` still defaults to `result` (data lines 102-106), so 11 of 18 answers are just `result`; three more explicit answers are bare (`1110`, `11000`, `1101000`). `exact` is still `"11.574074074 dne"` and `"19.9315685693 s"` (lines 331/342), not numeric. |
| R3 two-line Base-N | **OPEN** | `Case.result` is fixed: 14 is two lines (line 159) and case 7 is two lines (line 402); checker lines 88/94 updated. But the final step screens still are not: 1a-1 step 3 is `"1110"` (line 157) and case 7 step 5 is a 32-bit one-liner (line 400). Plan Task 3 line 335 requires the final step screen to equal `result`, so the build gate fails. |
| R4 E2 10^6 | **CLOSED** | Data line 474 now has `(86400x1x10^6)` and answer `1 157,4 dne`. Residual: checker line 52 asserts the formula but not the data string, so a regression would pass. |
| R5 >= 28 px | **CLOSED** | `calc_figures.py` line 77 uses 32 px through 24 characters, 28 px above; `5-screen.png` is 28 px = 9.2 pt at 88 mm, above 8 pt. |
| R6 at-least-once | **CLOSED** | Plan Task 3 line 335 now says "at least once" and explicitly allows the repeat; no "exactly once" wording remains. |
| R7 `sub` | **CLOSED** | Plan §3.5 line 104 now uses `sub`; data and `GOLDEN` use `sub`. |
| R8 displays | **CLOSED** | Data line 475 has `1.551121004x10^25`; line 488 has `00000084`; line 403 has `00000802`. |

**Final: REVISE, 35/50.** R4-R8 are closed. R1, R2 and the R3 step-screen equality remain; fixing those three makes the plan executable. No source, data, figure or PDF was edited during this re-check.

## r2 blocker closure status

The table below records the original r3 findings; current statuses are in the Closure re-check above.

| r2 | Status | Evidence |
|---|---|---|
| B1 coordinates | **OPEN** | Three different coordinate sets still exist: plan §3.2 line 38, stale §6 lines 198-211, and data lines 15-56. All three are wrong against the photo grid; rings on `1-photo`, `3-photo`, `7-photo`, `8-photo` sit on DEC/HEX/BIN labels, `tan⁻¹ F`, `Ran#`, `CONST`, and the Ans/= boundary. |
| B2 result/answer/exact | **OPEN** | `Case.answer` still defaults to `result` (data lines 100-104), so most callouts are bare numbers, not prose. `exact` carries units for 5a/5b and display strings for Base-N. Case 3 and case 8 mock screens show a line 2 that does not produce line 3. |
| B3 Base-N padding | **OPEN** | 1a-1 result is one 16-bit line; case 7 result is one 16-bit line. `check_calc_data.py` lines 88 and 94 enshrine both; Task 3 line 343 also enshrines them. Manual p24/p25 show 32 bits as two 16-bit lines. |
| B4 E2(c) denominator | **OPEN** | Data line 468 still says `(86400×1×10^7)`; the correct value is `(86400×1×10^6)`. The answer `1 157,4 dne` is right; the printed path yields 115.74. The checker line 52 tests the formula, not the data string. |
| B5 PDF 2 total 38/39 | **CLOSED (mechanism)** | §4.2 line 173, §8.2 line 284 and Task 4 line 355 use `1 cover + len(toc_pages)` and `front_pages + 35`, so 38 or 39 is derived, not hardcoded. One stale sentence remains in §9 line 301; see M4. |
| B6 native PDF 1 anchors | **CLOSED** | §8.1 lines 274-278 and Task 3 line 341 require `bookmarkPage` + 4-tuple `TOCEntry` + `addOutlineEntry`, no PyMuPDF pass. reportlab 5.1.2 `TableOfContents.addEntry(level, text, pageNum, key=None)` supports the 4-tuple. |
| B7 32 sections | **CLOSED** | `THEORY_TOC` has 32 unique sections; Task 4 line 355 and the checker assert 32; the outline is 6 + 32. |
| B8 13 pt filter | **OPEN (wording risk)** | The filter works, but §8.2 line 283 says "search from the first content page, not the cover". Each guide has no separate cover: page 1 carries the 21 pt title and the first one or two 13 pt H2 sections. 8 of 32 entries live on page 1. See M2. |
| B9 glyph gate | **PARTIAL** | The final-text gate and the `x□` exception are specified, but the builder conversion is only described for "data labels such as `3F9₁₆`"; answers, `why` strings and traps also contain U+00B2/U+207B/U+2081-2086. No general `rich()` mapping is specified. See M3. |
| B10 figures >= 8 pt | **OPEN** | Photo is 75 mm and rings are unnumbered, but the long-expression branch is 20 px: 20/760 × 88 mm = 2.32 mm = 6.57 pt, below the 8 pt floor. `5-screen.png` proves it. See R5. |

The detailed sections below are the original r3 write-up. R4, R5, R6, R7 and R8 have since been closed; use the Closure re-check above for current status.

## Blockers

### R1 (B1) Key coordinates are still wrong; rings cover labels

**Plan:** §3.2 line 38, §6 lines 198-211, §13 line 404 (claim "all key centres remeasured").
**Data:** `work/scripts/calc_data.py` lines 15-56.
**Figures:** `work/scripts/calc_figures.py` ring drawing; no keycap-box assert.

**Evidence.** The photo is 759×1420; measured light-keycap centres are a regular grid:

- Keypad columns x = 159, 269, 379, 490, 600; rows y = 991, 1082, 1172, 1263.
- Function block columns x = 154, 241, 332, 415, 507, 590; rows y = 767 (x², x□, log, ln), 822 ((−), °'", x⁻¹, sin, cos, tan), 889 (STO, ENG, (, ), S⇔D, M+).
- Top round keys: SHIFT (135,568), ALPHA (285,568), MENU (522,568), ON (607,568). OPTN (154,670), CALC (241,670).

The current values are off by 15-58 px in the places that matter:

| Key | Plan §3.2 | Data | Measured |
|---|---|---|---|
| MENU | 540,570 | 540,570 | 522,568 |
| ALPHA | 228,570 | 228,570 | 285,568 |
| ON | 650,570 | 650,570 | 607,568 |
| log | 522,765 | 522,765 | 507,767 |
| xbox | 427,765 | 427,765 | 415,767 |
| ln | 617,765 | 617,765 | 590,767 |
| tan | 617,815 | 617,815 | 590,822 |
| minus | 143,815 | 143,815 | 154,822 |
| M+ | 617,895 | 617,850 | 590,889 |
| 9 | 352,997 | 352,997 | 379,991 |
| 6 | 352,1092 | 352,1092 | 379,1082 |
| 3 | 352,1187 | 352,1187 | 379,1172 |
| mul | 510,1092 | 510,1092 | 490,1082 |
| div | 650,1092 | 650,1092 | 600,1082 |
| add | 510,1187 | 510,1187 | 490,1172 |
| sub | 650,1187 | 650,1187 | 600,1172 |
| Ans | 510,1282 | 446,1267 | 490,1263 |
| = | 650,1282 | 541,1267 | 600,1263 |
| AC | 650,997 | 650,997 | 600,991 |
| DEL | 510,997 | 510,997 | 490,991 |

The ring is 68×56 px at 1500 (34×28 source), so a 15-30 px offset is enough to put the stroke over the neighbouring label. The rendered photos show it: `3-photo` has the `x²` ring on `DEC`, `x□` on `HEX`, `(−)` on `log A`, `tan` on `tan⁻¹ F`; `7-photo` has `log` on `BIN` and `2` on `Ran#`; `8-photo` has `sub` outside the `−` key and `=` on the Ans/= boundary; `1-photo` has the `x²`/`x□` rings on DEC/HEX.

**Fix.**

1. Replace all three coordinate sets with one grid in `calc_data.py`:
   - `0` (159,1263), `dot` (269,1263), `e10` (379,1263), `ans` (490,1263), `eq` (600,1263)
   - `1` (159,1172), `2` (269,1172), `3` (379,1172), `add` (490,1172), `sub` (600,1172)
   - `4` (159,1082), `5` (269,1082), `6` (379,1082), `mul` (490,1082), `div` (600,1082)
   - `7` (159,991), `8` (269,991), `9` (379,991), `DEL` (490,991), `AC` (600,991)
   - `x2` (332,767), `xbox` (415,767), `log` (507,767), `ln` (590,767)
   - `minus` (154,822), `dms` (241,822), `inv` (332,822), `sin` (415,822), `cos` (507,822), `tan` (590,822)
   - `lparen` (332,889), `rparen` (415,889), `sd` (507,889), `mplus` (590,889)
   - `SHIFT` (135,568), `ALPHA` (285,568), `MENU` (522,568), `ON` (607,568), `OPTN` (154,670), `CALC` (241,670)
2. Delete the duplicate literal `KEYS` dict in §6 lines 198-211; make §6 show `from calc_data import KEYS` so there is exactly one set.
3. Add `KEY_BOXES` (keycap bounding boxes) and assert each ring's bbox is inside its keycap box and its width/height are at least 80 % of the keycap's; this is the "not on the printed label" test. A centre-inside-box test alone does not catch a ring drawn over the label.
4. Regenerate all 8 photos and 8 screens. Task 2 line 328 currently promises this assert; `calc_figures.py` has no assert and no keycap boxes.
5. Re-check the four photos named above at 100 % after regeneration.

This is the single largest blocker. The false closure line §13 line 404 ("all key centres remeasured") must be corrected rather than repeated.

### R2 (B2) `Case.result` is not always the final screen; `answer` is not prose; `exact` is not numeric

**Plan:** §6 lines 219-225 (the `Case` dataclass still has `label, steps, result, exact, expression` and no `answer`/`value`), §7.3 lines 259-262 ("Line 2: expression"), §13 line 405.
**Data:** `calc_data.py` lines 90-104 (defaults `exact = result`, `answer = result`), lines 157, 239-248, 416-424; answers at 158, 183, 209, 221, 399, 482.

**Evidence.**

- `answer` defaults to `result`; 3F9 → `1017`, 14→bin → `1110`, 7254 → `3756`, 2^50 → `1.125899907×10^15`, 5a → `11.57407407`, 6a → `1012`. These are not the one-sentence prose summaries the plan promises.
- `exact` is `"11.574074074 dne"` and `"19.9315685693 s"` (units, so not numeric). For Base-N cases it is the display string (`"000000ED"`, `"0000016B"`, a two-line padded string), not a numeric value.
- Case 3 (`−19 v 8 bitech`) has `expression="−19"` and `result="000000ED"`, but the result comes from the final `AND FF` step (data lines 244-247). The mock screen `3-screen.png` therefore shows the false equality `−19 = 000000ED`; the device would show `FFFFFFED` after `−19 =`, and `000000ED` only after `AND FF`.
- Case 8 (`n = 15 uzlů`) has `expression="log(2, 16) − 1"` and `result="8"`, but the 8 comes from the following `2^3` step (data lines 416-424). `8-screen.png` shows the false equality `log(2,16)−1 = 8`; the actual value is 3. This is the same defect r2 flagged, now visible in the rendered screen.
- The `Case` interface in §6 has no `answer` or `value`, so an implementer following §6 cannot build the callout the plan describes.

**Fix.**

1. Add `screen_expression` to `Case` (or set `expression` to the final expression) and render that on line 2. For case 3 use `−19 AND FF`; for case 8 use `2^3`. Keep the derivation in the step table.
2. Require an explicit `answer` for every case; remove the silent `answer = result` default. Add a checker assertion that `answer` contains a space and differs from `result` (or is at least a sentence, not a bare number).
3. Make `exact` a bare numeric string. Move units (`dne`, `s`) into `answer`. For Base-N, store an integer plus a base field, or document that `exact` is parsed with `int(exact.replace(" ", "").replace("\n", ""), 16)` and add a checker test.
4. Update §6's dataclass to the real 7-field interface (`label, expression, steps, result, exact, answer, value`) so the plan and data agree.
5. Add an assertion that for every multi-step case, the final step's `screen` equals `result` (after padding/splitting) and that `screen_expression` is the expression that produces it.

### R3 (B3) Base-N results are still 16-bit one-liners

**Plan:** §3.4 line 70 ("binary 0000 1000 0000 0010"), §3.5 line 89 (1a-1 final screen one line), §3.6 line 113 ("BIN as two 16-bit lines"), §13 line 406 (claims B3 closed).
**Data:** `calc_data.py` line 157 (1a-1 one line), line 398 (case 7 low 16 only), step 396 (32 bits on one line).
**Checker:** `check_calc_data.py` lines 88 and 94 hardcode the wrong strings.
**Task:** §10 Task 3 line 343 requires `0000 0000 0000 1110` and `0000 1000 0000 0010`, so the test enshrines the bug.

**Evidence.** Manual p24 shows `11 + 1 =` as two lines: `0000 0000 0000 0000` / `0000 0000 0000 0100`. Manual p25 shows the logical AND and Not results the same way. The plan's §3.5 lines 93-94 and 103 already use two lines for cases 2 and 7; only 1a-1 and the data's case 7 regress. The plan's own §3.4 line 107 ("the device shows all 32 bits; the guide also prints the low 16 bits") is a deliberate compromise that contradicts the task requirement that `Case.result` be exactly the device screen.

**Fix.**

1. 1a-1 result and exact:
   `"0000 0000 0000 0000\n0000 0000 0000 1110"`.
2. Case 7 result and exact:
   `"0000 0000 0000 0000\n0000 1000 0000 0010"`.
3. Case 7 step 5 screen: split the same 32 bits into two lines; do not keep the 32-bit one-liner.
4. Delete the low-16 compromise in §3.4 line 107; the two-line 32-bit result fits the 760×300 mock (two 19-character lines at 30 px).
5. Update `check_calc_data.py` `expected_displays` lines 88 and 94 to the two-line strings, and add a structural assert: for every BIN result, `result.count("\n") == 1` and each line matches `^([01]{4} ){3}[01]{4}$`.
6. Update Task 3 line 343 to assert the two-line strings, and change "exactly once" (see R6).

### R4 (B4) E2(c) still uses the wrong denominator

**Plan:** §4.1 line 163 correctly says `(1×10^7)^2 ÷ (86400×1×10^6) = 1 157.4 days`; §13 line 407 claims the fix.
**Data:** `calc_data.py` line 468: `(1×10^7)^2 ÷ (86400×1×10^7) =`.
**Checker:** line 52 computes `10**14 / 86400 / 10**6 == 1157.407...`, but never reads the `answer_steps` string, so the checker passes while the printed path yields 115.74.

**Fix.** Change data line 468 to `(86400×1×10^6)`; keep `answers` line 469 at `1 157,4 dne`. Add a checker assertion that the E2 `answer_steps` contains `86400×1×10^6` and does not contain `86400×1×10^7`; if possible, evaluate the expression from the string and compare with 1157.407. This is a one-character-class fix but a wrong answer key if missed.

### R5 (B10) Long screen expressions are 6.5 pt, below the 8 pt floor

**Plan:** §7.3 line 260 ("truncate at 26 characters (20 px for longer)"), §9 line 296 ("Minimum 8 pt for any printed label"), §13 line 413.
**Script:** `calc_figures.py` uses `30 if len(expr) <= 26 else 20`; `5-screen.png` shows the 27-character expression at 20 px.

**Evidence.** The screen is 88 mm wide and 760 px, so 20 px = 2.32 mm = 6.57 pt. The 5a expression `(1×10^6)^2 ÷ (86400×1×10^6)` is 27 characters and triggers the 20 px branch (the cutoff is `> 26`). At 6.5 pt it is visibly smaller than the 30 px/9.8 pt body of the other screens and fails the plan's own minimum.

**Fix.** Either:

- raise the long-expression branch to 28 px (9.2 pt) and wrap to two lines (the 300 px height has room: tag 28 + two expression lines 2×30 + result 42 + padding), or
- shorten the expression to `(10^6)^2÷(86400×10^6)` (22 characters) at 30 px.

Add an assert in `calc_figures.py`: every text element's printed size at 88 mm is >= 8 pt (at least 24.5 px at this scale); fail the build otherwise. Do not keep the 20 px branch.

### R6 (test) Task 3 "each `Case.result` exactly once" cannot pass

**Plan:** §10 Task 3 line 343: "Assert the text layer contains each `Case.result` exactly once".

**Evidence.** The final step's `screen` repeats the result in eleven cases: 1a-2 (`1017`), 1a-3 (`3756`), 1a-4 (`0000016B`), 2a (`1.125899907×10^15`), 2c (`3.04140932×10^64`), 3a (`11.57407407`), 3b (`19.93156857`), 4a (`1012`), 4b (`1024`), 6a (`8`), 6b (`2147483648`). The step table and the result callout both contain the string; "exactly once" is unsatisfiable unless the builder deliberately suppresses the step cell or the callout.

**Fix.** Assert each result appears at least once in its example's page range, and count only the result callout (e.g., wrap the callout in a marked block and search within it), or assert `result in text` and `text.count(result) <= 2`. The test must not require a single occurrence in the whole document.

### R7 (new) The 6a "exact path" uses the negative key instead of subtraction

**Plan:** §3.5 line 104: `MENU,1,log,2,SHIFT,),1,6,),minus,1,=`.
**Data/checker:** `calc_data.py` uses `sub`; `GOLDEN` matches `sub`.

**Evidence.** In §3.2, `minus` is the `(−)` key at (143,815) and `sub` is the `−` key at (650,1187). After `)` the `(−)` key inserts a negative sign, not a binary subtraction; the value 3 requires the `−` key. The plan's table is normative ("the data module must use these"), but the data and checker disagree, so the checker passes while the plan's path is wrong.

**Fix.** Change line 104 to `...,),sub,1,=`. Add a checker assertion that `minus` is used only for negative input (1c's `−19`) and `sub` only for subtraction, so the two keys cannot be swapped again.

### R8 (new) Exercise answer displays are wrong (25! and 8-digit HEX)

**Plan:** §3.4 lines 76 and 80; §4.1 line 163.
**Data:** `calc_data.py` line 469 (`1.551121×10^25`), line 482 (`0x0084`), line 399 (`0x0802`).

**Evidence.**

- 25! = 15 511 210 043 330 985 984 000 000 = 1.551121004333...×10^25. The device mantissa has 10 digits (`9.999999999×10^99` in the technical information), so the display is `1.551121004×10^25`, not `1.551121×10^25` (7 digits). A student comparing the guide with the device sees a mismatch.
- E3 3c: plan line 163 says `{2,7} = 132 = 00000084` (8-digit HEX); data line 482 says `0x0084` (4-digit shorthand). Manual p25 shows HEX as 8 digits (`0000022B`), so the answer key is not the device display.
- Case 7 answer line 399 says `2050 = 0x0802 = {1,11}`; the 8-digit display is `00000802`. Plan line 143 also writes `hex 0802`; that is prose shorthand, but the answer key should show the device string.

**Fix.** Set 25! display to `1.551121004×10^25` (or derive it with a 10-significant-digit formatter and assert it); set E3 3c to `{2,7} = 132 = 00000084`; set case 7 to `2050 = 00000802 = {1,11}`. Add these display strings to §3.4 and to the checker so the next revision cannot regress. If the plan wants shorthand in prose, keep the 8-digit string in the answer key and add "(zkráceně 0802)" only as a note.

## Majors

### M1. n log n path does not compute n log n

Plan §4.1 line 141 and data lines 330-339 use only `log(2, 1×10^6)` and call the result 19.93 s. The value is n log₂ n in millions; at 1 µs/op it is 19.93 s only because n = 10^6 and 10^6 µs = 1 s. The step `why` "µs/op × n dá přímo sekundy" is false: there is no multiplication by n. Fix: use `1×10^6 × log(2,1×10^6) × 1×10^-6 =` (19.93) or keep the short path and explain "19.93 × 10^6 µs = 19.93 s" explicitly in the answer and step. Update the golden path if the expression changes.

### M2. B8 page-1 search wording will lose 8 of 32 sections

Plan §8.2 line 283 says "Search from the first content page, not the cover". The guides have no cover: page 1 is content, with the 21 pt title, `Za 60 sekund`, `Co musíš umět`, and the first one or two 13 pt sections. The eight page-1 entries are 1a "Poziční soustava", "Převody"; 1b "Algoritmus, ne program"; 2a "Pole a spojový seznam"; 2b "Co je pole", "Adresní aritmetika"; 3a "Výrok, spojky, formule"; 3b "Co je strom". An implementer who reads "not the cover" as "start at page 2" will drop all eight; the Task 4 outline count (32) would then fail, but only after a confusing debug. Fix: "Start at page 1 (index 0) for every guide; there is no cover. The 21 pt title is below the 13 pt filter; the whitelist excludes the two administrative H2s."

### M3. Glyph conversion is underspecified

Plan §9 line 299 says the builder converts "data labels such as `3F9₁₆`" to `<sub>` markup; Task 5 line 362 gates the final text. But the data carries forbidden codepoints in `Case.answer` (`553₈ = 16B₁₆`), `why` (`SHIFT + x⁻¹ je faktoriál.`), `traps` (`x⁻¹`), and labels (`x²`, `x□`). A converter for labels alone will leave prose failures. Fix: add a `rich(text)` function in the renderer with an explicit mapping (subscripts `₀-₉`, superscripts `⁰-⁹`, `⁻`, `²`, `³`, `¹`, and `□` → `[]` except the literal key name `x□`), apply it to every Paragraph/cell built from data, and add a data-level test that no forbidden codepoint survives rendering. Keep the final-text gate as the backstop.

### M4. §9 PDF 2 page-count sentence is stale

Plan §9 line 301: "PDF 2 = 6 guides + 2-3 TOC/cover pages." That is 8-9 pages; the actual is 35 guide pages + 1 cover + 2-3 TOC = 38-39. §4.2 line 173 and Task 4 are correct. Fix the sentence to "PDF 2 = 35 guide pages + 1 cover + 2-3 TOC = 38-39" so the global constraint does not contradict the task.

### M5. Photo key labels are ~2-3 pt at 75 mm

Plan §4.1 line 151 sets the photo to 75 mm; §7.1 line 246 says one source pixel is ~0.1 mm and "keeps the key labels readable". A 10 px label in the 759 px photo prints at 10/759 × 75 mm = 0.99 mm ≈ 2.8 pt; function-key labels are smaller. The rings are 3.4 mm and visible, but the student cannot read `log`, `ln`, `x²`, `tan` next to the ring, which defeats the locator. The table names the keys, but the photo is supposed to let the student find them. Fix: add a 2× crop inset of the pressed cluster (e.g., 35×45 mm) or print the photo at 100-110 mm; assert the smallest key label is at least 6 pt at final size, or explicitly state that the photo is shape-only and the table is the label source. Do not claim "keeps the key labels readable" at 75 mm.

### M6. A-F map is promised but absent

Plan §10 Task 1 lines 315-316 twice promise "Assert the A-F map is `[minus, dms, inv, sin, cos, tan]`; assert E1 1c is `dms`". `calc_data.py` has no `AF` constant; `check_calc_data.py` has no such assert. The content is correct in the trap and E1 answer, but the promised test does not exist. Fix: add `AF = ("minus","dms","inv","sin","cos","tan")` to data, assert it in the checker, and assert E1's third answer mentions `dms` (or `°' "`); remove the duplicate sentence in Task 1.

### M7. Primary case order disagrees between plan, data and photo

Plan §4.1 line 137 lists family 1 as `14→bin, 3F9→dec, 7254→dec, 101101011→oct/hex`; §6 line 238 says the first case is the primary and is annotated on the photo. Data's first case is 3F9; `1-photo.png` annotates 3F9. The plan's §3.5 numbering (1a-1 = 14, 1a-2 = 3F9) follows the plan order. Fix: either reorder data to 14 first and regenerate `1-photo` (rings on MENU, 3, 1, 4, =, log), or change §4.1/§3.5 to 3F9 first and state that the photo is 3F9. Do not leave three artifacts disagreeing on the primary.

### M8. Step "screen" cells are not device screens

Data case 2 step screens are `11000` and `1101000` (lines 206/218), while the device shows the padded 32-bit two-line result. Case 7 step 5 is a 32-bit one-liner (line 396). The table column is described as "what the screen shows" (plan §4.1 line 152), so these are false. Fix: either render the padded/split strings in the step cells (and shorten the table text), or rename the column to "výsledek" and add a note that the step cell is the mathematical value, not the device layout. The final `result` must still be the exact screen.

### M9. PDF 1 page gate is looser than the global constraint

Plan §9 line 301 says PDF 1 is 14-18 pages; Task 3 line 342 asserts 16-22. The table target is 16. A 22-page build would pass the task but violate §9. Fix: assert 16-18 (or `14 <= pages <= 18`), and keep the table target 16. This is a small change but the gate should match the constraint.

### M10. Task 2 tests are not implemented

Task 2 lines 327-330 promise PNG width/stddev asserts, a ring-inside-keycap assert, a visual inspection, and `OK figures: 8 photos, 8 screens`. `calc_figures.py` has no asserts; its `render_all` does print `OK figures: 8 photos, 8 screens, keycaps in ...` and renders per-key crops. The ring/keycap assert is the one that would have caught R1. Fix: add the asserts (see R1.3), keep the summary line, and add `KEY_BOXES` to data so the assert is possible.

### M11. Checker is weaker than the plan in four places

- `len(TOC_PDF1) >= 14` (line 61) vs plan's 16; use `== 16`.
- `len(step.why) <= 95` (line 79) vs plan's 90; use `<= 90`.
- No assert for `Case.answer` prose, `exact` numeric, or the 25!/0x0084 display strings.
- `expected_displays` covers only 10 of 18 cases; the Calculate results (2^50, 3^40, 50!, 2^40, 5a, 5b, 6a, 6b) are not fixed by the checker. Add them, with exact strings.

Fix these before calling Task 1 done; a checker that passes on wrong data is worse than no checker.

### M12. `render_keymap` contradicts §7.2 and leaves clipped outputs

Plan §7.2 line 254 says "Do not render a separate keycap strip". `calc_figures.py` still defines `render_keymap`, which builds the 8-cell `{code}-keys.png` strips; `render_all` does not call it, so the existing `1-keys.png` through `8-keys.png` are stale outputs. These files are not referenced by the plan or the PDF. Fix: delete the function and the stale outputs, or move them behind `--debug` and state they are not deliverables.

### M13. §13 line 398 claims an assert that does not exist

"68 px badges with 52 px spacing assert" is from the r1 closure table; the figures use rings, not badges, and there is no spacing assert. Fix the closure text to describe the actual ring assert (once added) or drop the line. False closure claims are how B1 survived to r3.

### M14. 1a-4 "final screen" lists two screens

Plan §3.5 line 92 says `00000000553`; then `xbox` → `0000016B`, and the row is labeled "Final screen". Data's `result` is `0000016B`. Fix: make the final screen `0000016B`, put the OCT step in the step table with `00000000553`, and keep the answer `553₈ = 16B₁₆` (with the glyph converter). This avoids an implementer printing the OCT string as the result.

## Minors

- `Case.exact` for 2^50/3^40/50!/2^40 uses thin spaces; if the checker parses it, strip spaces or store a separate `exact_int`.
- `KEY_LABEL` uses `x10ˣ` (U+02E3); it is not in the forbidden scan, but the renderer should confirm DejaVu has the glyph.
- `S⇔D` (U+21D4), `×`, `÷`, `−`, `µ`, `°` are not in the forbidden set; no action, but the final text gate should list the allowed set explicitly.
- The plan's §4.1 line 143 "hex 0802" and data's `0x0802` are shorthand; see R8.
- `Case.value` is absent for 3F9/7254; the range check only covers cases with `value`. Add `value=1017` and `value=3756` if the checker is meant to cover every Base-N case.
- The plan's §3.4 line 56 uses `1410`/`11102` without subscripts in the Markdown; the renderer must format these, and the glyph converter must handle them.
- The photo's ring stroke is 5 px at 1500 = 0.25 mm; at 75 mm it is visible but thin. Consider 6 px after the coordinate fix; not a blocker.
- The screen grid is 1 px at 20 % opacity; at 88 mm it is a subtle texture, fine.

## What is good and should be kept

- The one-data-module design (`calc_data.py` as the single source of truth) is right; the fix is to remove the duplicate dictionaries, not to add another.
- Native reportlab anchors for PDF 1 are the correct simplification; the 4-tuple `TOCEntry` path is supported and avoids a second PyMuPDF pass.
- The 13 pt heading filter is the right mechanism; the page-1 wording is the only remaining risk.
- The six-topic/32-section whitelist and the `front_pages + 35` dynamic offset are sound; keep the stable rebuild loop.
- The manual evidence in `manual-p24.png`/`manual-p25.png` is exactly the right source for the Base-N display rules; the plan should quote it in the data comments.
- The task decomposition (data, figures, PDF 1, PDF 2, QA) is clear; the blockers are local corrections, not architectural.

## Ship criteria for r4

1. R1-R8 closed, with the corrected coordinate table in §3.2 and no second dict in §6.
2. `check_calc_data.py` fails on the current 16-bit strings and on the E2(c) `10^7` path; passes only after the fixes.
3. `1-photo`, `3-photo`, `7-photo`, `8-photo` re-rendered and inspected; no ring touches a printed label.
4. `5-screen` expression at >= 8 pt; all 16 figures pass the min-size assert.
5. PDF 1 builds with 16 TOC entries and native links; PDF 2 builds with 38 or 39 pages, 32 section links, and 6+32 outline entries.
6. Task 3's "exactly once" test replaced with a satisfiable assertion; Task 4's page-1 search starts at index 0.
7. A re-run of the data checker and a fresh PDF 1/PDF 2 build in the same session; report the actual page counts and link counts, not the targets.

With those, the plan can move to implementation. The current revision is close in structure but not yet safe to execute: the wrong coordinates and the two false screen equalities would ship visibly wrong figures, and the E2(c) path would print a wrong answer key.
