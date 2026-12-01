# Plan review A, round 1: TI study guides

Plan: `docs/superpowers/plans/2026-11-29-ti-study-guides.md` (284 lines, 12 sections)
Reviewer: independent, round 1 of 3. Plan not edited. No study content written.
Sources read fully: `work/source-text/1a_cisla_a_num_dat_typy_PRE_READ.txt`, `1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt`, `1a_cisla_a_num_dat_typy__POST_READING.txt`, `1b_*` (PRE + VYUKA), `2a_datove_struktury_VYUKA_BEZ_RESENI.txt`, `2b_pole_a_operace_na_nem_VYUKA_BEZ_RESENI.txt`, `3a_vyrokova_logika_VYUKA_BEZ_RESENI.txt`, `3b_stromy_1.txt`, `3b_stromy_1_VYUKA_BEZ_RESENI.txt`. Skimmed: remaining 1b/2a/2b/3a variants; greps for hash, address arithmetic, bit sets, overflow, precedence. Environment probed by command.

## Verdict

**revise**

The skeleton is the best part and should survive: the required structure matches `study-guide-authoring` section by section, the design system is concrete, and the per-topic contracts that do exist are factually clean (every 1a, 2a, 2b and 3b number I recomputed is right). What blocks it is not the writing plan but the content plan: each topic's contract omits the material the lecturer taught last and is most likely to examine, and the measurement layer contradicts itself, so the plan would ship six well-typeset guides that miss 20-30 % of each source while reporting a reading-time reduction that its own word budget makes arithmetically impossible.

Score 25 / 50.

## Score table

| # | Criterion | Score | One-line evidence |
|---|---|---|---|
| 1 | Goal fit, measurable reading-time reduction | 2 | 8-12 min is unreachable at 750-1,300 words (1,300 w = 6,5 min + figures); 5-page floor forces padding; source word counts inflated 10-26 % |
| 2 | Source coverage and factual accuracy of contracts | 2 | Every stated fact checks out, but 1a has no floating point, 3a has no Quine-McCluskey, 1b has no sort or algorithm formalization, 3b has no height/count formula |
| 3 | Content architecture and exam alignment | 3 | Section order is exactly the skill's; misses the graded "formalizace algoritmu" requirement (`1a…VYUKA:91-115`) and all class-only content |
| 4 | Figure policy and specs | 2 | 17 figures with real messages, but 1b gets 1 figure against a gate requiring 2, 3b runs 5 figures per 1,300 words, and a truth table is specified as a PNG |
| 5 | Build feasibility (reportlab 5.1.2, DejaVu, matplotlib, graphviz) | 4 | Verified present: Python 3.13.2, reportlab 5.1.2, PyMuPDF 1.27.2.2, matplotlib 3.10.8, `C:\Program Files\Graphviz\bin\dot.exe`, `magick.exe`, all DejaVu faces in `C:\Windows\Fonts` |
| 6 | QA measurability and failure modes | 2 | Gates are mechanizable but self-contradictory; reduction target and block-size rule are never actually gated |
| 7 | Czech language and terminology | 3 | Language policy is right; several course terms are replaced by English (`ostrá disjunkce`, `částečný binární sčítač`, `hešovací tabulka`) |
| 8 | Risk handling and scope realism | 2 | Risk table honest but missing the top three risks (mangled formula extraction, missing new material, no time estimate/staging) |
| 9 | Review protocol rigor | 2 | No reviewer ever re-reads the 18 sources, so the protocol cannot find the gaps in this review; round 1 has no scores and no closure definition |
| 10 | Definition of done | 3 | Concrete and checkable except "finish in under 12 minutes", figure legibility, and Czech quality |

## Blocking issues

### B1. 1a omits floating point entirely, and that is a third of the topic

