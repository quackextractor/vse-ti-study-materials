# Final tests rewrite implementation plan

Date: 2026-12-15. Repo: `C:\Projects\VŠE\TI`. Revised after independent plan review (B1-B3, M1-M4 resolved).

**Goal:** Rewrite both final tests (`15-finalni-test` all 12 topics and `16-finalni-test-dny1-5`) from the model of the mock midterm, with independent subquestions, closed questions, an existing-code analysis task, an own-algorithm task, a concrete set-defined graph, generous drawing boxes, neutral wording, and official 60-point / 60-minute parameters.

**Architecture:** Keep `work/scripts/build_test.py` untouched as the source of fonts/styles/helpers/canvas and the mock PDF visual model. Add one shared helper module `work/scripts/final_test_common.py` for final-test header, compact multiple-choice item layout, ruled answer lines, drawing boxes, and test/key rendering. Each final test script owns its question and answer data as a single source, renders both the test PDF and the answer-key PDF from that data, and asserts its point total is 60. Add `work/scripts/check_final_tests.py` that recomputes numeric answers, parses rendered PDFs, and checks structure, geometry, topic coverage, wording, and answer-key completeness.

**Tech stack:** Python 3, ReportLab, PyMuPDF (`fitz`) for inspection/rendering.

**Instruction source:** `AGENT-INSTRUCTIONS-FINAL-TESTS-REWRITE.md` (user message 2026-12-15, m01553). Official exam rules: `moodle/info-testy.txt` (final: max 60 points, 60 minutes, open and closed questions, at least one algorithm formalization; syntax errors in code are not penalized; verbal-only algorithm earns only partial credit).

**Reference model:** `work/scripts/build_test.py`, `work/out/10-zkusebni-test.pdf`, `work/out/10-zkusebni-test-reseni.pdf` (5 tasks, 40 points, 45 minutes; task types: short answers, calculations, analyze given program, write own algorithm, logic/BST with a 100 mm drawing box).

## Global constraints

- Czech; formal student-facing test voice ("Pište", "Určete", "Rozhodněte") matching the mock test. Typography: use the same en dash / arrow style as the mock test; do not introduce em dashes. No emoji. Keep Czech diacritics via existing DejaVu fonts.
- Both tests: **60 points, 60 minutes, 7 tasks**, closed book. Header follows the mock style: title line (`Závěrečný test` for test 15, `Závěrečný test – dny 1–5` for test 16), meta line with `Čas: 60 minut`, `Maximum: 60 bodů`, `Počet úloh: 7`, `Pomůcky: propiska, kalkulačka (ne mobil)`, name/group line, then instruction paragraph.
- Instructions tell students: write calculations with procedure, algorithms in Python or another language or pseudocode, syntax errors are not penalized, verbal-only algorithm earns only partial credit.
- Every subquestion independent: never "z části a)", "z výsledné haldy", "pomocí kódu z předchozí úlohy", no decoding using codes from another subquestion, no second operation applied to first answer. For each task, a student may solve any subquestion without solving another.
- Each test includes:
  - closed questions task (Task 1: 8 single-answer multiple-choice items, 1 point each, 4 options A-D; varied correct letter positions across the 8 items, no correct-letter position used more than 3 times; plausible distractors; no "všechny/některé z výše uvedených" or "žádná z možností" options);
  - analyze-an-existing-program task (Task 3) with neutral function/variable names that do not reveal purpose (no `najdi_spoj`, no `sift_down`, no `nej`);
  - own-algorithm task (Task 4) with examples, complexity question, huge answer box 185-195 mm high;
  - concrete graph task (Task 6): explicit `V = {...}` and `E = {...}` weighted edge set, undirected, plus printed edge table, solvable from the printed page;
  - drawing tasks get dedicated large boxes: BST box 100 mm high; Huffman tree box 100 mm high plus a ruled code/cost answer table; no drawing box split across pages and prompt + box on same page;
  - answer key separate PDF for each test, with explicit point allocation for every subquestion/sub-step, exact results, accepted variants.
