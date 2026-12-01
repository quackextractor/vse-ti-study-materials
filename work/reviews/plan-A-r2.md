# Plan review A, round 2: TI study guides

Plan: `docs/superpowers/plans/2026-11-29-ti-study-guides.md` (337 lines, revision 2)
Reviewer: independent, round 2 of 3. Plan not edited. No study content written.
Method: re-read the whole plan; re-verified the five r1 blockers against the sources; rendered source PDF pages with PyMuPDF and read them as images where the `.txt` is empty or scrambled (`%TEMP%\opencode\r2src\*.png`); recounted every word and recomputed every budget line.

## Verdict

**revise**

The revision is a real one, not a cosmetic one. All three content blockers are fixed with correct material: 1a now teaches the offset code and floating point with the deck's own examples, 1b's selection-sort contract matches the lecturer's hint verbatim (verified on the rendered slide), 3a's Quine-McCluskey matches the deck's `-` notation, and 3b has the height/count formulas. The review protocol now has a reviewer who re-reads the sources, which is what was structurally missing.

What is still wrong is the arithmetic and the measurement layer, plus three content details. The plan's headline claim ("72 % fewer words") is false by its own numbers (it is 32 %), the 5-page floor survived in the QA gate after the closure table said it was removed, the word metric is undefined at a tolerance where it matters, and the newest contract items (selection sort, gates, Quine-McCluskey) are exactly the slides with no extractable text, which the "render the page" rule does not list. None of these need a rethink; all need a red pen before Task 1 starts.

Score 35 / 50.

## Score table

| # | Criterion | Score | Evidence |
|---|---|---|---|
| 1 | Goal fit, measurable reading-time reduction | 3 | 5-9 min is now reachable via a stated formula, but the reduction is miscomputed (32 %, not 72 %), PRE counts are 15-25 % high, and 3b's time and the total are wrong |
| 2 | Source coverage and factual accuracy | 4 | All three content blockers are closed with correct material; one must-cover number is wrong (`0,8539739 E2`) and two 3a items are not in the deck |
| 3 | Content architecture and exam alignment | 4 | Formalization, QM, floats, sorting now covered; AVL rotations and full adder/ALU teach beyond the deck |
| 4 | Figure policy and figure specs | 3 | Contradictions fixed (1b 2, 3a table real), but the count is 16 not 15, one figure encodes a false mechanism, one is unsourced, and one gate forbids cutting |
| 5 | Build feasibility | 4 | reportlab 5.1.2, PyMuPDF, matplotlib, graphviz, DejaVu all verified; gate shapes are drawable (deck uses ANSI triangle/shield/D-shape); 3-panel graphviz at 90 mm is tight |
| 6 | QA measurability | 3 | Good gates, but "words" is undefined, the reduction gate is missing from §9, and the page gate contradicts "no padding" |
| 7 | Czech language and terminology | 4 | Course terms now primary (aditivní kód, semilogaritmický tvar, dvojkový doplněk, minterm); "half adder"/"full adder" stay English; no glossary |
| 8 | Risk handling and scope realism | 3 | Formula-soup risk now listed; image-only slides, the budget arithmetic itself, and the absence of any time estimate are not |
| 9 | Review protocol rigor | 4 | Reviewer B re-reads all 18 sources and rendered pages, scores, and uses a closure rule; A and B may still be the same model, r3 has no rubric |
| 10 | Definition of done | 3 | "Under 10 minutes" is still a user test with no pilot gate; no figure-legibility acceptance; no Czech read-through |

## r1 issue closure table