- Severity: **critical**
- Plan section: §7 "1a - Čísla a numerické datové typy" (`docs/superpowers/plans/2026-11-29-ti-study-guides.md:110-122`); figure table `:86-87`
- Evidence: the teaching deck's second half is float storage, not integers. `work/source-text/1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt:659-726` covers semilogaritmický tvar, mantisa/exponent, "základ se neukládá", REAL layout (24 bits mantissa incl. sign, 8 bits exponent), truncation to 23 bits, "23 cifer ≈ 7-8 dekadických cifer" and the resulting imprecision. `work/source-text/1a_cisla_a_num_dat_typy__POST_READING.txt:204-479` adds normalization, mantissa overflow on multiply, division error, `1.000000001 + 1.0`, non-associativity (`x+(y+z) != (x+y)+z`) and the ill-conditioned 2x2 system. `…POST_READING.txt:146-201` also teaches the **aditivní kód** (`[a+8]`, 4-bit and 8-bit) as a third integer scheme. The contract mentions none of these, and 1,100 words / 7 pages cannot absorb them.
- Fix: split 1a into two documents' worth of scope or raise its budget to ~1,600 words and add three contract bullets, each with a worked number: (a) `[1011,01]₂ = 0,101101·2^4` with mantissa/exponent named, (b) 4-byte REAL layout 24+8 and "which parts are not stored", (c) one addition that loses a digit (`12345678 + 0,87654321 = 12345678`) and one non-associativity line. Add aditivní kód as a one-row comparison in the "three ways to store a negative number" table (sign-magnitude / aditivní / dvojkový doplněk), because the post-reading drills it (`…POST_READING.txt:170-201`).

### B2. 3a omits the Quine-McCluskey method, which is the newest taught material

- Severity: **critical**
- Plan section: §7 "3a - Výroková logika" (`:166-179`)
- Evidence: `work/source-text/3a_vyrokova_logika_VYUKA_BEZ_RESENI.txt:484-641` is eight consecutive slides on Quine-McCluskey: principle via distributivity, `x∨¬x = 1`, `x∧1 = x`, three worked minimizations, and the `x'` / 0-1 notation convention. The contract stops at UDNF/UKNF and never mentions minimization. Two more clusters are also missing: UKNF/UDNF built through the boolean-function table (`:146-365`, including the "výsledná formule" columns) and gate networks with drawing and reverse-reading exercises (`:367-402`), plus the half-adder derivation `S = (x∨y)∧¬(x∧y)`, `C = x∧y` (`:417-483`) and the 19-law sheet E1-E19 (`:45-129`).
- Fix: add to the 3a contract: QM in four steps with one worked 2-variable case (from `:524-537`), the `x'`/binary-index notation, "draw the network for a formula" and "read the formula from a network" as two named outcomes, and the exact half-adder equations above. Budget 3a at ~1,500 words or drop the gates figure and keep QM, which is more likely examined.

### B3. 1b omits selection sort and the one skill the course explicitly grades

- Severity: **critical**
- Plan section: §7 "1b - Algoritmy a výpočetní složitost" (`:124-136`)
- Evidence: `work/source-text/1b_algoritmy_a_vypocetni_slozitost_VYUKA_BEZ_RESENI.txt:123-365` is 19 slides of *třídění přímým výběrem*, including the pseudocode exercise at `:176-179`. `:40-121` is Python basics (assignment, if/else, range, arrays) and `:82-122` six algorithm-writing exercises (sum, factorial, minimum, minimum with index, suffix minimum). Most important, the grading rules say the midterm has "minimálně jeden příklad na formalizaci algoritmu" and the final exam "minimálně dva", with partial credit if the algorithm is only described in words (`work/source-text/1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt:91-115`). The 1b contract has no "write the algorithm" outcome at all.
- Fix: add to 1b: one fully formalized selection-sort pattern (loop + `min` index + swap) with its f(n) = n(n-1)/2 → Θ(n²) count; a "how to formalize" rule box (def, parameters, explicit loop bounds, no prose); and one full worked formalization exercise with model answer in the quiz. Raise 1b to ~1,000 words / 6 pages, since 800 words cannot hold this plus O/Ω/Θ.

### B4. The reading-time target is arithmetically unreachable inside the plan's own word budget