- Wording neutral: ask what/derive/determine/explain; never reveal expected answer or method in the prompt. Analysis task prompt must not state the hidden precondition (e.g. do not call the input lists sorted in the question; ask which property correctness requires). Do not present new worked examples identical to guide examples.
- Explicit conventions printed in prompts: binary search uses `(l+r)//2` (lower middle); arrays/matrices 0-based; tree height = number of edges on longest root-to-leaf path; DFS = recursive, neighbors alphabetical, order of first visit; BFS neighbors alphabetical; weights ignored by BFS/DFS.
- Keep exact output filenames:
  - `work/out/15-finalni-test.pdf`, `work/out/15-finalni-test-reseni.pdf`
  - `work/out/16-finalni-test-dny1-5.pdf`, `work/out/16-finalni-test-dny1-5-reseni.pdf`
- Keep build entry points: `python work/scripts/build_final_test.py`, `python work/scripts/build_final_test_1_5.py`, plus `python work/scripts/check_final_tests.py`.
- Update `README.md` lines describing the two finals to 7 tasks, 60 points, 60 minutes; keep build command list accurate.
- No pop-ups/GUI; run headless only. Scratch renders under `%TEMP%\opencode`, no leftovers in repo.

## File map

- Modify: `work/scripts/build_test.py` — avoid modifying; mock output must stay identical. Import/reuse its styles, constants, and helpers.
- Create: `work/scripts/final_test_common.py` — final header builder, `mc_item` (question + 4 options in two-column A/B, C/D layout, compact), `lines`, `drawing_box`, `render_doc`, test/key paragraph and rubric helpers. Imports shared fonts/styles/canvas from `build_test`.
- Rewrite: `work/scripts/build_final_test.py` — comprehensive test (12 topics) + key.
- Rewrite: `work/scripts/build_final_test_1_5.py` — days 1-5 variation + key.
- Create: `work/scripts/check_final_tests.py` — automated math/content/geometry/gate checks described below.
- Modify: `README.md`.
- Already written: `AGENT-INSTRUCTIONS-FINAL-TESTS-REWRITE.md`.

## Topic coverage map

- Test 15 covers all 12 topics: 1a (T1a, T2a,T2b), 1b (T1b, T4), 2a (T1c), 2b (T1d, T2d), 3a (T1e, T5a), 3b (T1f, T5b, T5c), 4a (T7a), 4b (T7b), 5a (T6, T5c), 5b (T7c), 6a (T1g, T7d), 6b (T1h, T7e).
- Test 16 covers days 1-5 only (no 6a/6b): 1a (T1a, T2a,T2b), 1b (T1b, T2c, T4), 2a (T1c, T7d), 2b (T2d), 3a (T1d, T5a), 3b (T1e, T5b, T5c), 4a (T1f, T7a), 4b (T7b), 5a (T1g, T6), 5b (T1h, T7c).
- Each item in the builders carries a `topic` tag; checker enforces the map above.

## Blueprint: Test 15 (all 12 topics)

Header: title `Závěrečný test`, 60 minut, maximum 60 bodů, počet úloh 7, pomůcky propiska, kalkulačka (ne mobil).

Point split: T1 8 + T2 8 + T3 8 + T4 10 + T5 8 + T6 8 + T7 10 = 60.

### Task 1 — Uzavřené otázky (8 b, 8 × 1 b)

Single correct option, 4 options, varied correct letters. All prompts neutral, no answer leak:
a) 1a: Which value is outside the range of 8-bit two's complement? Correct: 128 (others −128, −1, 0).
b) 1b: Which statement defines `f = O(g)`? Correct: exist c>0,n0 with f(n) ≤ c·g(n) for all n ≥ n0.
c) 2a: Which structure has average O(1) membership lookup by key? Hash table (distractors linked list, unsorted array, stack).
d) 2b: Matrix `A` of `int` (4 B), row-major, 4 columns, 0-based; base address 1000; address of `A[2][1]`: 1036 (distractors 1024, 1032, 1040).
e) 3a: Which formula is a tautology? `x1 ∨ ¬x1` (distractors `x1 ∧ ¬x1`, `x1 ⇒ x2`, `x1 ∧ x2`).
f) 3b: Which BST traversal prints keys in ascending order? Inorder.
g) 6a: Total time complexity of Aho-Corasick construction and search, where n = text length, l = total pattern length, z = number of reported matches: O(n + l + z).
h) 6b: Which problem is NP-complete? SAT (distractors max of array, binary search, heap sort).

### Task 2 — Krátké výpočty (8 b, 4 × 2 b)

