# Final tests days 1-5 variants A and B implementation plan

Date: 2026-12-16. Repo: `C:\Projects\VŠE\TI`.

**Goal:** Rename the existing approved days 1-5 final test and key as variant A, add a separate independent variant B and key, and refactor file names, titles, README links, builder scripts, and checker references to A/B. Leave the comprehensive `15-finalni-test` pair unchanged.

**Instruction source:** `AGENT-INSTRUCTIONS-FINAL-TESTS-AB.md` (user message 2026-12-16, verbatim). Shared quality constraints from `AGENT-INSTRUCTIONS-FINAL-TESTS-REWRITE.md` and approved plan `docs/superpowers/plans/2026-12-15-final-tests-rewrite.md`.

**Architecture:** Keep `work/scripts/final_test_common.py` and `work/scripts/build_final_test.py` (comprehensive test 15) and the existing 15 PDFs intact. Rename `work/scripts/build_final_test_1_5.py` to `work/scripts/build_final_test_1_5_a.py` (content preserved; outputs/titles A). Create `work/scripts/build_final_test_1_5_b.py` as a standalone single-data-source builder for variant B, reusing `final_test_common.py` APIs and mirroring the clean structure of the A builder. Extend `work/scripts/check_final_tests.py` to compile all builders, execute A/B builders, validate existing 15 PDFs in place (never rebuild 15 in place), and enforce A-specific and B-specific content/math/geometry checks while keeping existing comprehensive checks.

## Outputs, scripts, titles

- Keep unchanged: `work/out/15-finalni-test.pdf`, `work/out/15-finalni-test-reseni.pdf`, `work/scripts/build_final_test.py`.
- Rename existing A outputs:
  - `work/out/16-finalni-test-dny1-5-A.pdf`
  - `work/out/16-finalni-test-dny1-5-A-reseni.pdf`
  - script `work/scripts/build_final_test_1_5_a.py`
  - Test title: `Závěrečný test – dny 1–5 (varianta A)`; exact key title: `Závěrečný test – dny 1–5 (varianta A) – řešení a bodování` (this is what `final_test_common.py` renders as `title + " – řešení a bodování"`; keep helper unchanged).
  - A content retains previously approved questions/answers/rubrics (only title and output paths change).
- Add B outputs:
  - `work/out/16-finalni-test-dny1-5-B.pdf`
  - `work/out/16-finalni-test-dny1-5-B-reseni.pdf`
  - script `work/scripts/build_final_test_1_5_b.py`
  - Test title: `Závěrečný test – dny 1–5 (varianta B)`; exact key title: `Závěrečný test – dny 1–5 (varianta B) – řešení a bodování`.
- Remove stale unsuffixed days 1-5 references from README, checker, scripts; replace old unsuffixed PDFs with A/B outputs (refactor authorized by user). Do not delete comprehensive 15 files.
- README Start here lines list comprehensive final test pair (all 12 topics 1a-6b, 7 tasks, 60 points, 60 minutes), days 1-5 variant A pair (topics 1a-5b) and variant B pair (topics 1a-5b), each described accurately. Build commands list `build_final_test.py`, `build_final_test_1_5_a.py`, `build_final_test_1_5_b.py`, `check_final_tests.py`.

## Variant B constraints (same model as A)

Czech formal test voice; header title `Závěrečný test – dny 1–5 (varianta B)`, `Čas: 60 minut`, `Maximum: 60 bodů`, `Počet úloh: 7`, `Pomůcky: propiska, kalkulačka (ne mobil)`, name/group line, mock instructions (procedure, algorithms Python/other/pseudocode, syntax errors not penalized, verbal-only only partial credit). 7 tasks, 60 points, 60 minutes; topics 1a-5b only; all subquestions independent; neutral wording/no hints; no guide-copied worked examples; formal Czech; typography en dash/arrow like mock, no em dash/emoji. Page breaks/keep-together before Tasks 4-7; test 7 pages (allowed 5-7), key 3 pages (allowed 2-5). Boxes full usable width: BST 100 mm, Huffman 100 mm + ruled code/cost table, Task 4 188 mm + clean complexity lines. MC compact two-column A/B then C/D, varied correct letters (no letter more than 3 times; avoid cyclic ABCD pattern). Task 4 rubric includes verbal-only cap max 4/10. Key separate PDF with `Body:`, `Odpověď:`/`Klíč:`, point allocations for every subquestion.