- Severity: **major**
- Plan section: §1 metrics table (`:14-24`), §9 hard gates (`:226-233`), §4 headers (`:53-54`)
- Evidence: the skill's formula is 200 wpm + 15 s per figure. A 750-word guide is 3,75 min; 1,300 words with 5 figures is 6,5 + 1,25 = 7,75 min. Nothing in 750-1,300 words reaches 8-12 min, so the printed badge will be either false or padded with filler. Separately, a floor of 5 pages for ≤1,300 words at 9,8 pt with 18 mm margins is ~150 words per page, which invites the exact "false brevity" the skill forbids.
- Fix: restate the target as **4-8 min** (1,000-1,400 words, 1-4 figures), drop the page floor to "3-8 pages", and make `check_guides.py` compute `minutes = words/200 + 0.25*figures`, write it into the badge, and fail if the printed badge differs from the computed value by more than 0,2 min.

### B5. The source word counts in the plan are inflated, and the reduction gate is never checked

- Severity: **major**
- Plan section: §3 source map (`:36-43`), §1 metric ">= 60 %" (`:20`), §9 hard gates (`:226-233`)
- Evidence: counted from the `.txt` files. 1a 1,941/1,373/1,119 = 4,433 (plan says 5,248, +18 %); 1b 1,185/1,054/493 = 2,732 (says 3,220, +18 %); 2a 1,368/1,044/1,495 = 3,907 (says 4,342, +11 %); 2b 1,134/1,125/1,735 = 3,994 (says 4,444, +11 %); 3a 1,704/1,027/749 = 3,480 (says 4,369, +26 %); 3b 1,893/1,621/1,030 = 4,544 (says 5,015, +10 %). Every row is high; total 23,090 actual vs 26,638 claimed. Page counts, by contrast, are all correct. No QA gate compares a guide's words to its source words, so the headline reduction claim is asserted, not measured.
- Fix: regenerate the row of §3 with a one-line command over `work/source-text/*.txt` (strip `===== PAGE` headers first), and add a hard gate: for each topic, `guide_words / source_words <= 0,40` and total `<= 0,30`, printing the per-topic ratio.

### B6. QA gates contradict the figure plan in two places

- Severity: **major**
- Plan section: §9 hard gates (`:230`), §6 figure table (`:88-104`)
- Evidence: the gate says "image count >= 2 per PDF", but §6 gives 1b exactly one figure (1b-1) and 1a exactly two. The gate fails on a correctly built 1b. Second: §6 assigns 3b five figures for a 1,300-word guide, which is one figure per 260 words, against the skill's "at most one figure per 300 words"; 2b is also at 367. Third: 3a-1 is "truth table with true rows highlighted", a table in disguise rendered as matplotlib — the skill says replace it with a real table, and a PNG table is neither searchable nor text-extractable, which the plan lists as a goal (`:24`).
- Fix: make the gate `image count >= 1` and add `figures <= ceil(words/300)`. Convert 3a-1 to a real `Table` flowable with a highlighted row style; keep 3a-2 as a diagram only if it shows the true-row → minterm mapping, otherwise make it a table too. Cut one 3b figure (3b-3 AVL rotation is the weakest: both sources only say "rotace", `work/source-text/3b_stromy_1.txt:199-212`, with no rotation example, so the figure would be invented detail).

### B7. Authoring from the extracted `.txt` is unsafe for exactly the formula-heavy topics

- Severity: **critical**
- Plan section: §3 "Rules for using the three variants" (`:45-49`), §8 step 3 (`:217`), §8 accuracy pass (`:220`)
- Evidence: formula objects in the PDFs extract as character soup. `work/source-text/1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt:157-190` is the polynomial and division algorithm reduced to stray digits and single letters (`1 1 0 1 1 0 2 2 ... n n n n x a a a a`); `work/source-text/3a_vyrokova_logika_VYUKA_BEZ_RESENI.txt:149-241` is the UKNF tables and `:524-572` the QM examples reduced to `x y z` streams; `work/source-text/3b_stromy_1_VYUKA_BEZ_RESENI.txt:40-153` loses the `n = 2^(h+1) - 1` derivation. The plan's accuracy step ("a Python snippet recomputes every displayed number") cannot recover a formula that was never extracted.
- Fix: add an explicit rule — for any slide whose `.txt` shows formula garbage, open the PDF page image and read it there; and add a build-task step that renders the specific source pages (1a VYUKA 13-24 and 30-36, 3a VYUKA 9-16 and 26-33, 1b VYUKA 16-34, 3b VYUKA 4-6) to PNG before authoring those blocks. Note in §3 that the `.txt` is a search aid, not the authority.