Each item: prompt + minimum 3 ruled answer lines. Independent.
a) Convert `3E9_16` to decimal; show steps. Answer 1001 (`3·256 + 14·16 + 9`). Rubric: 1 method/expansion, 1 result.
b) Write −29 in 8-bit two's complement; show steps and verify representability. Answer 29=`0001 1101`; invert `1110 0010`; +1 `1110 0011` = `E3_16`; −128 ≤ −29 ≤ 127. Rubric: 1 procedure/representation, 1 result + verification.
c) Binary search for 37 in sorted array `[2, 5, 9, 14, 21, 28, 37, 45, 52]`, indices 0-based, mid = `(l+r)//2`; list compared mid values and count comparisons. Answer mid index 4 (21), then index 6 (37); 2 comparisons. Rubric: 1 mids, 1 count/result.
d) `int` array (4 B) starts at 4000; matrix 7 columns, row-major, 0-based; address of `A[3][5]`. Answer `(3·7+5)·4=104`, address 4104. Rubric: 1 formula/offset, 1 result.

### Task 3 — Vysvětlení hotového programu (8 b)

Code with neutral name:
```
def f(A, B):
    i = 0
    j = 0
    while i < len(A) and j < len(B):
        if A[i] == B[j]:
            return i
        elif A[i] < B[j]:
            i += 1
        else:
            j += 1
    return -1
```
Independent subquestions (each gets 3 ruled lines; key with rubric):
a) 3 b: Co funkce vrací a jakou vlastnost vstupních seznamů její správnost předpokládá? Vysvětlete význam návratové hodnoty. (Do NOT state sortedness here; no example here.)
   Key: vrací index v A prvního prvku společného s B, na který algoritmus narazí, resp. −1, pokud žádný takový není (pro korektní seřazené vstupy vrací index v A prvního společného prvku podle pořadí); předpokládá oba seznamy vzestupně setříděné. Rubric: 1 return meaning, 1 both ascending sorted precondition, 1 explanation of −1/no common.
b) 2 b: Časová složitost v závislosti na |A|, |B| a paměť navíc; zdůvodněte. Answer O(|A|+|B|) time, O(1) extra; each iteration advances i or j or returns. Rubric: 1 time, 1 memory + justification.
c) 2 b: Vysvětlete, proč stačí v každé iteraci posunout jen jeden index (význam obou větví `A[i] < B[j]` a `else`). Answer: if A[i] < B[j], no B[k] with k ≥ j can equal A[i] (B sorted, B[j] > A[i]); already skipped smaller B entries; advance i; symmetric for else. Rubric: 1 each branch/invariant.
d) 1 b: Jakou hodnotu funkce vrátí pro `A = [1, 3, 5, 7]`, `B = [2, 3, 4]`? Answer 1 (value 3). Rubric: 1.

### Task 4 — Vlastní algoritmus (10 b)

`Napište funkci chybejici(A), která vrátí nejmenší kladné celé číslo, které se v poli A nevyskytuje. Pole může obsahovat záporná čísla a duplicity. Určete časovou a paměťovou složitost.`
Examples: `[3, 4, -1, 1] → 2`; `[1, 2, 3] → 4`; `[2, 2, 2] → 1`.
Answer box 188 mm high with label `Sem pište řešení (Python / pseudokód):`, followed by ruled lines for `Časová složitost:` and `Paměťová složitost:` with space to justify.
Key rubric: 5 b correct and complete algorithm (returns smallest missing positive; handles duplicates, negatives, all-positive 1..n, empty array); accepted: hash-set scan from 1 (`O(n)` average time, `O(n)` memory), sorting (`O(n log n)`, `O(n)` or `O(1)` extra), simple linear scan for each candidate (`O(n²)`, `O(1)` memory) for algorithm points; 3 b correctly determined time AND space complexity of the submitted solution with justification (2 time, 1 space; full points for correct complexity of any accepted solution, including O(n log n) and O(n²) solutions); 2 b edge cases/examples (empty/one element, negatives/duplicates, array containing 1..n). **Verbal-only cap:** solution without code/pseudocode earns at most 4/10 (up to 3 for described algorithm, up to 1 for complexity).

### Task 5 — Logika a stromy (8 b)