## Blueprint: Variant B (days 1-5, 60 points)

Point split: T1 8 + T2 8 + T3 8 + T4 10 + T5 8 + T6 8 + T7 10 = 60.

Topics coverage tags: 1a: T1a, T2a,T2b; 1b: T1b, T2c, T3, T4; 2a: T1c, T7d; 2b: T2d; 3a: T1d, T5a; 3b: T1e, T5b, T5c; 4a: T1f, T7a; 4b: T7b; 5a: T1g, T6; 5b: T1h, T7c. No 6a/6b items.

### Task 1 — Uzavřené otázky (8 b, 8 × 1 b)

Correct letters target `C, A, D, B, A, D, C, B` (each used twice, non-cyclic). 4 options each, plausible distractors, no all/none options.
a) 1a (C): Jakou hodnotu má v 8bitovém dvojkovém doplňku bitový vzor `1000 0000`? Options A −127, B 0, C −128, D 128. Correct C −128; rubric 1 b.
b) 1b (A): Která z funkcí roste asymptoticky nejpomaleji? Options A log n, B n log n, C n², D 2^n. Correct A `log n`; rubric 1 b.
c) 2a (D): Která vlastnost je vhodná pro dobrou hashovací funkci? Options A Pro různé klíče vrací vždy stejný index., B Je definována pouze pro číselné klíče., C Závisí pouze na délce tabulky., D Rozděluje klíče co nejrovnoměrněji mezi pozice. Correct D; rubric 1 b.
d) 3a (B): Která formule je ekvivalentní formuli `x1 ⇒ x2`? Options A `x1 ∨ ¬x2`, B `¬x1 ∨ x2`, C `¬x1 ∧ x2`, D `x1 ∧ ¬x2`. Correct B; rubric 1 b.
e) 3b (A): Do prázdného binárního vyhledávacího stromu vložíme postupně klíče 5, 2, 8, 1, 3. Kolik má výsledný strom listů? Options A 3, B 1, C 2, D 4. Correct A 3 (leaves 1,3,8); rubric 1 b.
f) 4a (D): Která vlastnost kódů v Huffmanově kódování zaručuje jednoznačné dekódování? Options A Kódy mají stejnou délku 2 bity., B Kódy mají sudou délku., C Kódy jsou seřazeny podle abecedy., D Žádný kód není prefixem jiného kódu. Correct D; rubric 1 b.
g) 5a (C): Která reprezentace grafu ukládá pro každý vrchol seznam jeho sousedů? Options A Matice sousednosti, B Matice incidence, C Seznam sousedů (adjacency list), D Seznam hran. Correct C; rubric 1 b.
h) 5b (B): Jaká je hodnota Eulerovy funkce φ(15)? Options A 4, B 8, C 10, D 14. Correct B 8 (`φ(15)=(3−1)(5−1)=8`); rubric 1 b.

### Task 2 — Krátké výpočty (8 b, 4 × 2 b)

Each prompt + minimum 3 ruled answer lines; independent; conventions stated.
a) Převeďte `2A7_16` do desítkové soustavy; uveďte postup. Answer 679 (`2·256 + 10·16 + 7 = 512+160+7`). Rubric: 1 method/expansion, 1 result.
b) Zapište číslo −42 v 8bitovém dvojkovém doplňku; uveďte postup a ověřte, že číslo lze v tomto rozsahu reprezentovat. Answer 42=`0010 1010`; invert `1101 0101`; +1 `1101 0110` = `D6_16`; −128 ≤ −42 ≤ 127. Rubric: 1 procedure/representation, 1 result + range verification.
c) V setříděném poli `[3, 7, 11, 15, 19, 23, 27, 31, 35]` (indexy od 0) hledejte binárním hledáním hodnotu 27. Střed intervalu se počítá jako `(l+r)//2`. Vypište hodnoty porovnaných středů a počet porovnání. Answer mid index 4 (19<27), then index 6 (27); 2 comparisons. Rubric: 1 correct compared mid values (19, 27; indices not required), 1 count 2.
d) Matice `A` typu `int` (4 B) je uložena po řádcích, má 5 sloupců a indexuje se od 0. Základní adresa (adresa prvku `A[0][0]`) je 3000. Jaká je adresa prvku `A[3][2]`? Answer `(3·5+2)·4 = 17·4 = 68`; address 3068. Rubric: 1 formula/offset, 1 result.