### B8. 3b drops the height/count formula and the course's DFS push order

- Severity: **major**
- Plan section: §7 "3b - Stromy I" (`:181-192`)
- Evidence: `work/source-text/3b_stromy_1_VYUKA_BEZ_RESENI.txt:28-153` spends four slides deriving "level h has 2^h nodes", `n = 2^(h+1) - 1`, and `h = log2(n+1) - 1 ≈ log2 n`, then proves it with n = 2^31 → 31 steps vs 2^31 steps (`:568-579`). The contract has none of it. The deck's stack DFS depends on a specific push order — right child first, then left (`:224-233`) — which is what makes the printed order left-first; the contract only says "DFS with recursion/stack". The node record `KLIC/INFO/LEVY/PRAVY/KOREN` (`:494-501`) is also absent, and pre-read exercise `Které uzly navštívíte při hledání 25?` (`:455-467`) is the exam pattern.
- Fix: add three bullets: the node-count/height pair with the 2^31 example; the exact two-step stack algorithm with the "push right first" trap; the node fields and the "search path" trace as the worked example instead of "search for 42", which appears in neither source.

### B9. 2a and 2b drop the implementation and algorithm-writing outcomes the class actually drills

- Severity: **major**
- Plan section: §7 2a (`:138-150`), 2b (`:152-164`)
- Evidence: 2a's deck spends `work/source-text/2a_datove_struktury_VYUKA_BEZ_RESENI.txt:33-121` on the Python class for a list node (`__init__`, `self`, `dalsi`, `None`), `:124-137` on the statement-order trap when inserting at the head ("Záleží na pořadí příkazů"), and `:213-241` on the stack top being the *last* array slot but the *first* list element ("u pole to bylo naopak!!!"). Six numbered examples ask the student to write insert/remove/predecessor code. The plan's 2a contract is a comparison table with no code shape and no statement-order trap. 2b's deck is almost entirely algorithm writing (`work/source-text/2b_pole_a_operace_na_nem_VYUKA_BEZ_RESENI.txt:50-432`): linear search, insert at end/start/k, remove end/start/k, the buggy insert-into-sorted-part exercise with a deliberately wrong slide at `:398-408`, and `def`/parameters at `:413-432`.
- Fix: in 2a add the node class in four lines, the three-statement head-insert order with the wrong order shown, and the "top of stack: array vs list" trap. In 2b add one full insert-at-k loop as the worked pattern, the sorted-part insertion bug as a "najdi chybu" item in the quiz, and the complexity line for each operation.

### B10. The review protocol structurally cannot catch B1-B9

- Severity: **critical** (process)
- Plan section: §10 (`:242-256`)
- Evidence: reviewer A reads the PDFs; reviewer B checks "every item in sections 4-9 and the per-topic contracts". Neither is instructed to read `work/source-text/*.txt` or the source PDFs, so the contract becomes the ground truth and any fact missing from the contract is invisible — precisely the failure mode of this review. Round 1 also has no numeric scores (round 2 does), and "verify each prior issue is closed" defines no evidence standard. Both implementation reviewers are unnamed models, so they can be the same model with correlated blind spots.
- Fix: add "reviewer C (source diff)" to each implementation round: read the three `.txt` variants per topic, list every source slide cluster with no counterpart in the guide, and file it as a finding with the page range. Add per-criterion 1-5 scoring to every plan round, require each closure to cite the plan line that changed, and require the two implementation reviewers to be different models, with reviewer C on the strongest available.

### B11. The plan does not comply with `writing-plans` itself

- Severity: **major**
- Plan section: whole document
- Evidence: `writing-plans` requires a header block with Goal / Architecture / Tech Stack / **Spec** path, a **Global Constraints** section, a **Review Focus** section naming five uncovered failure modes, and per-task blocks with `Files:`, `Interfaces:`, `- [ ]` checkbox steps and a commit per task. The plan has none of these: no spec path, no global constraints, no review focus, no task decomposition (only a seven-line prose "implementation steps" list at `:214-222`), no commits, no interfaces between `build_guides.py` and `check_guides.py`. A fresh implementer cannot start from "step 3: author 1a and 1b".
- Fix: add the header block and Global Constraints (font path, palette, page geometry, word/page limits, "no emoji", "Czech only", "no new dependencies"), a Review Focus of five items (formula-glyph corruption, contract drift, figure legibility at 164 mm, answer-key leakage, Czech term drift), and replace `:214-222` with five tasks (renderer + smoke test, figures, guide authoring per day, checker, review) each with Files/Interfaces/checkboxes/commit.