a) 4 b: Truth table for `f = (x1 ⇒ x2) ∧ ¬x3`; table columns x1,x2,x3 prefilled 000..111 + blank f. Answer f rows 000→1, 001→0, 010→1, 011→0, 100→0, 101→0, 110→1, 111→0. UDNF minterms 000,010,110: `¬x1¬x2¬x3 ∨ ¬x1x2¬x3 ∨ x1x2¬x3`. Key: minterm order irrelevant; simplified form without all three minterms loses UDNF points. Rubric: 2 correct table, 2 correct UDNF (1 if one minterm error).
b) 3 b: Insert `7, 3, 10, 1, 5, 8, 12, 4` into empty BST; draw tree in 100 mm box; give height (edges) and inorder. Answer root 7; left 3(1,5(4)), right 10(8,12); height 3; inorder `1, 3, 4, 5, 7, 8, 10, 12`. Under box: blank lines `Výška (počet hran):` and `Inorder:`. Rubric: 1 correct tree, 1 inorder, 1 height.
c) 1 b: Perfect binary tree has 31 nodes; determine height in edges and number of leaves. Answer h=4, leaves=16. Rubric: 1 both.

### Task 6 — Grafy (8 b)

Explicit graph in clearly boxed/defined text plus edge table:
`V = {A, B, C, D, E, F}`
`E = {{A,B,4}, {A,C,2}, {B,C,1}, {B,D,5}, {B,E,7}, {C,D,3}, {C,E,8}, {D,E,2}, {D,F,6}, {E,F,3}}`, where `{X,Y,w}` is an undirected edge with weight w. Edge table lists all 10 edges (same values). Instruction: sousedy zpracovávejte v abecedním pořadí; BFS/DFS váhy ignorují; BFS používá frontu, DFS rekurzivní preorder, pořadí prvního navštívení. Enough ruled space for tables/paths.
a) 2 b: BFS and DFS visit order from F. Answer BFS `F, D, E, B, C, A`; DFS `F, D, B, A, C, E`. Rubric: 1 BFS, 1 DFS.
b) 3 b: Dijkstra distances from F to all vertices (show procedure/relaxation in answer space). Answer F=0, E=3, D=5, C=8, B=9, A=10; predecessor paths: E←F, D←E, C←D, B←C, A←C. Rubric: 2 final distances (1 for F,D,E; 1 for C,B,A), 1 procedure/predecessors.
c) 3 b: MST edges and cost. Answer B-C(1), A-C(2), D-E(2), C-D(3), E-F(3); cost 11. Rubric: 2 correct edge set, 1 cost.

### Task 7 — Témata 4–6 (10 b, 5 × 2 b)

Each with 2-3 ruled lines except Huffman drawing.
a) 4a Huffman (2 b): frequencies A 7, B 2, C 1, D 1; construct Huffman tree in 100 mm box, give code per symbol (left=0,right=1; ties may vary) and total cost in a ruled table (A-D rows for code + total bits). Answer one valid code A=0, B=10, C=110, D=111; cost 7·1+2·2+1·3+1·3=17 bits (fixed 2-bit = 22 bits). Key accepts any valid Huffman tree/code (mirrored/tie variants) with total cost 17. Rubric: 1 valid tree/codes consistent with frequencies, 1 total cost 17 with computation.
b) 4b Grammar (2 b): `S → aSb | ε`; derive `aaabbb` and describe language. Answer `S ⇒ aSb ⇒ aaSbb ⇒ aaaSbbb ⇒ aaabbb`; `L = {a^n b^n | n ≥ 0}` (includes ε). Rubric: 1 derivation, 1 language.
c) 5b RSA (2 b): p=5, q=11, e=3; determine n, φ(n), d. Answer n=55, φ=40, d=27 (3·27=81≡1 mod 40; extended Euclid 1=40−13·3, d≡−13≡27 mod 40). Rubric: 1 n+phi, 1 d with verification.
d) 6a Aho-Corasick (2 b): vzory `{a, ab, bc}`, text `abc`; list all occurrences in order of ending position. Answer: index 0: `a`; index 1: `ab`; index 2: `bc` (state for `ab` has no `c` child, fails to state `b`, then takes `c` to report `bc`). Rubric: 2 all three occurrences correct; 1 if exactly one missing/extra. These patterns/text are not used in the guide examples.
e) 6b Complexity (2 b): Explain what it means that problem U is NP-complete and give one NP-complete problem. Answer: U is a decision problem in NP and every problem in NP reduces to U in polynomial time; example SAT, clique, graph coloring, Hamiltonian cycle (any one). Rubric: 1 definition (NP + polynomial reduction completeness), 1 valid example.