### Task 3 — Vysvětlení hotového programu (8 b)

Neutral code (iterative binary search):
```
def f(A, x):
    l = 0
    r = len(A) - 1
    while l <= r:
        m = (l + r) // 2
        if A[m] == x:
            return m
        if A[m] < x:
            l = m + 1
        else:
            r = m - 1
    return -1
```
Independent subquestions, 3 ruled lines each:
a) 3 b: Co funkce dělá a co vrací? Jakou vlastnost pole A její správnost předpokládá? (Do NOT state sorted/ascending in the question; no example here.)
   Key: hledá prvek `x` v poli `A` a vrací index (od 0) nalezeného prvku rovného `x` (u duplicit libovolný nalezený index), jinak `-1`; předpokládá vzestupně setříděné pole `A`. Rubric: 1 purpose + return value/meaning of −1, 1 requires ascending sorted array A, 1 explains search/found/not-found or duplicate index not necessarily first.
b) 2 b: Časová složitost v nejhorším případě v závislosti na `n = len(A)` a paměťová složitost navíc; zdůvodněte. Answer O(log n) time, O(1) extra memory; each iteration halves interval. Rubric: 1 time, 1 memory + justification.
c) 2 b: Vysvětlete, proč se interval v každé iteraci zmenší přibližně na polovinu. Zaměřte se na význam větve `if A[m] < x: l = m + 1` a větve `else: r = m - 1`. Answer: for sorted ascending array, if A[m] < x then all elements at indices ≤ m are < x, so x can only lie to right (l=m+1); symmetric else if A[m] > x; if equal function returns m. Rubric: 1 both branch logic/sorted assumption, 1 interval invariant/correctness.
d) 1 b: Jakou hodnotu funkce vrátí pro `A = [2, 4, 6, 8]`, `x = 5`? Answer −1 (tries m=1 value4<5 then m=2 value6>5, interval empty). Rubric: 1.

### Task 4 — Vlastní algoritmus (10 b)

`Napište funkci pocet_pari(A, c), která spočítá počet dvojic indexů i < j takových, že A[i] + A[j] = c. Pole může obsahovat záporná čísla a duplicity. Určete časovou a paměťovou složitost.`
Examples: `[1, 2, 3, 4], c = 5 → 2`; `[2, 2, 2], c = 4 → 3`; `[1, 2], c = 7 → 0`.
188 mm answer box `Sem pište řešení (Python / pseudokód):` + clean complexity lines `Časová složitost:` and `Paměťová složitost:` with space to justify.
Key sample solution code (rendered in key via a shared `KEY_CODE` constant; checker executes this exact constant):
```
def pocet_pari(A, c):
    pocty = {}
    vysledek = 0
    for x in A:
        vysledek += pocty.get(c - x, 0)
        pocty[x] = pocty.get(x, 0) + 1
    return vysledek
```
Key also states accepted alternatives: sorting + two pointers (`O(n log n)` time, `O(1)` or `O(n)` extra), brute-force double loop (`O(n²)` time, `O(1)` memory), and same hash-map solution (`O(n)` average time, `O(n)` memory). Key rubric: 5 b correct complete algorithm (index pairs i<j, duplicates, negatives, empty/one element returns 0); 3 b correctly determined time AND space complexity of submitted solution with justification (2 time, 1 space; full points for correct complexity of any accepted solution); 2 b edge cases/examples (duplicates, negatives, empty/one element). **Verbal-only cap:** without code/pseudocode at most 4/10 (up to 3 described algorithm, up to 1 complexity).

### Task 5 — Logika a stromy (8 b)

a) 4 b: Truth table for `f = (x1 ∧ ¬x2) ∨ (¬x1 ∧ x3)`; columns x1,x2,x3 prefilled 000..111 + blank f. Rows 000→0, 001→1, 010→0, 011→1, 100→1, 101→1, 110→0, 111→0. UDNF minterms 001,011,100,101: `¬x1¬x2x3 ∨ ¬x1x2x3 ∨ x1¬x2¬x3 ∨ x1¬x2x3`. Key accepts any minterm order; simplified form without all four minterms loses UDNF points. Rubric: 2 table, 2 UDNF (1 if one term error).
b) 3 b: Insert `8, 3, 10, 1, 6, 14, 4, 7` into empty BST; draw in 100 mm box; give height (edges) and inorder. Answer root 8; left 3(1,6(4,7)), right 10(right 14); height 3; inorder `1, 3, 4, 6, 7, 8, 10, 14`. Under box blank lines for height and inorder. Rubric: 1 tree, 1 inorder, 1 height.
c) 1 b: Perfect binary tree has 63 nodes; determine height in edges and number of leaves. Answer h=5, leaves=32. Rubric: 1 both.