### B12. Nothing in the plan verifies that the guides' Czech is natural, or that a human can finish one

- Severity: **major**
- Plan section: §9 soft gates (`:235-240`), §12 (`:278-284`)
- Evidence: DoD ends with "The user can open any PDF and finish it in under 12 minutes", which cannot be verified by the implementer. Czech quality is graded only by "reviewer judgement" from a model that may not notice calques ("v podstatě", "je důležité si uvědomit" are named in the skill but not gated).
- Fix: add a pilot gate after 1a and 1b: the user reads one guide and reports actual minutes and any sentence that reads translated; the measured time replaces the estimate for all six. Add to the hard gate a banned-phrase list (`v podstatě`, `v dnešní době`, `je důležité si uvědomit`, `jak již bylo řečeno`, `super`, exclamation marks) and a check that no sentence exceeds 25 words.

## Non-blocking improvements

1. §3 lists "Files (PRE / VYUKA / POST)" but two pre-reads have no suffix (`3a_vyrokova_logika.txt`, `3b_stromy_1.txt`) and one is misspelled (`2b_pole_operace_na_nem_PRE_READ.txt`). Name the exact 18 paths, or the build glob will silently miss a file.
2. `work/baseline/1b-with-skill.md` and `1b-baseline.md` already exist and are a free control: the with-skill draft is ~700 words / "~3 min" / 6 quiz items, and the baseline contains a real arithmetic error (`5n²+3n+7 ≤ 6n²` for n ≥ 1 is false at n = 1) that the skill version fixed to c = 6, n0 = 100. Cite this pair as evidence the method works, and reuse `1b-with-skill.md` as the style reference for the other five.
3. §5 "Every page must have at least 25 % whitespace" is unmeasurable as written. Either drop it or define it as "no page whose text frame is more than 75 % filled", which PyMuPDF can approximate from block bounding boxes.
4. The gate on `■` (`:229`) is arbitrary; a legitimate character would trip it. Check for `\ufffd` and for the replacement of expected diacritics (e.g. `ě` count zero in a Czech guide) instead.
5. §6 has no per-figure geometry beyond 164 × 95 mm. The multi-panel figures (3b-2 "two panels", 3b-4 "three panels") get ~30 mm per panel at 95 mm total, which will clip 9 pt node labels. Specify 2-panel = 164 × 95 with 8 mm gutter, 3-panel = full page width in landscape-style flowable or split into two figures.
6. §8's build command assumes `dot` and `magick` but the plan never checks for them. Add a preflight that asserts the binaries exist and prints their versions; both are present here (`C:\Program Files\Graphviz\bin\dot.exe`, `C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe`).
7. Fonts: register `C:\Windows\Fonts\DejaVuSerif.ttf`, `DejaVuSerif-Bold.ttf`, `DejaVuSans.ttf`, `DejaVuSans-Bold.ttf`, `DejaVuSansMono.ttf` explicitly by absolute path in the builder, and add a smoke test that extracts `Příliš žluťoučký kůň` back out of the PDF.
8. 3a's trap list asserts a precedence chain (`not > and > or > implies > iff`) that appears nowhere in the sources; the deck instead drills full parenthesization and asks students to fix missing brackets (`3a…VYUKA:16-29`). Asserting a precedence order may contradict the course. Replace with "vždy závorkuj; v kurzu se přednost nezkracuje".
9. 3a contract says "every formula has an equivalent UDNF and UKNF" — fine, but the deck's distinctive move is building them through the boolean function with a "výsledná formule" column (`3a…VYUKA:146-241`). Make that the method taught, not the truth-table shortcut alone.
10. 3b claims "inorder of a BST is sorted"; that is true but appears in neither source (the pre-read only promises preorder/inorder/postorder "na fyzické výuce", `3b_stromy_1.txt:330`). Either mark it as an addition or cut it to stay inside "every claim traceable".
11. The plan has no time estimate for itself. Six guides plus 17 figures plus 9 review rounds is a multi-hour job; say so up front and stage it (day 1 first, checkpoint with the user).