## Blueprint: Test 16 (days 1-5, topics 1a-5b)

Header: title `Závěrečný test – dny 1–5`, 60 minut, maximum 60 bodů, počet úloh 7, pomůcky propiska, kalkulačka (ne mobil).

Point split: T1 8 + T2 8 + T3 8 + T4 10 + T5 8 + T6 8 + T7 10 = 60.

### Task 1 — Uzavřené otázky (8 b, 8 × 1 b)

Varied correct letters, distinct facts from test 15:
a) 1a: −3 in 8-bit two's complement = `1111 1101`.
b) 1b: Binary search on sorted array length n worst-case = O(log n).
c) 2a: Collision in a hash table occurs when: two keys have the same hash value (distractors: table full, two keys equal, key out of range).
d) 3a: Unsatisfiable formula = `x1 ∧ ¬x1` (distractors `x1 ∨ ¬x1`, `x1 ⇒ x2`, `x1 ∨ x2`).
e) 3b: Number of truth assignments satisfying `x1 ∧ x2` over two variables = 1 (distractors 0, 2, 4).
f) 4a: In a Huffman tree, characters are stored in: leaves (distractors internal nodes, root, all nodes).
g) 5a: BFS uses which data structure: queue (distractors stack, priority queue, hash table).
h) 5b: Inverse of 5 modulo 7 = 3 (5·3=15≡1 mod 7; distractors 2, 4, 6).

### Task 2 — Krátké výpočty (8 b, 4 × 2 b)

Each with 3 ruled answer lines.
a) Convert `3B4_16` to decimal; show steps. Answer 948 (`3·256+11·16+4`). Rubric: 1 method, 1 result.
b) Convert `0,4375` to binary using multiply-by-2; 4 fractional bits. Answer `0,0111_2` (steps 0.4375·2=0.875→0; 0.875·2=1.75→1; 0.75·2=1.5→1; 0.5·2=1→1). Rubric: 1 procedure, 1 result.
c) Binary search for 47 in sorted array `[3, 8, 14, 21, 29, 36, 47, 52, 60]`, 0-based, mid `(l+r)//2`; list compared mid values and count comparisons. Answer mid index 4 (29), then index 6 (47); 2 comparisons. Rubric: 1 mids, 1 result.
d) `int` array (4 B) starts at 5000; matrix 6 columns, row-major, 0-based; address of `A[4][1]`: `(4·6+1)·4=100`, address 5100. Rubric: 1 formula, 1 result.

### Task 3 — Vysvětlení hotového programu (8 b)

Neutral names; max-heap sift-down:
```
def uprav(A, i):
    n = len(A)
    while True:
        l = 2 * i + 1
        r = 2 * i + 2
        k = i
        if l < n and A[l] > A[k]:
            k = l
        if r < n and A[r] > A[k]:
            k = r
        if k == i:
            return
        A[i], A[k] = A[k], A[i]
        i = k
```
Independent subquestions (3 ruled lines each):
a) 3 b: Co funkce dělá s polem A, jakou vlastnost předpokládá u podstromů a jakou vlastnost obnovuje? Answer: restores max-heap property (parent ≥ children) in subtree at index i, assuming both child subtrees are already max-heaps; repeatedly swaps with larger child and moves down; in-place; returns None. Rubric: 1 purpose/max-heap property, 1 precondition children are heaps, 1 swap-with-larger-child/downward movement.
b) 2 b: Time and extra memory complexity in n=len(A); justify. Answer O(log n) time (moves down at most tree height), O(1) extra memory. Rubric: 1 time, 1 memory + justification.
c) 2 b: Explain role of `if k == i: return`; what happens if removed? Answer: stops when node is ≥ both children / no swap needed; without it loop repeats forever because k stays i and state does not change (infinite loop). Rubric: 1 stop condition, 1 infinite loop reason (k remains i). Do not hedge.
d) 1 b: For `A = [10, 20, 25, 8, 5, 15]`, `i = 0`, write array after function finishes. Answer `[25, 20, 15, 8, 5, 10]`. Rubric: 1.

### Task 4 — Vlastní algoritmus (10 b)

