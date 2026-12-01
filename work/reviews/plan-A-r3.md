# Plan review A, round 3 (final): TI study guides

Plan: `docs/superpowers/plans/2026-11-29-ti-study-guides.md` (373 lines, revision 3)
Reviewer: independent, round 3 of 3. Plan not edited. No study content written.
Method: read the full plan; audited the §14 closure table line by line against the file and against my r2 review; recomputed every total from the §3 table; re-checked the toolchain on this machine. Claims not present in the file were not accepted.

## Verdict

**revise** — two blockers, both one-edit fixes.

The revision genuinely fixes the r2 set. The budget arithmetic now adds up to the printed totals (I recomputed all six rows, the sums, the three reduction percentages and the source-minute formula), the page floor is gone, the word metric is defined and gated, the image-only pages are named, 2b-2 shows the correct reallocation, the AVL figure is gone, and `0,8539730` is right. §8 is now a real task breakdown with files, steps and verify conditions, which closes the last open r1 item (B11).

But the fix pass introduced a regression: the octal/hex shortcut on line 133 now reads `101101011_2 = 653_8 = 1AB_16`, which is wrong against its own binary (it is 363 = 553₈ = 16B₁₆; 653₈ = 1AB₁₆ = 427). And the per-guide budgets now disagree in three places: §3 says 1,200/1,450 words on 5/6 pages, the §7 headings still say 1,000/1,350 words on 6/7 pages, and §9 enforces "the budget from section 3". An author who follows §7 ships two guides that fail the checker by 16,7 % and 6,9 %.

Neither is a design problem. Both are stale or mistyped numbers in a plan that is otherwise ready to execute.

## Score table

| # | Criterion | Score | Evidence |
|---|---|---|---|
| 1 | Goal fit | 5 | Metrics are stated, computed and gated: 9,000 words, 38 pages, 48,75 min against 24,818 / 455 / 212,3; 64 % / 77 % / 92 % all reproduce; hard cap 10 min with a 70 % reduction gate |
| 2 | Source coverage | 5 | All r1 gaps closed with sourced material; every contract item traces to a page block; mandatory renders named in Tasks 3, 4, 6 and §10 `:320` |
| 3 | Accuracy | 3 | One must-cover line is wrong (`:133`); the rest of the numeric contracts I spot-checked are correct, including the r3 fixes |
| 4 | Architecture / feasibility | 5 | Eight checkbox tasks with Files/Steps/Verify; stack verified on this machine; `dot` on PATH; smoke test before authoring |
| 5 | Figures | 5 | 15 figures + 1 real table, consistent in §3, §6 `:119`, §9 `:293` and Task 2; wrong 2b-2 fixed; unsourced AVL figure removed; truth table is text |
| 6 | QA | 4 | Word metric defined and gated; time gate present; but the gate references budgets that §7 contradicts, and the 85 % page reduction from §1 `:22` is not in §9 |
| 7 | Czech / readability | 4 | Czech-only policy, course terms primary, 150-word block cap; no glossary, "half adder" stays English |
| 8 | Risk | 4 | Risk table covers the real failure modes; one stale row ("budget floors" `:333`); still no wall-clock estimate for the build |
| 9 | Scope | 4 | Six guides over three days, staged tasks, 1a capped; 1a remains the tightest budget |
| 10 | Clarity | 3 | Three sections give three different budgets per guide; stale status line; stale density claim in §14 |

**Total 42 / 50.**

## r2 closure audit

Every r2 item, with the line that closes it and the check I ran. "Closed" means the file contains the fix and the numbers are right.