### Task 6 — Grafy (8 b)

Explicit undirected weighted graph plus printed weighted edge table:
`V = {A, B, C, D, E, F}`
`E = {{A,B,4}, {A,C,5}, {B,C,2}, {B,D,6}, {C,D,1}, {C,E,6}, {D,E,7}, {D,F,2}, {E,F,3}}` (9 edges). Print all 9 edges with weights in table matching E. Conventions: sousedy zpracovávejte v abecedním pořadí; BFS používá frontu; DFS rekurzivní preorder, pořadí prvního navštívení; BFS/DFS váhy ignorují. Start from D.
a) 2 b: BFS and DFS visit order from D. Answer BFS `D, B, C, E, F, A`; DFS `D, B, A, C, E, F`. Rubric: 1 BFS, 1 DFS.
b) 3 b: Dijkstra distances from D to all vertices (show procedure/predecessors). Answer D=0, C=1, F=2, B=3, E=5, A=6; predecessor paths: C←D, F←D, B←C, E←F, A←C. Rubric: 2 final distances (1 D,C,F,B; 1 E,A), 1 procedure/predecessors.
c) 3 b: MST edges and cost. Edges C-D(1), B-C(2), D-F(2), E-F(3), A-B(4); cost 12; Kruskal drops A-C(5), B-D(6), C-E(6), D-E(7) as cycles. Rubric: 2 edges, 1 cost.

### Task 7 — Dny 1–5 témata (10 b)

a) 4a Huffman (3 b): frequencies A 5, B 4, C 3, D 2, E 1 (5 symbols, deliberately different tree shape from A); construct Huffman tree in 100 mm box; give codes (left=0,right=1; tie/mirror variants accepted) and **celkovou délku zakódované zprávy (součet frekvence × délka kódu přes všechny znaky)** in ruled neutral code/cost table (no hinting formula header). Answer one valid code A=11, B=10, C=00, D=010, E=011; accept any local left/right swap at any internal node (including A/B and root) and any optimal prefix code with lengths A,B,C=2 and D,E=3 (e.g. non-Huffman optimal prefix codes with those lengths); total cost 5·2 + 4·2 + 3·2 + 2·3 + 1·3 = 33 bits (fixed 3-bit = 45 bits). Rubric: 2 valid prefix code/tree consistent with frequencies and lengths (accept tie/mirror variants and optimal codes with those lengths), 1 cost 33 with computation.
b) 4b Grammar (2 b): Remove left recursion from `S → S a | S b | c` (a, b, c are terminal symbols). Write equivalent grammar. Canonical answer `S → c S'`, `S' → a S' | b S' | ε` (any fresh helper nonterminal name accepted, e.g. `X`; spaces optional); also accept any equivalent left-recursion-free grammar generating `c(a|b)*` with explicit base alternatives, e.g. `S → c | c T`, `T → a T | b T | a | b`. Rubric: 2 fully equivalent left-recursion-free grammar, 1 partial (missing branch/base alternative or idea only).
c) 5b RSA (2 b): p=7, q=11, e=7; determine n, φ(n), d. Answer n=77, φ=60, d=43 (`7·43=301≡1 mod 60`; extended Euclid `1=2·60−17·7`, d≡−17≡43 mod 60). Rubric: 1 n+φ, 1 d with verification.
d) 2a hashing (3 b, 5 ruled lines): `Vysvětlete rozdíl mezi odděleným řetězením a otevřeným adresováním při řešení kolizí v hashovací tabulce. U každé metody uveďte jednu výhodu a jednu nevýhodu.` Answer: chaining stores colliding items in a linked collection per bucket (extra memory/pointers, can exceed load, simple deletion, performance degrades with long chains), open addressing probes alternative slots in the same table array (no extra pointers, clustering/linear-probe degradation, deletion requires tombstones/special handling, load factor bounded); accept any one valid advantage and one valid disadvantage per method. Rubric 3 b: 1 b both definitions (0.5 chaining, 0.5 open addressing); 1 b one valid advantage for each method (0.5 each); 1 b one valid disadvantage for each method (0.5 each).