`Napište funkci nejvetsi_rozdil(A), která vrátí největší hodnotu A[j] − A[i] pro indexy i < j. Pokud má pole méně než 2 prvky, vraťte None. Určete časovou a paměťovou složitost.`
Examples: `[3, 1, 4, 2, 5] → 4`; `[5, 4, 3] → −1`; `[2, 2] → 0`.
Answer box 188 mm high + complexity ruled lines. Key: one-pass track min_so_far and best; O(n) time, O(1) memory; strictly decreasing gives negative difference. Rubric: 5 b correct algorithm (i < j ordering, negative differences, duplicates, n<2 returns None); 3 b complexity (2 time, 1 space with justification for the submitted solution; full points for correct complexity of any accepted solution, including O(n²)/O(1)); 2 b edge cases (empty/one element, decreasing, duplicates). **Verbal-only cap:** at most 4/10 (up to 3 algorithm description, up to 1 complexity).

### Task 5 — Logika a stromy (8 b)

a) 4 b: Truth table for `f = (x1 ∨ x2) ∧ ¬x3` and UDNF. Answer f rows 000→0, 001→0, 010→1, 011→0, 100→1, 101→0, 110→1, 111→0; minterms 010,100,110: `¬x1x2¬x3 ∨ x1¬x2¬x3 ∨ x1x2¬x3`. Rubric: 2 table, 2 UDNF (1 if one minterm error).
b) 3 b: BST insert `9, 4, 12, 2, 6, 11, 15, 5`; draw in 100 mm box; height (edges) and inorder. Answer root 9; left 4(2,6(5)), right 12(11,15); height 3; inorder `2, 4, 5, 6, 9, 11, 12, 15`. Under box blanks for height and inorder. Rubric: 1 tree, 1 inorder, 1 height.
c) 1 b: Perfect binary tree n=127; height in edges h=6, leaves 64. Rubric: 1 both.

### Task 6 — Grafy (8 b)

Explicit undirected weighted set graph + edge table:
`V = {A, B, C, D, E}`
`E = {{A,B,2}, {A,C,6}, {B,C,3}, {B,D,5}, {B,E,8}, {C,D,7}, {C,E,9}, {D,E,4}}` (8 edges). Same neighbor/DFS/BFS conventions printed. Enough answer space.
a) 2 b: BFS and DFS from E. Answer BFS `E, B, C, D, A`; DFS `E, B, A, C, D`. Rubric: 1 BFS, 1 DFS.
b) 3 b: Dijkstra distances from E. Answer E=0, D=4, B=8, C=9, A=10 (paths: D←E, B←E, C←E, A←B←E; weight A-B 2). Rubric: 2 final distances (1 near E,D,B; 1 C,A), 1 procedure/predecessors.
c) 3 b: MST edges and cost. Kruskal: A-B(2), B-C(3), D-E(4), B-D(5); total 14; dropped A-C(6), C-D(7), B-E(8), C-E(9) create cycles. Rubric: 2 edges, 1 cost.

### Task 7 — Dny 1–5 témata (10 b)

a) 4a Huffman (3 b): frequencies A 6, B 3, C 2, D 1; construct tree in 100 mm box, give codes and total cost in ruled table. Answer valid code A=0, B=10, C=110, D=111; cost 6·1+3·2+2·3+1·3=21 bits (fixed 2-bit = 24). Accept valid tie variants with cost 21. Rubric: 2 valid tree/codes, 1 cost 21 with computation.
b) 4b Grammar (2 b): Remove left recursion from `A → A + b | b`; write equivalent grammar. Answer `A → b A'`, `A' → + b A' | ε` (any fresh helper nonterminal name accepted, e.g. `B`; spaces optional). Rubric: 2 both productions correct, 1 partial/one production or idea only.
c) 5b RSA (2 b): p=3, q=11, e=3; determine n, φ(n), d. Answer n=33, φ=20, d=7 (3·7=21≡1 mod 20). Rubric: 1 n+phi, 1 d.
d) 2a dynamic array (3 b): Explain why `append` to a dynamic array has amortized O(1) complexity although one reallocation/copy takes O(n); say what is copied. Answer: geometric growth (capacity doubling) makes n appends perform O(n) total element copies; O(n)/n = O(1) amortized; a single `append` may worst-case be O(n); copies existing elements/references into a new larger buffer. Rubric: 1 geometric growth + amortized reasoning, 1 O(n) total copies ⇒ amortized O(1), 1 what is copied/worst single append O(n).

## Layout specification