| r2 issue | Status | Line | Evidence |
|---|---|---|---|
| N1 budget arithmetic | **closed** | `:42-54` | Recomputed: words 1,700+1,200+1,450+1,450+1,550+1,650 = 9,000; pages 7+5+6+6+7+7 = 38; figures 3+2+2+3+2+3 = 15; minutes 9,25+6,5+7,75+8,0+8,25+9,0 = 48,75. PRE 2,040+1,241+1,378+1,150+1,929+1,898 = 9,636. Source minutes 36,6+31,8+28,5+27,0+32,5+55,9 = 212,3. Reductions 63,7 % / 77,0 % / 91,6 % → printed 64/77/92, all correct rounding. Only defect: 3a source minutes 1,929/200 + 57·0,4 = 32,445, printed 32,5 (trivial). |
| N2 5-page floor | **closed** | `:288` | Gate is now "4-8 pages"; §14 `:370` states the removal. Per-guide targets 5-7 sit inside the range. |
| N3 "words" undefined | **closed** | `:32`, `:289` | Defined as rendered-PDF text layer minus running header/footer, including headings, quiz, answers, tahák; gate at `:288` with +5 %. The definition is now usable: quiz and tahák are inside the count, so a ±5 % check compares like with like. |
| N4 image-only items not in workflow | **closed** | `:281` Task 3/4/6, `:320` | Renders named: 1a VYUKA pp30-36 + POST pp6-23 (Task 3), 1b VYUKA pp16-34 (Task 4), 3a VYUKA pp17-33 (Task 6); §10 `:320` repeats them as a reviewer duty. Nothing needed remains unlisted. |
| N5a 2b-2 wrong state | **closed** | `:110` | "length 4/capacity 4 (full) -> append -> length 5/capacity 8" is the correct CPython transition. |
| N5b 3b AVL figure unsourced | **closed** | `:117`, `:119` | AVL is text-only; 3b-3 is the 2-3-4 split; total 15 figures. §9 `:293` "3b has exactly 3" now matches §3 and §6. |
| N5c figure-count conflict | **closed** | `:119`, `:293` | Both say 15 figures / 3 for 3b; the cut rule ("1a-1 or 3a-3") leaves 2 or 1, inside the 1-3 gate. |
| N6 1a multiplication | **closed** | `:143` | Stores `0,8539730E2` with 7 significant digits, and explicitly notes the slide's `0,8539739` as a rounding slip — the correct handling, since a student checking the deck would otherwise think the guide is wrong. |
| N7 writing-plans structure | **closed** | `:238-283` | §8 has Architecture, data flow, stack, file table, and eight tasks with Files / Steps / Verify checkboxes. Header block and per-task commits are still absent, but the plan is now executable, which was the substance of the issue. |

## Arithmetic recomputation (my numbers, not the plan's)

| Guide | Words | Pages | Figs | w/p | Minutes `w/200 + 0,25·f` | Table says |
|---|---|---|---|---|---|---|
| 1a | 1,700 | 7 | 3 | 243 | 8,50 + 0,75 = **9,25** | 9,25 ✓ |
| 1b | 1,200 | 5 | 2 | 240 | 6,00 + 0,50 = **6,50** | 6,5 ✓ |
| 2a | 1,450 | 6 | 2 | 242 | 7,25 + 0,50 = **7,75** | 7,75 ✓ |
| 2b | 1,450 | 6 | 3 | 242 | 7,25 + 0,75 = **8,00** | 8,0 ✓ |
| 3a | 1,550 | 7 | 2 | 221 | 7,75 + 0,50 = **8,25** | 8,25 ✓ |
| 3b | 1,650 | 7 | 3 | 236 | 8,25 + 0,75 = **9,00** | 9,0 ✓ |
| **Total** | **9,000** | **38** | **15** | **237** | **48,75** | 48,75 ✓ |

Reductions: words 1 − 9,000/24,818 = 63,7 % (printed 64 % ✓); time 1 − 48,75/212,3 = 77,0 % (printed 77 % ✓); pages 1 − 38/455 = 91,6 % (printed 92 % ✓). Both gates from §1 `:22` (≥ 70 % time, ≥ 85 % pages) pass with margin. Every guide is under the 10-minute hard cap, and three of six are under 8 minutes.

One structural note: the plan claims a "layout estimate of 260-300 rendered words per page" (`:370`) but every declared page target implies 221-243 words per page. At 260-300, 9,000 words would be 30-35 pages, not 38. The targets are therefore 10-20 % airier than the plan says they are. Not a gate (`:288` only checks 4-8), but the justification sentence is wrong and should be restated as "about 240 words per page including figures and quiz", or the page targets should drop.

## Stale contradictions

Found by scanning for the values the revision changed:

1. `:133` **octal/hex shortcut is wrong.** `101101011_2 = 653_8 = 1AB_16` — the binary is 363, so `553_8` and `16B_16`; `653_8 = 1AB_16 = 427`. The line is self-consistent between octal and hex but inconsistent with the binary it converts. This was correct in revision 2 (`553_8 = 16B_16`) and was mistyped during the r3 edit. Blocking.
2. `:148` 1b heading says **1,000 words, 6 pages**; §3 `:46` says 1,200 words, 5 pages. Blocking (see B2).
3. `:166` 2a heading says **1,350 words, 7 pages**; §3 `:47` says 1,450 words, 6 pages.
4. `:181` 2b heading says **1,350 words, 7 pages**; §3 `:48` says 1,450 words, 6 pages.
5. `:12` still promises "5-9 minutes"; the range is 6,5-9,25 and 1a is 9,25, above the stated ceiling. §1 `:21` (5-10) and §9 `:290` (≤ 10) are the binding numbers; line 12 should say 6,5-9,5.
6. `:369` "each guide is 6.5-9.3 min at 200 words/min plus quiz time" — the formula has no quiz term; quiz answers are already counted in `words` (`:32`). As written the sentence implies a second addend that does not exist.
7. `:333` risk row still cites "budget floors" as a mitigation; the floors were removed in this revision.
8. Header line 4 still reads "Status: revision 2 (after plan review r1)"; the document is revision 3 after r2.
9. `:282` Task 7 lists `work/scripts/verify_numbers.py`, which the §8 file table does not list. Harmless, but the file table should be complete since tasks reference it.
10. `:141` "23 bits ~7-8 decimal digits"; 23 bits is 6,9 decimal digits and the deck says about 7. Cosmetic.

Numbers I checked and found **correct**, so round 4 should not re-litigate them: 1a conversions `100101 = 37`, `7254_8 = 3756`, `3F9 = 1017`, `1101011 = 107`, `3A_16 = 111010`, `10,101 = 2,625`, `3F9,0C = 1017,046875`, `7254,341 = 3756,439453125`; `-26 -> 11100110`; `-19 -> 11101101`; aditivní `-5 -> 0011`, `[1101] -> 5`; truncation 28→23 bits; `12345678 + 0,87654321`; `1234,567 + 0,004321`; `0,8539730E2`; 1b `3n²+2n−5 ≤ 4n²` at n=1 gives 0 ≤ 4; `2^50` and 35,7 M years; n=10⁶ n² = 11,6 days and n log n = 19,9 s; 2a class/`self`/`None`, `P={0..14}`, `M={0,1,8,11,12}`; 2b `adresa = base + i·s` (1012), row-major 1024 / column-major 1028, capacities `0,4,8,16,24,32`; 3a UDNF/UKNF row rules, QM merge `(xy) ∨ (xy') ~ x`, half adder `s = (x∨y)∧¬(x∧y)`, `c = x∧y`.

## Executability

Everything the plan needs is present on this machine:

- Python 3.13.2, reportlab 5.1.2, PyMuPDF 1.27.2.2, matplotlib 3.10.8 — all as stated in the §8 stack table.
- `dot` resolves on PATH (`Get-Command dot` → `C:\Program Files\Graphviz\bin\dot.exe`), version 14.1.3. Task 2's `subprocess.run(["dot", ...])` will work; the plan's "Graphviz dot 12.x" is stale but the CLI used (`-Tpng`, `-Gdpi`) is unchanged.
- DejaVu family installed in `C:\Windows\Fonts`; the absolute-path `TTFont` registration in Task 1 is the right approach.
- `<sub>`/`<super>` in reportlab Paragraph plus the glyph ban at `:292` is a coherent pair: the checker rejects precomposed `²³ⁿ` while the renderer produces raised runs. No conflict.
- Platypus tables with the §5 column budget are feasible for the 3a truth table (9 rows) and the 2b comparison table.
- 220 dpi figure rasterisation at the 164 mm max width is ~1,420 px, above the 150 dpi floor the QA implies.

No blockers here. Two notes: SVG output from graphviz is not needed (PNG is used), and the `-Gdpi` flag must be passed to `dot` rather than matplotlib; both are already in Task 2's wording.

## Blocking issues

### B1. Wrong octal/hex conversion in the 1a must-cover list

- Severity: **critical**
- Section: §7 1a `:133`
- Evidence: `101101011_2 = 653_8 = 1AB_16`. 101101011₂ = 363₁₀ = 553₈ = 16B₁₆. The printed pair 653₈/1AB₁₆ is internally consistent (both 427) but does not correspond to the binary on the same line. This line is a "must cover" fact, so the guide would teach a wrong answer, and the plan's own accuracy gate ("every number traceable to source or arithmetic") cannot catch it because the number is in the contract, not in the source.
- Fix: `101101011_2 = 553_8 = 16B_16`. Add the missing spot-check to Task 7: `verify_numbers.py` should recompute every conversion in §7 from the `_2`/`_8`/`_16` literal, not just compare against the listed values.