## Coverage gaps found in the sources

Listed as "source cluster → status in the contract". Everything below was read in the `.txt`; page numbers are the `===== PAGE n/N =====` markers.

**1a (36 slides + 30 post-reading pages)**
- Floating point: semilogaritmický tvar, mantissa 0,1…, normalization, REAL 24+8 bits, truncation, "7-8 decimal digits" (`1a…VYUKA:659-726`; `1a…POST_READING:204-271`) → **missing**.
- Rounding errors: addition losing the small addend, multiply mantissa overflow, division losing 8 digits, `1.000000001 + 1.0`, non-associativity, ill-conditioned system (`1a…POST_READING:298-479`) → **missing**.
- Aditivní kód, 4-bit and 8-bit, with the `NON(a)+1` rule (`1a…POST_READING:146-201`) → **missing**.
- `div` / `mod` definition and identity `a = b·(a div b) + (a mod b)` (`1a…VYUKA:146-155`) → **missing**, and it is the tool for the repeated-division conversion the contract does include.
- Binary addition practice `[1101]₂+[1011]₂` (`1a…VYUKA:205-209`) → missing.
- Fraction conversion from decimal `[0,28125]₁₀` and `[61,28125]₁₀` (`1a…POST_READING:8-145`; `1a…VYUKA:617-620`) → the contract has "repeated division" only, no fractional method.
- Grouping shortcut binary→octal/hex with `[101101011]₂` and `[3A]₁₆` (`1a…VYUKA:429-444`) → present in principle, no worked number.
- Grading rules and the "algorithms may be written in Python or pseudocode, syntax errors not penalized" note (`1a…VYUKA:91-129`) → missing, and it is the single most exam-relevant line in the deck.

**1b (46 slides)**
- Python basics: assignment, swap, if/else, `range`, arrays (`1b…VYUKA:26-121`) → missing.
- Six algorithm-writing exercises: sum, factorial, minimum, minimum+index, suffix minimum (`1b…VYUKA:82-122`) → missing.
- Selection sort, 19 slides incl. pseudocode task (`1b…VYUKA:123-365`) → **missing**.
- Growth table n = 1..10 for 8 functions and the "1 operation = 1 µs" timing tables (`1b…VYUKA:253-402`) → missing; the 1 µs tables are better teaching material than 1 s/op.
- "How much bigger a problem does a 10× faster computer solve" table (`1b…VYUKA:404-444`) → missing, strong exam item.
- Ordering functions by growth, `log^152 n = O(log n)`, `3^n = O(n!)` (`1b…VYUKA:550-567`) → missing.

**2a (33 slides + 21 post-reading pages)**
- Python node class, `__init__`, `self`, `None`, references (`2a…VYUKA:33-121`) → missing.
- Statement-order trap on head insert (`2a…VYUKA:124-137`) → missing.
- Stack in a static array vs in a list: top index n-1 vs first node, "u pole to bylo naopak" (`2a…VYUKA:213-241`) → missing (the contract says only "stack LIFO").
- Queue via list needs both head and tail reference (`2a…VYUKA:264-279`) → missing.
- Circular queue index arithmetic exercise (`2a…VYUKA:243-261`) → contract has "modulo wrap" but no worked index example.

**2b (32 slides + 21 post-reading pages)**
- Insert/remove at k with the shift loop (`2b…VYUKA:201-387`) → contract states complexity, no pattern.
- Bug-finding exercise: insert into the sorted prefix, wrong slide then right slide (`2b…VYUKA:388-411`) → missing, and it is the best quiz item in the deck.
- `def`, parameters, call, `print(A)` (`2b…VYUKA:413-432`) → missing.