| r1 | Status | Evidence |
|---|---|---|
| B1 1a floating point + aditivní kód | **closed** (one residual) | Plan `:138-143`. Offset code verified against `1a…POST_READING:146-201`: all 16 pairs, `-5 -> 0011`, `[1101] -> 5`, 8-bit `-128 -> 0000 0000`, `NON(a)+0001`. Semilog `:204-230` and REAL `:232-250` verified. The 28→23-bit truncation example is verbatim `1a…VYUKA:720-722` and the plan's bit strings are correct. Residual: non-associativity (`x+(y+z) != (x+y)+z`, `1.000000001` prints as `1.0`, the ill-conditioned 2×2 system, `1a…POST_READING:443-479`) is still absent. |
| B2 3a QM + gates | **closed** | Plan `:209-210`. Rendered `3a…VYUKA` p31 confirms the deck's notation `(xy) ∨ (xy') ~ x` and `(11) ∨ (10) ~ (1-)`, i.e. exactly the merge-and-dash rule the plan states. Rendered p25 confirms the half adder `s = (x∨y)∧¬(x∧y)`, `c = x∧y`, which is what plan `:209` says in XOR/AND form. Rendered p18 confirms ANSI gate symbols, so matplotlib is the right tool. Residual: "prime implicants / choose a cover (essential first)" is not taught in the deck. |
| B3 1b selection sort + formalization | **closed** | Plan `:151-153`. Rendered `1b…VYUKA` p33 shows the lecturer's own hint: `pro k=0 až n-2 opakuj: najdi minimum a jeho index v nesetříděné části pole; prohoď nalezené minimum s prvním prvkem`. Plan `:153` states the same loop with `n(n-1)/2` comparisons. Formalization rules now in `:151`, matching `1a…VYUKA:91-115`. |
| B4 reading-time math, page floor | **partially open** | The formula is right and 5 of 6 rows check out (1a 9.25, 1b 5.5, 2a 7.25, 2b 7.25, 3a 7.75). 3b is printed as 8.3 but `1550/200 + 4*0.25 = 8.75`; the total is printed as 45.7 while the rounded rows sum to 45.5 and the correct sum is 45.75. The page floor was not removed: §13 claims "page floor removed" while §9 hard gate `:263` still requires "5-8 pages". |
| B5 source counts, reduction gated | **partially open** | Counts were recounted but still run 15-25 % above a whitespace recount of the same files: 1a 2,609 vs 2,080; 1b 1,639 vs 1,266; 2a 1,839 vs 1,413; 2b 1,578 vs 1,182; 3a 2,139 vs 1,969; 3b 2,508 vs 1,955; total 12,312 vs 9,865. The reduction target is still absent from §9. |
| B6 figure contradictions | **closed** (residual) | ">= 2 images" gate removed; 1b has 2; 3a-1 is a real table; 3b has 4. Residual: the figure total says 15 at `:118` while the column sums to 16. |
| B7 formula extraction unsafe | **partially open** | The rule is now stated (`:59`, `:294`) and implemented in step 3. But the page list is incomplete; see N4. |
| B8 3b formulas/DFS/node fields | **closed** | Plan `:219` (`n = 2^(h+1)-1`, `h = log2(n+1)-1`, `2^k` per level, `2^h` leaves), `:221` (push right then left for preorder), `:220` (klic/info/levy/pravy/koren), `:224` (split rule). Complexity `O(h+1)`, balanced `O(log2 n)`, degenerate `n-1` all present. Residual: the 2-3-4 search trace is still absent. |
| B9 2a/2b implementation outcomes | **partially open** | 2a now has the class, `self`, `None`, references and the head-insert order trap `:170`; 2b has insert-at-k, the sorted-prefix insert and the shift-order trap `:186-187`. Still missing: the "array top is the last slot, list top is the first node" divergence, and the deck's bug-finding exercise as a quiz item. |
| B10 review protocol cannot catch slop | **closed** | `:292` makes reviewer B re-read all 18 sources; `:294` requires rendering formula pages; `:293` requires page cites, quotes, numeric scores and closed/open status; `:288` is an explicit closure rule. |
| B11 writing-plans compliance | **open** | No header block with Spec path, no Global Constraints, no Review Focus, no per-task `Files:`/`Interfaces:`/checkbox/commit blocks; §8 is still eight prose steps (`:250-258`). |
| B12 Czech naturalness, real reading time | **partially open** | Reading time is computed rather than asserted, which is progress, but no pilot read and no Czech read-through gate before shipping six PDFs; DoD `:327` still defers the only human test to the end. |

## New blocking issues

### N1. The budget table's headline claim is wrong by a factor of two

- Severity: **critical**
- Section: §1 `:22`, §3 `:48-52`
- Evidence: 8,400 guide words against 12,312 PRE words is 68 % retained, i.e. **32 % fewer**, not "72 % fewer" (`:52`). The 72 % appears to be the retention ratio inverted. The 65 % word gate (`:22`) is only met against the all-18-file total (24,818 → 66,2 % retained-as-reduction), and under the ±5 % word tolerance the total can reach 8,820 words, which gives 64,5 % and fails the plan's own gate. The same paragraph says "72 % fewer words, 80 % less reading time, 90 % fewer pages": the last two are right (45,75/226 = 79,8 %; 44/455 = 90,3 %), which makes the word figure look computed when it is not.
- Fix: state the comparator explicitly (all 18 files, 24,818 words), compute `reduction = 1 - guide_total/source_total`, print 66 %, and set the gate to 62 % so the ±5 % tolerance cannot flip it. If the comparator is PRE only, the honest number is 15 % and the "much shorter than the article" framing has to go.

### N2. The page floor is still gated, and three guides cannot fill their declared pages

- Severity: **major**
- Section: §3 `:42-47`, §9 `:263`, §13 `:335`
- Evidence: §13 says the floor was removed; §9 requires 5-8 pages. At 9,8/14,2 pt with 174 mm measure and 262 mm text height, a normally filled page holds roughly 600-750 words, so: 1b 1,000 words / 6 pages = 167 words per page; 3a 1,450 / 8 = 181; 3b 1,550 / 8 = 194. Even allowing a third of a page per figure and a page for quiz plus tahák, 1b lands at ~4 pages and 3a at ~5,5 — two to three pages short. A good, dense 1b guide of 4 pages would **fail** the gate, and the only way to pass is the padding the plan forbids at `:19`.
- Fix: gate "3-8 pages" and set per-guide page targets from content (1b 4-5, 3a 6, 3b 7), or replace pages with a density rule (words per page >= 150) and drop the minimum. Keep "no padding" as the primary rule; the floor contradicts it.

### N3. "Words" is undefined, and the reduction gate is not in §9

- Severity: **major**
- Section: §1 `:22`, §9 `:263`, §8 `:246`
- Evidence: frontmatter carries `words` (checked) but §9 does not say what is counted. A 1,700-word 1a PDF contains about 16 header/footer lines (~95 words), 3 captions (~55), 5-7 quiz answers (~120) and a tahák (~80): roughly 350 words, 20 % of the budget, against a ±5 % tolerance. Either the checker counts extracted text and fails a correctly written guide, or it compares the author's own declaration with itself and checks nothing. Separately, the >= 65 % reduction target from §1 has no counterpart in the hard gates, so nothing stops six guides totalling 9,500 words from shipping.
- Fix: define `words` = body words from the markdown minus frontmatter, headers, footers, captions and quiz answers; have the checker compute it from extraction and compare page-for-page; add a hard gate `1 - sum(words)/24818 >= 0,62` and print the ratio.

### N4. The newly added content lives on slides with no extractable text

- Severity: **major**
- Section: §3 `:59`, §8 step 3 `:253`, §10 `:294`
- Evidence: `1b…VYUKA:123-177` is 19 consecutive slides whose entire extracted text is the title "Třídění přímým výběrem" — the pseudocode and the array diagrams are images. `3a…VYUKA:480-483` (the adder schematic page) extracts only the caption; the gate slides `:367-402` and the QM block `:484-641` extract as single symbols and stray digits. So the three items just added to close B2 and B3 are exactly the three the `.txt` cannot support. §8 step 3 lists only semilog/REAL (1a pp30-36, POST pp6-23); §10 lists only 1a REAL, 3a UKNF, 3b split. Nothing tells the author to render 1b pp16-34, 3a pp17-25 or 3a pp26-33, which is where the newly required facts are.
- Fix: add a "render before authoring" list by page range: 1b VYUKA 16-34; 3a VYUKA 17-25 and 26-33; 1a VYUKA 13-24, 30-36 and POST 6-23; 3b VYUKA 4-6, 12-16, 50-62. Make step 3 check them off, and add a rule: any slide whose `.txt` body is shorter than its title is an image-only slide and must be read as an image.

### N5. Two figures encode wrong or unsupported content, and one gate forbids fixing them

- Severity: **major**
- Section: §6 `:108`, `:115`, `:118`, §9 `:267`
- Evidence: (a) 2b-2 is specified as "length 3/capacity 4 -> append -> length 4/capacity 8". Appending to a 3-of-4 array fills the last slot: the result is 4/4. Reallocation to 8 happens on the *next* append (4/4 -> 5/8), which is the very mechanism the figure exists to teach. As drawn, the figure contradicts its own message. (b) 3b-3 "AVL rotation, before/after" has no source: the pre-read says only "strom se pomocí rotací přeuspořádá" (`3b_stromy_1.txt:202`) and the post-reading shows only the balance definition (`3b…POST_READING:95-129`); no rotation example, no keys, no direction. The figure would invent keys and a case, which the plan's own traceability rule forbids. (c) `:118` allows cutting the lowest-value figure to fit 8 pages, while `:267` hard-requires 3b to have exactly 4.
- Fix: 2b-2 becomes "4/4 -> append -> 5/8". Drop 3b-3 or replace it with the balanced-vs-degenerate two-panel already at 3b-2 (making 3b 3 figures), and change the gate to "3b has 3-4 figures". Delete the cut rule from `:118` or make the gate a range.

### N6. One must-cover number is arithmetically wrong, and the accuracy gate would not catch it

- Severity: **major**
- Section: §7 1a `:142`, §1 `:24`
- Evidence: the plan says the product is stored as `0,8539739 E2` with 7 digits. The product is `0,8539729843352 E2`; with a 7-digit mantissa the stored value is `0,8539730` (rounded) or `0,8539729` (truncated). `0,8539739` is neither and is off in the sixth digit. The source slide itself prints `0,8539739 E2` (`1a…POST_READING:395`), so this is a lecturer typo that the contract copied. It matters because the plan's stated rule is "every number recomputed; zero known factual errors", and because the division example on the same slide family truncates (`0,2760735`, `:439`), so a student following the guide would produce a third answer.
- Fix: write `0,8539730 E2` (rounding) or `0,8539729 E2` (truncation), pick one convention for the whole guide, state it once, and add a footnote that the deck prints `0,8539739` — otherwise an accurate student will think they are wrong. Also fix "~1/8 reserve" at `:185`, which does not match the capacities the same line lists (16 -> 24 is +50 %).

### N7. The plan still does not comply with `writing-plans`

- Severity: **major**
- Section: whole document, §8 `:250-258`
- Evidence: unchanged from r1. No header block (Spec path), no Global Constraints, no Review Focus, no per-task `Files:`/`Interfaces:`/checkbox steps/commits. A fresh implementer still cannot start "Task 1" from §8; the interface between `make_figures.py`, `build_guides.py` and `check_guides.py` is unspecified, and there is no commit per task, so a bad guide cannot be rolled back.
- Fix: as r1: header block, Global Constraints (fonts, palette, margins, budgets, no emoji, Czech only, no new dependencies), Review Focus with five named failure modes (image-only slides, contract drift, figure density, answer leakage, term drift), and five tasks with Files/Interfaces/checkboxes/commit.

## Non-blocking improvements

1. 1a residual: add non-associativity in two lines (`x=1, y=1E10, z=-1E10` → 1 vs 0) and the `1.000000001` print result (`1a…POST_READING:443-455`). Both are one-line quiz items and both are in the deck.
2. 1a's 9,25 min at 1,700 words sits above the "5-9 min" band at `:12`. Widen to 5-10 or cap 1a at 1,640 words.
3. 2a: restore the "array top is slot n-1, list top is the first node" line — the deck flags it with three exclamation marks (`2a…VYUKA:213-241`) and it is a classic exam trap.
4. 2b: the deck's deliberately wrong sorted-prefix insertslide is a ready-made "najdi chybu" quiz item; the plan only has the corrected rule.
5. 3a: "prime implicants / essential implicants / cover" is standard QM but not in the deck; keep it out of the exam-facing contract and put it in a margin note, or the guide teaches a method the test does not ask for.
6. 3a: the precedence chain `not > and > or > implies > iff` appears in no source (grep finds only "negace před závorkou"). It is true, but the deck teaches full parenthesization; mark it as "konvence, v kurzu se závorkuje" rather than a rule to rely on.
7. 3a: "full adder, ALU, multiplexers, decoders, comparators" (`:209`) is not in the deck beyond the half adder. Cut to one clause or it becomes scope the guide must explain and cannot.
8. 3b: "inorder of a BST is sorted" is true but is in neither source; mark it as an addition or drop it. The 2-3-4 search trace (keys 20/40, search 12/35/47, `3b…VYUKA:585-601`) is still the better worked example than a generic "search".
9. 1b: the deck's own check `f(n) = 5n²+3n+2 → Θ(?)` and "is it also O(n³)?" (`1b…VYUKA:453-461`) is a better quiz item than a synthetic one.
10. Add a short Czech term glossary (aditivní kód, dvojkový doplněk, částečný/binární sčítač, minterm, hešovací tabulka) so six guides written on three days do not drift.
11. §6: `figures replace 250 words` is unverifiable and is correctly listed as soft; keep it soft, do not promote it to a gate.
12. §9 `:266`: banning `■` is arbitrary; check `\ufffd` and a diacritics sanity pattern (e.g. a guide with zero `ě`/`ř` is broken) instead.

## Residual risks

- The 24 s/slide estimate is an assumption, not a measurement; the "80 % less time" claim is exactly as good as it. One pilot read after 1a fixes this cheaply.
- 8,400 words of Czech, 16 figures and four scripts is a multi-hour job with no time estimate and no staging. Ship 1a+1b, get one human read, then continue.
- 1a at 1,700 words for integers + three codes + floats is tight; the risk is a 2,000-word guide that breaks its own budget. The plan's mitigation (explain the pattern, one worked operation each) is the right one but has no page-level check.
- Reviewer A and B may be the same model; a shared blind spot would survive all three rounds. Use different models, and have B work from the source `.txt` first and the contract second, so the contract cannot anchor it.
- The 5-page floor, left in place, will produce exactly the airy guides the skill warns about, and reviewers are likely to call that "readable" rather than "padded".

## Round-3 acceptance criteria

The plan ships only if all of these hold:

1. §1/§3 state the comparator and the reduction arithmetic reproduces from the printed numbers, and the >= 62 % (or whatever is stated) gate is in §9 and passes at +5 % word tolerance.
2. §9 no longer imposes a 5-page floor, and the declared page counts are consistent with the declared word counts at a stated words-per-page density.
3. "Words" is defined precisely for the checker (what is in, what is out), and the badge's minutes are recomputed from that number.
4. §3/§8/§10 name every source page block that must be rendered before authoring, including 1b VYUKA 16-34 and 3a VYUKA 17-25 and 26-33.
5. Figure count is consistent in all three places (column, `:118`, §9), 2b-2 states 4/4 -> 5/8, and 3b has either 3 figures or a sourced rotation.
6. `0,8539739` is replaced by the correct stored value with one stated rounding convention, and the `~1/8` claim matches the capacities listed.
7. The `writing-plans` structure exists: header with Spec path, Global Constraints, Review Focus, per-task Files/Interfaces/checkboxes/commit.
8. Every r1 issue is listed closed with a plan line reference, and no new blocker is introduced by the fixes.

If any of 1-4 is still open in round 3, ship is not justified.