### B2. Three sections give three different per-guide budgets

- Severity: **major**
- Section: §3 `:46-48` vs §7 `:148`, `:166`, `:181` vs §9 `:288`
- Evidence: §3 sets 1b = 1,200 words / 5 pages, 2a = 1,450 / 6, 2b = 1,450 / 6. §7 headings set 1b = 1,000 / 6, 2a = 1,350 / 7, 2b = 1,350 / 7. §9 enforces "within its word budget from section 3 (tolerance +5 %)". Tasks 4 and 5 verify against §3. An author reading the contract heading — which is where the content rules live — writes 1,000 and 1,350 words, which are 16,7 % and 6,9 % below the gate, so the build fails after the guide is written. The page numbers disagree too (6/7/7 vs 5/6/6), though both fit the 4-8 gate.
- Fix: make §7 headings authoritative-free by copying the §3 values into them (1,200/5, 1,450/6, 1,450/6), and state in §3 that the table is the single source of truth for budgets so no third copy can drift. Alternatively, drop the numbers from the §7 headings entirely and reference the table.

## Residual risks to watch (even after the two fixes)

1. Density: at 221-243 words per page the guides are airier than the 260-300 claim; if the first build looks padded, cut pages rather than add words, and the 4-8 gate still passes down to 4.
2. 1a is the tightest budget (1,700 words for three codes plus floating point); the plan's mitigation is right, but it is the guide most likely to exceed and need a second trim pass.
3. Line 12's "5-9 minutes" should become 6,5-9,5 in the same edit, or the README will contradict the plan.
4. Reviewer A and B may still be the same model; the protocol no longer guarantees independence of judgement, only independence of evidence.
5. No wall-clock estimate exists for producing 9,000 words of Czech plus 15 figures and four scripts; stage it (1a+1b first, one human read, then the rest) so a bad template is caught after two guides, not six.

## Round-4 (or ship) criteria

Ship when, and only when, all four hold:

1. `:133` reads `553_8 = 16B_16` and no other conversion in §7 was touched by the same edit (spot-check the eight literals listed above).
2. §7 headings and §3 agree on words and pages for all six guides, and §9 still points at the table.
3. `:12` and `:369` state 6,5-9,5 min without a phantom "quiz time" term.
4. `:333` no longer mentions budget floors, and the header status line says revision 3.

The rest of the plan — architecture, contracts, figures, gates, protocol, build — I would ship as is.

## Post-fix verification (same day, after the implementer's edit)

Scope: only the changed lines were re-read and recomputed; no new review round.

| Blocker | Status | Evidence |
|---|---|---|
| B1 octal/hex literal | **closed** | `:133` now reads `101101011_2 = 553_8 = 16B_16`. Recomputed independently: 101101011₂ = 256+64+32+8+2+1 = 363; 553₈ = 5·64 + 5·8 + 3 = 363; 16B₁₆ = 256 + 96 + 11 = 363. All three agree. The neighbour `3A_16 = 111010_2` (= 58) is also correct. `:379` records the fix and the `verify_numbers.py` change (parse the literal, recompute, do not compare against a second hard-coded value). |
| B2 conflicting budgets | **closed** | `:148` 1b = 1,200 words / 5 pages; `:166` 2a = 1,450 / 6; `:181` 2b = 1,450 / 6. These now match §3 `:45-47` and Tasks 4-5 (`:279-280`). `1a` `:125`, `3a` `:196`, `3b` `:215` were already aligned. Grep for the old values (`1,000 words`, `1,350 words`) returns nothing. |
| Stale wording | **closed** | `:4` "revision 3 (after plan reviews r1-r3)"; `:12` "6.5-9.3 minutes"; `:369` no longer adds a phantom quiz term; grep for "budget floors" returns nothing; §15 documents all three. |

Residual (non-blocking, unchanged): `:370` still justifies the page targets with a 260-300 words-per-page estimate, while the declared targets imply 221-243. Read as text-only density plus figure pages (15 figures ≈ 4 pages), the two are reconcilable, so this stays a wording nit, not a gate failure — page targets are "expected values" and the hard range is 4-8 (`:54`).

Spot-checks of unchanged values after the edit: §3 table and totals unchanged (9,000 / 38 / 15 / 48.75); `:54` reductions 64 / 77 / 92 % still reproduce; `:21` 5-10 min band still contains every guide.

**Final verdict: ship. Final score: 45/50** (accuracy 5, clarity 4; all other scores as in the table above). No blocker remains.