**3a (33 slides)**
- 19 logical laws E1-E19 with Czech names (`3a…VYUKA:45-129`) → only De Morgan present.
- UKNF/UDNF through the boolean-function table with the "výsledná formule" column (`3a…VYUKA:146-365`) → method missing.
- Electronic networks: draw a formula, read a formula from a network, junction-dot convention, evaluate both branches (`3a…VYUKA:367-402`) → missing.
- Half adder: `S = (x∨y)∧¬(x∧y)`, `C = x∧y`, verified by truth table, plus the circuit diagram (`3a…VYUKA:403-483`) → only named.
- Quine-McCluskey: principle, `x'` notation, 0/1 index notation, three minimizations (`3a…VYUKA:484-641`) → **missing entirely**.
- "Ostrá disjunkce" as the course term for XOR (`3a_vyrokova_logika.txt:138`) → contract uses XOR only.

**3b (62 slides + 54 post-reading pages)**
- `n = 2^(h+1) - 1`, `h = log2(n+1) - 1 ≈ log2 n`, with n = 2^31 → 31 vs 2^31 steps (`3b…VYUKA:28-153`, `:568-579`) → **missing**.
- Node record `KLIC/INFO/LEVY/PRAVY/KOREN` and the Python tree dump (`3b…VYUKA:169-191`, `:494-501`) → missing.
- Stack DFS with right-then-left push order (`3b…VYUKA:216-448`) → named only.
- 2-3-4 search routing exercise (keys 20 and 40, search 12/35/47) and "can a 4-node be a leaf" (`3b…VYUKA:585-601`) → missing; the contract defines node shapes but never routes a search.
- Two 2-3-4 insertion exercises with real trees (`3b…VYUKA:605-624`) → no counterpart, though they are the obvious quiz source.
- Load/insertion-order contrast: same keys 5,10,15,20,25, balanced vs degenerate (`3b…VYUKA:549-566`) → contract covers the degenerate case, not the contrast.

**Verified correct in the contracts (not a gap, recorded so round 2 does not re-litigate)**: all 1a conversion results (`[100101]₂=37`, `[7254]₈=3756`, `[3F9]₁₆=1017`, `1011,101=11,625`, `7254,341=3756,439453125`, `3F9,0C=1017,046875`, `-26`, ranges); 1b `2^50` and 35,7 million years, `3n²+2n-5 ≤ 4n²` with c=4/n0=1; 2a `h("Karel")=17`, `h("Petr")=17`, bitset `P={0..14}`, `M={0,1,8,11,12}` (`2a…PRE_READ:179-197`, `:101-102`); 2b `adresa(A[i]) = adresa(A[0]) + i·s`, CPython `0,4,8,16,24,32`, row-major `(i·m+j)·s`, column-major `(j·r+i)·s` (`2b_pole_operace_na_nem_PRE_READ.txt:60-61`, `:98`, `:231`, `:238`); 3b node shapes, split rule, O(log2 n) guarantee, `O(h+1)`, degenerate height n-1, root depth 0.

## What would make me reject round 2

Any one of these, on its own:

1. §7 still has no floating-point block for 1a and no Quine-McCluskey block for 3a. These are the largest teaching blocks of their decks; a guide that omits them fails the exam it claims to prepare for.
2. §7 1b still has no "student can formalize an algorithm in pseudocode" outcome, given that the course awards points for exactly that.
3. The reading-time badge is still 8-12 min alongside a 750-1,300 word budget, or `check_guides.py` still does not compare the printed minutes with the computed ones.
4. §3's word counts are still the old inflated numbers, or the reduction target is still absent from the hard gates.
5. The `image count >= 2` gate survives while 1b has one figure, or 3b keeps five figures at 1,300 words.
6. §10 still has no reviewer who reads the source `.txt`/PDFs, or round 1 still has no numeric scores.
7. The plan still instructs authoring from the `.txt` without a rule for pages whose formulas extract as garbage.
8. The plan is still missing the `writing-plans` header, Global Constraints, Review Focus and per-task structure, so no fresh implementer could start Task 1.
9. Fixes are asserted without evidence: a round-2 claim that a gap is closed must cite the plan line that now contains the fact, and the fact must be checkable against the `.txt` line I named here.

Conversely, these would not block: a different figure count (as long as the density rule holds), a different page floor, a longer plan, splitting a topic into two PDFs if the user allows it, or dropping the aditivní kód if it costs more than one table row.