## Refactor details

- `work/scripts/build_final_test_1_5_a.py`: copy/rename existing `build_final_test_1_5.py`; change output filenames to `16-finalni-test-dny1-5-A.pdf` and `16-finalni-test-dny1-5-A-reseni.pdf`; title strings to variant A; expose existing API/build_all if useful; do not alter question/answer content.
- `work/scripts/build_final_test_1_5_b.py`: new standalone builder with single `META`+`TASKS` data source; assert 7 tasks, point total 60, per-task/per-item sums, topics 1a-5b only, 8 MC items each 4 options and letter frequency <=3, forbidden MC phrases; builds both B PDFs; use `final_test_common.py`.
- `work/scripts/check_final_tests.py`:
  - Keep all checks for comprehensive 15 and A. Use explicit variant fields/branches (`15`, `16A`, `16B`), not an `else` reusing A; A/B labels and output names explicit (`16-finalni-test-dny1-5-A` pair, `16-finalni-test-dny1-5-B` pair). Preserve existing keep-together checks for Tasks 3-7.
  - Compile-check all builders (`build_final_test.py`, `build_final_test_1_5_a.py`, `build_final_test_1_5_b.py`, `check_final_tests.py`); checker executes A/B builders only. Do NOT run `build_final_test.py` in place (it would overwrite 15 PDFs and change metadata/timestamp): validate the existing 15 PDFs in place, and baseline SHA256 of `work/out/15-finalni-test.pdf`, `work/out/15-finalni-test-reseni.pdf`, `work/scripts/build_final_test.py`, `work/scripts/final_test_common.py` before work; assert all four hashes unchanged after work. If comparing 15 builder output, render to a temporary path, never in-place.
  - Assert visible header text for exact A/B titles and exact key titles `... (varianta A/B) – řešení a bodování`; PDF metadata title may be `META["title"] + " – řešení"` from unchanged common helper, so metadata is not required to equal visible key title. Assert exact old unsuffixed paths `work/out/16-finalni-test-dny1-5.pdf`, `work/out/16-finalni-test-dny1-5-reseni.pdf`, and `work/scripts/build_final_test_1_5.py` do not exist (never glob-match `16-finalni-test-dny1-5*` which would match new A/B files), and no unsuffixed days1-5 references remain in README/scripts (the checker's own absence-assertion strings are excluded from the stale-reference scan, e.g. construct old names dynamically or scan only README/builders/other scripts).
  - Add B-specific checks: header/title letter B, 60/60/7/pomucky, item point sum, topic coverage 1a-5b no 6a/6b, MC semantic validation all 8 B items with 4 options/distinct options/letters non-cyclic/max letter frequency<=3 and existing forbidden all/none phrase list (B options must avoid banned phrases such as `všechny`), forbidden dependency/hint phrases and no key markers in test, key allocations count and markers, exact B rubric strings for T4 verbal cap and T7d, math recomputation for every B item (T1a `1000 0000` in 8-bit two's complement = −128, T1e BST insert 5,2,8,1,3 leaves 3, T1h φ(15)=8, hex 2A7=679, −42=D6, binary search 27 mids 19/27 count2, address 3068, truth table/UDNF minterms {001,011,100,101}, BST height3/inorder, perfect n63 h5 leaves32, graph validity/9-edge printed table/BFS/DFS/Dijkstra/MST cost12/edges, Huffman freqs A5/B4/C3/D2/E1, cost33, code lengths A2/B2/C2/D3/E3 (Kraft sum 3·1/4+2·1/8=1) + prefix-free check, grammar left-recursion removal/equivalent c(a|b)* recognition, RSA n77 phi60 d43 verify 7*43 mod60=1, Task3 iterative binary search signature `def f(A, x):` execution and rendered key, Task4 actual `KEY_CODE` hash-map solution imported from builder (same constant rendered in key) and executed against brute force/random tests including duplicates/negatives/empty/one element, plus rendered key mentions accepted alternatives/complexities, Task7d rendered answer/rubric check), geometry boxes (Task4 188, BST100, Huffman100 mm), page counts (6 PDFs total; assert each test 5-7 pages and each key 2-5 pages; do not hardcode total), margins/overlaps, rendered key assertions, visual renders for 15/16-A/16-B tests/keys.
  - Add A-vs-B distinctness assertions: MC question/text/options differ, T2 values differ, T3 code/function differs, T4 function/problem differs, T5 formula/BST/perfect values differ, T6 graph vertices/edges/weights differ, T7 Huffman frequencies/tree/cost differ, grammar rule differs structurally, RSA values differ, T7d topic/answer differs; comprehensive 15 vs A/B still distinct.
  - Ensure old unsuffixed A/B mixed checks can't false-pass; label outputs clearly `test15`, `test16A`, `test16B`.
- `README.md`: update Start here links to A/B pair and descriptions; build commands include A and B builders; remove unsuffixed days1-5 links; keep comprehensive 15 links unchanged.
- File cleanup: record baseline hash/text of old A PDFs before rebuild for preservation review, then build new A/B outputs. After successful builds/checks, remove old unsuffixed `work/out/16-finalni-test-dny1-5.pdf`, `work/out/16-finalni-test-dny1-5-reseni.pdf` and old `work/scripts/build_final_test_1_5.py` using resolved literal paths per refactor (move/rename authorized by user; keep no stale duplicate outputs). Do not touch `15-finalni-test*` files or unrelated untracked guide/tahak files.

## Verification plan

Commands from repo root, `PYTHONIOENCODING=utf-8` (do NOT run `build_final_test.py` in place; 15 pair must remain byte-identical):
```
python work/scripts/build_final_test_1_5_a.py
python work/scripts/build_final_test_1_5_b.py
python work/scripts/check_final_tests.py
```
All exit 0. `check_final_tests.py` prints per-test categories and `ALL CHECKS PASSED`, validates existing 15 in place, compiles all builders without rewriting 15, renders all pages: 6 PDFs expected (currently 15 test/key 7+3, A test/key 7+3, B test/key 7+3; assert per-PDF allowed ranges tests 5-7, keys 2-5; do not hardcode total 30) PNG under `%TEMP%\opencode\final-tests-render\`, no blank pages. Visual QA every page of A-test (title changed only), B-test/key, and verify 15 unchanged via baseline SHA256 of the two PDFs + `build_final_test.py` + `final_test_common.py`; check no clipping/overlap, page breaks, drawing boxes 100/100/188 mm, answer lines (Task7d 5 lines), graph 9-edge table legibility, Czech diacritics, no hints. Verify mock `build_test.py` and mock PDFs unchanged; README links point to existing files; exact old unsuffixed days1-5 paths absent and no unsuffixed references remain; no repo scratch files; no commit.

## Implementation tasks (subagent-driven, model `opencode-go/deepseek-v4.1-flash`)

1. **Task 1: Refactor A + create B builder.** Implement plan-review pass first (fresh plan reviewers before code). Implementer creates `build_final_test_1_5_a.py` (renamed/updated A), `build_final_test_1_5_b.py` (full B blueprint), outputs A/B PDFs, updates README links/commands, removes old unsuffixed files after new builds; report build commands/exits/page counts and render/visual inspect B pages. Task reviewer fresh inspects B content/math/answer key/rubrics/layout and A preservation/renaming against instruction/plan; fix loop until no blockers/majors.
2. **Task 2: Extend checker for B + A rename; final verification.** Implementer updates `check_final_tests.py` for B-specific checks and A label/output names, removes unsuffixed references, runs all builds/checks, reports; task reviewer fresh audits checker false-pass risks and runs commands, inspects geometry/key assertions. Fix loop until clean.
3. **Final whole-branch review:** fresh reviewer verifies instruction file, plan, all scripts/PDFs/README, runs all commands, visually inspects rendered A/B pages, confirms no stale unsuffixed days1-5 refs and mock untouched. Fix and repeat until no blockers/majors.

## Definition of done

- A and B days 1-5 PDFs/keys exist at A/B names with correct titles; A content preserved; B meets full blueprint, 60/60/7, topics 1a-5b, independent/hint-free, correct answer key/rubrics, drawing space, layout clean/visual inspected.
- Comprehensive 15 pair unchanged; old unsuffixed days1-5 files/references gone; README accurate.
- All build/check commands exit 0; checker independently validates all three tests including B math, MC, rendered keys, task4 brute force, geometry, topic coverage, forbidden hints, point allocations.
- Plan review, task reviews, final whole-branch review clean of blockers/majors; no commit.