- Reuse `build_test.py` A4 margins, fonts, heading/task title styles, `NumberedCanvas` if suitable. Do not alter mock PDFs.
- MC layout: question text as one paragraph, then options `A) ...` `B) ...` in two columns and `C) ...` `D) ...` in two columns (compact, readable, no clipping). If any option wraps, the pair row must grow; no overlap.
- Open items: minimum 3 ruled lines for 2-point calculation/explanation items; Task 3 subparts 3 ruled lines; Task 4 single large 188 mm box plus 2 complexity lines with labels; Task 7 items 2-3 lines plus Huffman ruled code/cost table; BST 100 mm box plus height/inorder lines.
- Mandatory page breaks/keep-together before Task 4, Task 5, Task 6, Task 7 in both tests to prevent splitting code/boxes/tables. Task 1 on page 1; Task 2-3 may share following pages as fits. Test PDFs target 6-7 pages (hard allowed range 5-7); key PDFs target 3-4 pages (allowed 2-5). No orphan task heading from its box/table; no blank pages.
- All drawing boxes full usable width, Table cell with exact RowHeight in mm, label inside top-left, no other content overlapping. Verify table box heights via PDF drawing geometry (not only visual).

## Verification plan

Commands from repo root with UTF-8:
```
$env:PYTHONIOENCODING="utf-8"
python work/scripts/build_final_test.py
python work/scripts/build_final_test_1_5.py
python work/scripts/check_final_tests.py
```
`work/scripts/check_final_tests.py` must verify, from builder data AND rendered PDFs (`pymupdf`):
1. **Numbers/structure:** each test 7 tasks, 60 points; parse item-level `(N b)` labels from rendered test PDF text (not task-heading point labels, to avoid double counting; normalize whitespace/non-breaking spaces/en dashes) and assert item sum 60 per test and matches builder; normalized text contains `60 minut`, `Maximum: 60 bodů`, `7 úloh`, `Pomůcky: propiska, kalkulačka (ne mobil)`; scripts/build entry points exist and run.
2. **Topic coverage:** builder items carry topic tags; test 15 covers all `1a..6b`; test 16 covers `1a..5b` and no 6a/6b.
3. **MC structure:** Task 1 has 8 items; each has exactly 4 options A-D; no "všechny/některé z výše uvedených" or "žádná z možností"; exactly one keyed correct option; correct letter varied across items (no letter >3 times); key text matches rendered correct option.
4. **Content checks:** both test PDFs contain `Uzavřené otázky`, `Vysvětlení hotového programu`, `Vlastní algoritmus`, `Grafy`, `V = {`, `E = {`, graph edge table values, and `Výška` blanks; test 15 contains `NP-complete`/Czech `NP-úplný` wording and all topic labels; test 16 header contains `dny 1–5`.
5. **Independence/no-hints:** normalized test text (line breaks removed) has no dependency phrases: `z části`, `z výsledné`, `z předchozí`, `pomocí kódu z`, `z úlohy`, `pomocí výsledku`, `z bodu`, `výsledek z`, `výše vypočten`, `z předchozího`. Test PDF must not contain key markers `Body:`, `Odpověď:`, `Klíč:`, `Správně:`; key PDF must contain `Body:` point allocations for every task/subquestion (at least 28 allocations per test) and `Odpověď:`/`Klíč:` markers for all Task 1/2/3/5/6/7 items and Task 4 rubric. Note legitimate `Sem pište řešení` label is allowed only in test Task 4 box.
6. **Math recomputation (independent functions in checker):** hex to decimal; two's complement; binary search mids with `(l+r)//2`; address formula; truth tables and UDNF minterm sets for both formulas; BST insertion shapes/heights/inorders; graph validity (endpoints in V, distinct edges, positive weights, connected), BFS/DFS (recursive alphabetical preorder), Dijkstra distances/predecessors, MST cost and edge-set (accept any valid MST if ties; check our listed set cost minimal); Huffman costs from frequencies (17 and 21) and verification that keyed code lengths produce cost; RSA n/phi/d (verify e·d≡1 mod phi); Aho-Corasick occurrence list for `{a,ab,bc}` in `abc` (ending order: a, ab, bc, including bc via failure transition); sift-down array result; exhaustive/random small-array brute-force tests for `chybejici` and `nejvetsi_rozdil` against reference implementations (including empty, one element, duplicates, negatives, decreasing, all 1..n); example outputs match key; check test 15 Aho patterns/text are not `on,ono,oni,nic`/`ononic` nor `he,she,his,hers`/`ushers` (not copied from guide).
7. **Geometry/layout via PyMuPDF:** page counts in allowed ranges; no blank pages (each page has non-empty text or drawings, no page with only header/footer); get text spans and assert all inside page margin box; assert no overlapping non-background spans where severe (small tolerance); find box rectangles via `page.get_drawings()`: assert in each test a ~100 mm BST box, a ~100 mm Huffman box, and a ~188 mm Task 4 box exist (accept ±3 mm tolerance), each box/prompt text on same page, box not split (single rect), box widths within margins; key PDFs no boxes needed. Render every page to PNG (~110 dpi) under `%TEMP%\opencode\final-tests-render\` and print paths for visual review.
8. **Outputs:** four PDFs exist, sizes > 20 KB, open cleanly.

Visual QA after automated checks: inspect rendered PNGs of every test/key page for readability, clipping, page breaks before big boxes, sufficient writing space on calculations, legibility of graph edge table, no hint leaks.

## Implementation tasks (subagent-driven; all subagents model `opencode-go/deepseek-v4.1-flash`)

### Task 1: Shared helpers + comprehensive final test 15

**Files:** create `work/scripts/final_test_common.py`; rewrite `work/scripts/build_final_test.py`; outputs `work/out/15-finalni-test.pdf` + `work/out/15-finalni-test-reseni.pdf`.

**Deliverable:** scripts build cleanly; test/key PDFs follow Test 15 blueprint and rubrics exactly (neutral names, Aho patterns `{a,ab,bc}` text `abc`, truth table/UDNF, graph V/E/table, 100 mm BST + 100 mm Huffman boxes, 188 mm Task 4 box, 3 ruled lines per T2/T3 item); header 60/60/7; no clipped content (render via pymupdf to temp PNG and inspect/read); `python work/scripts/build_final_test.py` exits 0; do not modify mock output. Report files, commands, page counts, any deviations.

### Task 2: Days 1-5 final test 16 + checker + README

**Files:** rewrite `work/scripts/build_final_test_1_5.py`; outputs `work/out/16-finalni-test-dny1-5.pdf` + `work/out/16-finalni-test-dny1-5-reseni.pdf`; create `work/scripts/check_final_tests.py`; modify `README.md`. Read `final_test_common.py` interfaces first.

**Deliverable:** both build scripts succeed; checker exits 0 printing each check category; README updated to 7 tasks/60 points/60 minutes; render and inspect test 16 and its key.

### Review gates

After each implementation task, dispatch a fresh reviewer (same model, fresh session, not the implementer) with paths to spec/plan/PDFs/scripts and instruction to independently inspect content, math, independence, hints, layout, point rubrics, and run/build/check commands. Reviewer reports findings with file:line and severity. Fix loop via fresh implementer/resume until no blockers/majors. Final whole-branch fresh reviewer checks both tests/keys against `AGENT-INSTRUCTIONS-FINAL-TESTS-REWRITE.md`, plan, and rendered pages; fix and repeat until clean.

## Risks

| Risk | Mitigation |
|---|---|
| Drawing box split/clipped | Table full width + explicit PageBreak/keep-together; geometry checks + visual render check |
| Cross-dependent subquestions or hints | Reviewer checklist per task + automated forbidden phrase check + manual read; neutral identifiers/preconditions not stated |
| Wrong math in key/PDF | Checker recomputes all + reviewer independent verification |
| Test too long for 60 min | Follow mock task structure, 7 tasks, compact MC, 3-line answers; review pacing with second reviewer |
| ReportLab overflow/missing glyphs | Existing DejaVu fonts/styles; render and inspect; fix line counts |
| README stale | Update two final-test lines and command list |

## Definition of done

- Both test PDFs and keys regenerated, 7 tasks, 60 points, 60 minutes, match blueprints/rubrics; all subquestions independent; no hints; 8 closed MC each; code-analysis, own-algorithm with 188 mm box, concrete graph with V/E sets + edge table, 100 mm BST box and 100 mm Huffman box with code/cost table.
- `python work/scripts/check_final_tests.py` passes all checks including geometry/point parsing/key completeness.
- Visual inspection of all test/key pages clean (no clipping, enough space, page breaks before big tasks).
- Plan review, implementation reviews, and whole-branch review completed with blockers/majors resolved.
- README updated; git diff includes only intended files; scratch renders cleaned/outside repo.
