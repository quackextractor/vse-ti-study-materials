# TI study guides: six compact PDFs

Date: 2026-11-29
Status: implemented (2026-11-29); 6 PDFs delivered; implementation reviews r1-r3; final A overall 4 (revise; answers-on-own-page fixed, 3b kept at 6 pages), B overall 4 (ship).
Owner: implementer (main session)
Sources: `C:\Projects\VŠE\TI\moodle\**\*.pdf` (18 files), extracted text in `C:\Projects\VŠE\TI\work\source-text\*.txt`

Revision note: review r1 (`work/reviews/plan-A-r1.md`) scored this 25/50 and found five blockers: missing floating point/aditivní kód, missing Quine-McCluskey/selection sort/formalization, impossible reading-time math, contradictory figure gates, and a review protocol that could not catch any of it. Sections 1, 3, 6, 7, 9 and 10 are rewritten to close them. The closure table is at the end.

## 1. Goal

Replace ~3.5-4 hours of slide-and-article reading with six Czech PDF study guides, two per study day, that a student can finish in 6.5-9.3 minutes each and still answer the exam-style questions.

Success is measured, not asserted:

| Metric | Target |
|---|---|
| PDFs | exactly 6, one per topic |
| Pages per PDF | 4-8 A4, no padding to reach a floor |
| Words per PDF | 1,200-1,700 total PDF text (table in section 3) |
| Reading time per PDF | 5-10 min, computed as `words/200 + 0.25*figures`, hard cap 10 |
| Reduction vs source | >= 70 % of estimated reading time and >= 85 % of pages |
| Figures | 1-3 per PDF, only where a figure replaces at least 250 words of prose |
| Accuracy | every number recomputed; zero known factual errors |
| Retrieval | 5-7 self-test questions, answers separated from questions |
| Build | reproducible with one command; text-extractable; no missing glyphs |

Non-goals: a textbook, a slide re-typeset, a full exercise book, a web version, audio, or translation to English.

The comparator is not "all extracted text" (that includes repeated headers and slide fragments). It is the student's real cost: read the pre-read article at 200 wpm, then page through the two slide decks at ~24 s per slide. That estimate is in section 3 and is deliberately conservative; the guide must still beat it by 70 %.

Words are counted from the rendered PDF text layer, excluding the running header and footer lines. That includes headings, quiz questions, answers and the tahák, so the budget is a ceiling on everything the student sees, not just body prose. Raw word reduction is reported for context but is not a gate, because the guide deliberately absorbs slide-only exam material that the pre-read never contained; reading time is the honest comparator.

## 2. Reader and language

Reader: a VŠE student the day before the test, tired, using a phone or laptop. They know the topic exists but not the details. They need the shortest correct explanation, one worked pattern per concept, and the traps that cost points.

Language: Czech. Course terminology primary, English term once in parentheses. "Ty" in instructions. Decimal comma. No emoji. No AI filler. "Studijní příručka", not "guide".

## 3. Source map and budgets

| Day | Code | Topic | PRE words | Pages (PRE/VY/POST) | Source min* | Guide words | Pages | Figs | Guide min |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1a | Čísla a numerické datové typy | 2,040 | 8 / 36 / 30 | 36.6 | 1,700 | 7 | 3 | 9.25 |
| 1 | 1b | Algoritmy a výpočetní složitost | 1,241 | 5 / 46 / 18 | 31.8 | 1,200 | 5 | 2 | 6.5 |
| 2 | 2a | Datové struktury | 1,378 | 7 / 33 / 21 | 28.5 | 1,450 | 6 | 2 | 7.75 |
| 2 | 2b | Pole a operace na něm | 1,150 | 6 / 32 / 21 | 27.0 | 1,450 | 6 | 3 | 8.0 |
| 3 | 3a | Výroková logika | 1,929 | 8 / 33 / 24 | 32.5 | 1,550 | 7 | 2 | 8.25 |
| 3 | 3b | Stromy I | 1,898 | 11 / 62 / 54 | 55.9 | 1,650 | 7 | 3 | 9.0 |
| | | **Total** | **9,636** | **455** | **212.3** | **9,000** | **38** | **15** | **48.75** |

\* `source min = PRE words / 200 + (VYUKA pages + POST pages) * 0.4`. PRE words are whitespace counts after stripping page markers and running headers.

Totals: 9,000 vs 24,818 all-source words (64 % fewer), 48.75 vs 212.3 minutes (77 % less), 38 vs 455 pages (92 % fewer). Page targets are expected values; 4-8 is the hard range, and a guide that fits in 4 pages ships in 4.

Rules for the three variants:
- PRE_READ is authoritative for definitions and the author's examples.
- VYUKA_BEZ_RESENI is authoritative for exam emphasis, methods and worked procedures (it is what the lecturer actually taught).
- POST_READING supplies extra examples, edge cases and traps.
- When variants disagree on a number, recompute from the definition; when they disagree on scope, include the union, compressed.
- All 18 files must be read before authoring; the extracted `.txt` is reliable for prose but not for formulas (PDF extraction scrambles fraction bars and superscripts). For formula-heavy pages, read the rendered page image, not the `.txt`.

## 4. Content architecture (same for all six)

1. **Header band** - topic code, day, title, one-line promise.
2. **Badges** - reading time, pages, number of "must know" items.
3. **Za 60 sekund** - 4-5 bullets; if the student reads nothing else, this is the pass.
4. **Co musíš umět** - 3-5 observable outcomes ("vypočti", "rozhodni", "vysvětli proč").
5. **Core blocks** - 2-4 blocks, each: one-sentence definition -> why/when it breaks -> worked example with numbers -> one-line trap. 60-70 % of words.
6. **Chytáky** - 4-6 course-specific traps, each one line + the fix.
7. **Rychlokvíz** - 5-7 questions; answers in a shaded block at the end, not under each question.
8. **Tahák** - half page of formulas, ranges and decision rules; no new material.
9. **Sources** - small print, source file names and page ranges; generation date.

Each core block ends with a "volba" rule the student can apply: "Když X, použij Y, protože Z."

Blocks are capped at 150 words. A block that needs 250 words is two blocks or a table. Formulas are displayed, not buried in prose.

## 5. Design system

- A4 210 x 297 mm; margins 18 mm left/right, 17 mm top, 18 mm bottom.
- Body: DejaVu Serif 9.8 pt / 14.2 pt leading, left-aligned (no justification rivers).
- Headings: DejaVu Sans Bold. H1 21 pt, H2 13.5 pt with a 2 pt accent rule, H3 10.5 pt uppercase with letter spacing.
- Mono: DejaVu Sans Mono 8.6 pt for pseudocode, formulas and bit strings.
- Sub/superscripts: reportlab `<sub>`/`<super>` markup only. Never U+2080-U+2089, U+00B2, U+00B3, U+207F; they are the classic missing-glyph failure in these PDFs.
- Palette: ink `#17202A`, accent blue `#0B5FFF`, accent dark `#08306B`, vermillion `#D55E00`, green `#007A5E`, callout background `#F2F6FC`, warning background `#FFF4EC`, rule `#D6DEE8`.
- Header: left "TI - <topic>", right "Den <n>"; thin rule under it.
- Footer: "Studijní příručka - <code>" left, "strana X / Y" right.
- Figures: max width 164 mm, max height 90 mm, caption 8.5 pt, 2 pt space above, caption starts with "Obr. N:".
- Tables: header accent background, white bold text 8.4 pt; body 8.6 pt; zebra `#F7F9FC`; no vertical rules; 4 pt cell padding. Truth tables and complexity tables are real reportlab tables, never PNGs of tables.
- Callouts: 3 pt left border, 4 mm inner padding, small uppercase label.
- No cover page; page 1 carries content. No decorative icons, no stock images, no emoji.
- Every page must have at least 25 % whitespace; no orphan headings; no figure separated from its caption.
- Hyphenation off; URLs in small print may break at `/`.

## 6. Figure plan

Gate for every figure: it must show structure, state, quantity or address arithmetic that prose explains worse, and it must replace at least 250 words of prose. Decoration, stock art, screenshots of text and pictures of tables are out. Each figure has one message, direct labels, Okabe-Ito colours, DejaVu Sans, 220 dpi, and must survive grayscale.

| ID | Topic | Form | One message | Method |
|---|---|---|---|---|
| 1a-1 | 1a | positional weights for `3F9,0C` | every digit is a weight; fractions continue with negative powers | matplotlib rectangles + labels |
| 1a-2 | 1a | -5 in 4 bits: sign-magnitude, two's complement, aditivní kód | three codes, three different bit patterns, same number | matplotlib three-row bit boxes |
| 1a-3 | 1a | REAL layout 1+23+8 and a normalized mantissa | sign, mantissa fraction, exponent; leading 0, and first 1 are not stored | matplotlib bit strip |
| 1b-1 | 1b | growth curves n, n^2, 2^n | polynomial is manageable; 2^50 is not | matplotlib log y |
| 1b-2 | 1b | `3n^2+2n-5` under `4n^2` from n0=1 | Big O is a bounding line, not an equality | matplotlib two curves |
| 2a-1 | 2a | array vs linked list memory | contiguous gives O(1) index; pointers give O(1) head insert | matplotlib boxes + arrows |
| 2a-2 | 2a | stack vs queue with the same three elements | LIFO vs FIFO in one picture; circular queue inset | matplotlib |
| 2b-1 | 2b | address arithmetic `A[i] = base + i*s` | address is linear in the index, independent of n | matplotlib strip |
| 2b-2 | 2b | dynamic array length 4/capacity 4 (full) -> append -> length 5/capacity 8 | append is O(1) until full, then reallocation copies | matplotlib state pair |
| 2b-3 | 2b | row-major vs column-major 3x4 | the same table has two linear orders; the formula follows the order | matplotlib grid + arrow |
| 3a-1 | 3a | truth table with minterm/maxterm columns | UDNF is the true rows, UKNF is the false rows | reportlab table (counts as a table, not a figure) |
| 3a-2 | 3a | gate symbols + half adder | XOR is sum, AND is carry | matplotlib shapes |
| 3a-3 | 3a | UDNF/UKNF construction pipeline | valuation -> row -> term -> formula | matplotlib flow |
| 3b-1 | 3b | tree anatomy | root, leaf, depth, height, subtree in one labelled tree | graphviz |
| 3b-2 | 3b | BST search for 10 + degenerate chain 5-10-15-20-25 | one comparison per level; sorted insertion becomes a list | graphviz, two panels |
| 3b-3 | 3b | 2-3-4 split | left stays, middle rises, right becomes a sibling | graphviz three panels |

Total 15 figures plus one real truth table. BFS/DFS orders are a compact table, not a figure. AVL is text-only: the sources define it and mention rotations, but do not teach a rotation procedure, so a rotation figure would invent detail. If a guide exceeds 8 pages, cut the lowest-value figure (1a-1 or 3a-3) before cutting a worked example.

## 7. Per-topic content contracts

These are the non-negotiable facts and traps. The prose can change; these cannot be omitted. Page references are to the extracted `.txt`.

### 1a - Čísla a numerické datové typy (day 1, 1,700 words, 7 pages, 3 figures)

Must cover:
- Positional notation as a polynomial `a_n*z^n + ... + a_0*z^0`; bases 10, 2, 8, 16; digits A-F = 10-15.
- `div`/`mod`: `a = b*(a div b) + (a mod b)`, `0 <= a mod b < b`; 13 div 5=2, 13 mod 5=3.
- Convert to decimal: `100101_2 = 37`, `7254_8 = 3756`, `3F9_16 = 1017`; `1101011_2 = 107`.
- Convert from decimal: repeated division by the base, remainders bottom-up; 14 -> 1110; fraction by repeated multiplication by 2; `0,625_10 = 0,101_2`.
- Binary addition: `1101_2 + 1011_2 = 11000_2`; carry handling.
- Octal/hex shortcut: group 3/4 bits from the right; `101101011_2 = 553_8 = 16B_16`; `3A_16 = 111010_2`.
- Fractions use negative powers: `1011,101_2 = 11,625`, `7254,341_8 = 3756,439453125`, `3F9,0C_16 = 1017,046875`; `10,101_2 = 2,625`.
- Storage units and unsigned ranges: 8-bit 0..255, 16-bit 0..65,535, 32-bit 0..4,294,967,295; `23 = 00010111`; minimum bits for 0..100 inclusive is 7 (0..127).
- Sign-magnitude: `+23 = 0 0010111`, `-23 = 1 0010111`; two zeros (+0, -0) make compare/arithmetic ambiguous.
- Two's complement: positive binary -> invert all bits -> add 1; `-26`: `00011010 -> 11100101 -> 11100110`; `-19` -> `11101101`; 8-bit range -128..+127; 256 values; one zero; unified add/subtract; simpler CPU/compiler.
- Overflow: `127 + 1` wraps to `-128`; `-128` has no positive counterpart in 8 bits.
- Aditivní (offset/bias) code: store `a + 2^(n-1)`; 4-bit bias 8: `-5 -> 3 -> 0011`, `[1101] -> 13-8 = 5`; 8-bit bias 128, range -128..127, `-128 -> 0000 0000`, `0 -> 1000 0000`, `+127 -> 1111 1111`; positive numbers start with 1, negative with 0; opposite number = `NON(a) + 0001`.
- Semilogarithmic form: `x = m * z^e` with normalized `m` in `[0,1)`; `753,29 = 0,75329 * 10^3`; `111,01_2 = 0,11101 * 2^3`; `1011,01_2 = 0,101101 * 2^4`; `0,00101001_2 = 0,101001 * 2^-2`.
- REAL/FLOAT: 4 bytes = 32 bits; 24 bits mantissa including 1 sign bit (so 23 magnitude bits) and 8 bits exponent including 1 sign bit (7 magnitude bits, 0..127); sign 0=+, 1=-; normalized mantissa 0,5..0,9999999; base 2, leading `0,` and first `1` are not stored; 23 bits ~7-8 decimal digits; truncation example 28-bit mantissa `0,1101 1001 1000 0100 0110 1110 1001` -> 23 bits `0,1101 1001 1000 0100 0110 111`.
- Rounding: storing loses precision; addition aligns exponents, so `12345678 + 0,87654321` with 8 mantissa digits stores `12345678` and the second addend disappears; `1234,567 + 0,004321 = 1234,571321`, stored with 7 digits `0,1234571 * 10^4 = 1234,571`, lost `0,000321`.
- Multiplication: multiply mantissas, add exponents, normalize; `(0,3141592E4)*(0,2718281E-1) = 0,08539729843352E3 = 0,8539729843352E2`, stored `0,8539730E2` with 7 significant digits (the source slide prints 0,8539739; that is a rounding slip, use the 7-digit result and say so in the small print).
- Division: divide mantissas, subtract exponents; exponent overflow/underflow is the limit.

Traps: base-8 digits only 0-7; `A-F` are single digits; fraction weights are `z^-1`, not `z^1`; sign bit does not mean "negative value with the rest unchanged"; `-128` is the asymmetric edge; aditivní kód is not two's complement and its leading bit is inverted; the REAL mantissa is a fraction `0,1...`, not an integer; the exponent is stored with a sign, not as a biased value in this course's model.

### 1b - Algoritmy a výpočetní složitost (day 1, 1,200 words, 5 pages, 2 figures)

Must cover:
- Algorithm = finite, definite, effective procedure with inputs and outputs; not the same as a program; every step must be unambiguous and executable.
- Formalization is graded: pseudocode or Python with input, output, assignment, `if`, `for`/`while`; a verbal description earns only partial points; syntax errors are not penalized.
- Worked algorithm: find the minimum and its index in `A[0..n-1]`; initialize `min=A[0]`, `idx=0`, loop `i=1..n-1`, update on `<`; n-1 comparisons -> O(n).
- Selection sort: for `i=0..n-2`, find the minimum in `A[i..n-1]`, swap it to `A[i]`; comparisons `(n-1)+(n-2)+...+1 = n(n-1)/2` -> O(n^2); swaps at most n-1.
- Complexity counts elementary operations (arithmetic, array access, comparison, assignment), worst case, as a function of input size n; constants and lower terms are dropped.
- `obsahuje_7(A,n)` linear scan: f(n)=n; first-position hit is 1 operation but worst case is still n.
- Big O: exists c>0, n0 such that for all n>=n0, f(n) <= c*g(n); `3n^2+2n-5 <= 4n^2`, c=4, n0=1; lower terms vanish.
- Omega = lower bound, Theta = both; O is not "exact"; `n` is O(n^2) too, but Theta(n^2) is not.
- Polynomial growth: 10x input -> 10^k x operations; a 10x faster computer buys 10x problem size for O(n), 3.16x for O(n^2), 2x for O(n^3), and almost nothing for O(2^n).
- Exponential `2^n`, `3^n`, `n!`, `n^n` dominates any polynomial; `2^50 = 1,125,899,906,842,624` operations; at 1 op/s ~1.126e15 s ~35.7 million years; 1 year ~3.15e7 s.
- At 1 microsecond per operation, n=1,000,000: `n^2` = 1e12 µs = 1e6 s ~11.6 days; `n log2 n` with log2 1e6 ~19.93 = 1.993e7 µs ~19.9 s.
- Complexity classes table with one example each: O(1) array read, O(log n) balanced search, O(n) linear scan, O(n log n) good sort, O(n^2) selection sort, O(n^3) triple loop, O(2^n) subsets.

Traps: O is an upper bound (`n` is O(n^2) too); constants and lower terms are ignored; worst case is not average case; 10x input on n^2 is 100x, not 10x; 2^50 is ~1.1 quadrillion seconds, not million; a faster computer does not change the complexity class.

### 2a - Datové struktury (day 2, 1,450 words, 6 pages, 2 figures)

Must cover:
- Static array: contiguous, fixed Nmax, `A[i]` O(1), append/remove-last O(1), insert/delete middle O(n); wasted space when Nmax is much larger than n.
- Singly linked list (LSS): nodes scattered, each node stores `info` and `dalsi` (next), head `zac`, end `None`; grows dynamically; O(1) insert/delete at head, O(n) access/search; find-predecessor is O(n); doubly-linked and cyclic variants.
- Python representation: `class Prvek: def __init__(self, info): self.info=info; self.dalsi=None`; `self` = this object; `None` = no object/end; variables hold references, not objects; `A.dalsi = B` links; head insert order matters (`p.dalsi = zac; zac = p`), reverse order loses the list.
- Stack LIFO: push/pop/top, implemented by a static array with a top index or by an LSS at the head; uses recursion call stack, browser back, bracket validation, expression evaluation, undo.
- Queue FIFO: enqueue/dequeue, implemented by an LSS with head and tail (or a circular array); uses printer jobs, router packets, OS scheduling, BFS.
- Circular queue: modulo wrap (`rear = (rear+1) % N`) avoids wasted space; full vs empty needs a count or one reserved slot.
- Set/bitset: bit table membership O(1); union/intersection/difference/complement by bit ops; example P={0..14}, M={0,1,8,11,12}.
- Hash table: `h(key)` -> index; average O(1) search/insert/delete; collisions (Karel and Petr both 17) resolved by chaining or open addressing; worst case O(n); uses dict/HashMap/unordered_map, DB indexes, compiler symbol tables, routing.
- Decision table: access / insert / delete / memory / best use for array, linked list, hash, stack, queue.

Traps: linked-list insert is O(1) only at a known position/head; search is still O(n); hash average is not worst case; stack is not a queue; a circular queue's `front`/`rear` update uses modulo, not shifting; Python assignment copies the reference, not the node.

### 2b - Pole a operace na něm (day 2, 1,450 words, 6 pages, 3 figures)

Must cover:
- Array = linear, homogeneous, contiguous, ordered `A=(a0..a_{n-1})`, zero-based indexing, `A[i]`; `n` is the number of stored elements, `Nmax` the capacity.
- Address arithmetic `adresa(A[i]) = adresa(A[0]) + i*s`; O(1) independent of n; s is element size in bytes; example base 1000, s=4, A[3] -> 1012.
- Static vs dynamic array; CPython list capacities `0,4,8,16,24,32,...`; ~1/8 reserve; length vs capacity; `A=[10]` stores a reference, reallocation copies references, not objects.
- Operations and complexity: linear search O(n); insert at end O(1) (amortized for dynamic); insert at start O(n) (shift right); insert at k O(n); remove last O(1); remove at start/k O(n) (shift left); all update `n` and check bounds/capacity first.
- Insert into a sorted prefix `A[0..i-1]`: save `x=A[i]`, shift larger elements right, place `x`; O(i); a wrong shift order overwrites data.
- Comparison table: array direct access yes, insert slow, low overhead; linked list no direct, insert fast, high overhead; hash no direct, fast insert, medium overhead.
- When not to use: frequent middle insert/delete, unknown size with a static array.
- 2D array `A[i][j]`, r rows, m columns; row-major `adresa(A[0][0]) + (i*m+j)*s` (C/C++/Java, NumPy default); column-major `adresa(A[0][0]) + (j*r+i)*s` (Fortran/MATLAB); example 3x4, base 1000, s=4: A[1][2] -> 1000+(1*4+2)*4 = 1024 row-major, 1000+(2*3+1)*4 = 1028 column-major.
- Uses: matrices, tables, images, maps/grids, time series.

Traps: index is not the address; multiply by element size; use m (columns) in row-major, r (rows) in column-major; append is amortized O(1), middle insert is O(n); a Python list of ints stores references, so "contiguous" refers to the reference array; shifting must start from the end when inserting.

### 3a - Výroková logika (day 3, 1,550 words, 7 pages, 2 figures + truth table)

Must cover:
- Proposition = statement with a definite truth value; truth 1, false 0; commands/questions are not propositions.
- Connectives: negation, conjunction, (weak) disjunction, XOR, implication, equivalence; truth table with 2^n rows.
- Truth-table facts: implication false only for `1 -> 0`; XOR true when exactly one is true; equivalence true when equal; `A or B` true for 1,1 but `A xor B` false.
- Logical laws: double negation, De Morgan, distributivity, absorption, `A or not A = 1`, `A and not A = 0`, implication `A -> B = not A or B`, equivalence `A <-> B = (A -> B) and (B -> A)`.
- Syntax: variables and 0/1 are formulas; if alpha, beta are formulas then negation, conjunction, disjunction, XOR, implication, equivalence are formulas; nothing else; precedence `not > and > or > implies > iff`.
- Tautology (always 1), satisfiable (1 for at least one valuation; includes tautologies), contradiction (always 0); `A or not A`, `A and not A`.
- DNF = OR of ANDs; KNF = AND of ORs; UDNF = OR of complete minterms (one per true row); UKNF = AND of complete maxterms (one per false row); every formula has an equivalent UDNF and UKNF.
- Construction: build the truth table; for each true row write a minterm with a variable or its negation; OR them; for UKNF use false rows and invert the literal rule (0 -> positive, 1 -> negated); simplify with laws.
- Worked example `f = x1 and not x2`; truth table; UDNF `(not x1 and not x2) or (x1 and not x2)` = `not x2`; UKNF from the other rows.
- De Morgan: negate a complete conjunction -> complete disjunction with all literals flipped, and vice versa.
- Boolean function f:{0,1}^n -> {0,1}; formulas are Boolean functions; example `f = x1 and not x2 = not (x1 -> x2)`.
- Gates: NOT, AND, OR, XOR; circuits compose them into a half adder (sum = x XOR y, carry = x AND y), full adder, ALU, multiplexers, decoders, comparators.
- Quine-McCluskey: minimize DNF by grouping minterms that differ in exactly one bit, replacing the differing variable with `-`; repeat until no more merges; prime implicants; choose a cover (essential implicants first); example `(x and y) or (x and not y) = x`.

Traps: `A or B` is true for 1,1 but XOR is false; implication is not "cause"; `splnitelná` includes tautology; UDNF uses true rows, UKNF uses false rows; when building a maxterm, a 0 becomes a positive literal and a 1 becomes negated; QM merges only terms that differ in one bit, and `-` is a placeholder, not a third value.

### 3b - Stromy I (day 3, 1,650 words, 7 pages, 3 figures)

Must cover:
- Tree properties: one root, every other node exactly one parent, any number of children, no cycle; a path is a sequence of edges; a subtree is a node plus all descendants.
- Terminology: root, parent, child, siblings, leaf, internal node, depth (root 0), height (max depth), level; a one-node tree has height 0.
- Perfect binary tree height h: level k has `2^k` nodes; total `n = 2^(h+1)-1`; leaves `2^h`; inverse `h = log2(n+1)-1`; a tree with n nodes has height at least `floor(log2(n))`.
- Binary tree: at most two children; representation by pointers (`klic`, `info`, `levy`, `pravy`, `koren`) or by an array (children of index i at 2i+1/2i+2).
- Traversals: DFS with recursion or an explicit stack (push root; pop, process, push right then left for preorder); preorder (root, left, right), inorder (left, root, right), postorder (left, right, root); BFS with a queue, level by level; inorder of a BST is sorted.
- BST: left subtree keys strictly smaller, right strictly larger, both subtrees BST; search compares and descends, stops at None; insert as a leaf; complexity O(h+1); balanced O(log2 n); degenerate sorted insertion height n-1 -> O(n); example 5,10,15,20,25 degenerates.
- AVL: subtree heights differ by at most 1; single/double rotations after insert/delete; guaranteed O(log n); cost: more complex, frequent rebalancing.
- 2-3-4 tree: 2-node = 1 key/2 children, 3-node = 2 keys/3 children, 4-node = 3 keys/4 children; keys ascending; all leaves same depth; new keys go to leaves; split a 4-node: left key stays, middle moves to parent (new root if needed), right becomes a new sibling; split an internal 4-node also splits its four subtrees two left/two right; guarantees O(log2 n) regardless of insertion order.
- Uses in databases: customer ID lookup, transaction index, date-range filtering, account hierarchy, product categories, shortest path.

Traps: depth of root is 0, height is max depth; O(h) is not O(log n) without balance; BST duplicates need a policy (course says strictly smaller/larger); 4-node has 3 keys and 4 children, not 4 keys; split middle key goes up, not right; BFS uses a queue, DFS uses a stack; pushing left before right reverses preorder.

## 8. Architecture, stack and tasks

### Architecture

One deterministic offline pipeline: authored Markdown -> a Python parser -> ReportLab Platypus flowables -> PDF. Figures are generated once as PNGs by a separate script and referenced by path. A checker opens the finished PDFs with PyMuPDF and enforces the gates. There is no server, no browser, no network at build time, and no runtime dependency beyond Python.

Data flow:
`work/content/*.md` + `work/figures/*.png` -> `build_guides.py` -> `work/out/*.pdf` -> `check_guides.py` + `render_pages.py` -> QA.

### Tech stack

Python 3.13.2, ReportLab 5.1.2 (Platypus, TTFont, Table), PyMuPDF 1.27.2.2 (text extraction, page rendering), matplotlib 3.10.8 (charts, bit strips, grids), Graphviz `dot` 12.x (trees), DejaVu fonts from the system, PowerShell/Git Bash for commands.

### Build pipeline

New files:

| File | Purpose |
|---|---|
| `work/content/1a.md` ... `3b.md` | authored guides with frontmatter and directives |
| `work/scripts/build_guides.py` | markdown -> reportlab -> PDF, fonts, header/footer, callouts, tables, figures, sub/superscript markup |
| `work/scripts/make_figures.py` | all 15 figures, deterministic, palette and fonts fixed |
| `work/scripts/check_guides.py` | page/word/reading-time/glyph/overflow/image checks via PyMuPDF |
| `work/scripts/render_pages.py` | PDF pages -> PNG for visual QA |
| `work/figures/*.png` | generated figures |
| `work/out/01-1a-cisla.pdf` ... | final PDFs |
| `work/reviews/*.md` | plan and implementation reviews |

Markdown subset: headings `#`/`##`/`###`, paragraphs, `-` bullets, `1.` numbered, pipe tables, fenced code, inline `**bold**`, `*italic*`, `` `code` ``, images `![caption](path)`, callouts `::: key|warn|tip` ... `:::`, page break `\pagebreak`.

Frontmatter keys: `title`, `code`, `day`, `promise`, `sources`, `words` (checked), `figures` (count).

Build command: `python work/scripts/make_figures.py && python work/scripts/build_guides.py && python work/scripts/check_guides.py`.

Implementation steps:
1. Build the renderer and a 1-page smoke test with Czech text, a table, a callout, sub/superscript markup, and one figure. Fix font/metrics issues before authoring.
2. Generate figures 1a-1..1a-3 and 1b-1..1b-2; inspect at 100 %.
3. Author 1a and 1b; build; render pages; read the PDFs on screen; fix. 1a is the riskiest: verify the source pages for semilog/REAL by rendering PDF pages 30-36 of the VYUKA deck and pages 6-23 of POST. For 1b, render VYUKA pages 16-34 (selection sort is image-only) before writing the pseudocode.
4. Repeat per day: 2a/2b, then 3a/3b. For 3a, render VYUKA pages 17-33 (gates and Quine-McCluskey are image-only) before writing those blocks.
5. Run the checker; fix all hard failures.
6. Run the accuracy pass: a Python snippet recomputes every displayed number; compare with the text.
7. Render all pages to PNG and inspect for clipping, orphans, and figure/caption separation.
8. Freeze content; write `work/out/README.md` with reading times and source map.

### Task breakdown

- [ ] **Task 1: renderer and smoke test.** Files: `work/scripts/build_guides.py`, `work/content/_smoke.md`. Steps: implement Markdown subset, fonts, header/footer, callouts, tables, images, `<sub>`/`<super>`; build one page with Czech text, a 5-row table, a callout, a figure and a code block. Verify: PDF opens, diacritics render, text extracts, no glyph gaps, image is 164 mm wide, footer shows "strana 1 / 1".
- [ ] **Task 2: figures.** Files: `work/scripts/make_figures.py`, `work/figures/1a-1.png` ... `3b-3.png`. Steps: one function per figure, shared palette and fonts; graphviz via `subprocess.run(["dot", ...])`; 220 dpi; no titles inside the image (caption carries it). Verify: all 15 files exist, each <= 164 mm at 220 dpi, readable at 100 %, grayscale conversion still distinguishes series.
- [ ] **Task 3: topic 1a.** Files: `work/content/1a.md`, `work/figures/1a-*.png`. Steps: render source VYUKA pp30-36 and POST pp6-23; author the contract; build. Verify: all numeric examples recomputed; 1,700 words +/-5 %; 7 pages; 3 figures; no U+00B2.
- [ ] **Task 4: topic 1b.** Files: `work/content/1b.md`, `work/figures/1b-*.png`. Steps: render VYUKA pp16-34; author selection sort and formalization; build. Verify: selection sort pseudocode runs on a sample; 1,200 words; 5 pages; 2 figures; 2^50 and 1 µs numbers match.
- [ ] **Task 5: topics 2a and 2b.** Files: `work/content/2a.md`, `2b.md`, figures. Steps: author both; build. Verify: class/None/reference blocks compile mentally; address examples 1012/1024/1028 match; 1,450 words each; 6 pages each; 2 and 3 figures.
- [ ] **Task 6: topics 3a and 3b.** Files: `work/content/3a.md`, `3b.md`, figures. Steps: render 3a VYUKA pp17-33; author truth table as a real table; author the 2-3-4 split; build. Verify: truth table 8 rows, UDNF/UKNF example checks by enumeration; 1,550/1,650 words; 7 pages each; 2 and 3 figures.
- [ ] **Task 7: checker and accuracy pass.** Files: `work/scripts/check_guides.py`, `work/scripts/verify_numbers.py`. Steps: implement every hard gate; enumerate expected numeric results; compare. Verify: checker exits 0 on all six; deliberately break one file and confirm it exits 1 with a useful message.
- [ ] **Task 8: visual QA and release.** Files: `work/scripts/render_pages.py`, `work/out/README.md`. Steps: render 110 dpi PNGs, inspect every page for clipping/orphans/caption separation; write the README. Verify: no page has a text block in the margin, no figure is separated from its caption, README lists 38 pages and 48.75 min.

## 9. QA gates

Hard (build fails):
- 6 PDFs exist, each 4-8 pages and within its word budget from section 3 (tolerance +5 %).
- Word count is taken from the rendered PDF text layer, minus the running header and footer lines; it includes headings, quiz, answers and tahák.
- Reading time printed, computed with the formula, <= 10 min; the computed reduction against the source estimate is >= 70 %.
- No page has a text block outside the 18/17 mm margins (2 mm tolerance).
- No glyph `\ufffd`, `■`, or missing-diacritic pattern in extracted text; no U+2080-U+2089, U+00B2, U+00B3, U+207F anywhere.
- Every `Obr. N` has a following image on the same or next page; every guide has 1-3 figures, and 3b has exactly 3.
- Every guide contains the headings "Za 60 sekund", "Co musíš umět", "Chytáky", "Rychlokvíz", "Tahák".
- Truth tables and complexity tables are text/tables, not images.
- `python work/scripts/check_guides.py` exits 0.

Soft (reviewer judgement):
- A cold reader can state the five takeaways after one pass.
- No block exceeds 150 words; no section is a slide dump.
- Each figure earns its space and replaces at least 250 words.
- Czech is natural, not translated English; terms match the course.
- Self-test requires production, not recognition.

## 10. Review protocol

Plan review, 3 rounds:
- Reviewer model: `opencode-go/deepseek-v4.1-flash` (opencode provider is out of balance).
- Reviewer loads `writing-plans`, `study-guide-authoring`, `study-visuals`, and `subagent-driven-development`.
- Round 1: full critique against the rubric (goal fit, source coverage, accuracy, architecture, figures, feasibility, QA, Czech, risk, scope), at least 5 concrete issues with severity, evidence and a fix. Writes `work/reviews/plan-A-r1.md`. Done: 25/50, revise.
- Round 2: re-read the revised plan and the source sections touched by the revision; for each r1 issue state closed/open with evidence; find new issues; score 1-5 per criterion. Writes `plan-A-r2.md`. Done: 35/50, revise.
- Round 3: ship/no-ship verdict with residual risks, after verifying the r2 closure table. Writes `plan-A-r3.md`.
- The implementer fixes the plan between rounds; the reviewer never edits it.
- Closure rule: no blocker may remain open; a major may remain only with an explicit "accepted, because" line.

Implementation review, 3 rounds, two reviewers per round:
- Reviewer A ("as-is"): reads the PDFs, extracted text and rendered pages; judges clarity, accuracy, density, visual quality, Czech, exam usefulness. Writes `impl-A-rN.md`.
- Reviewer B ("against plan"): re-reads all 18 source `.txt` files, checks every item in sections 4-9 and the per-topic contracts, reports missing facts, budget violations, figure deviations, QA gaps. Writes `impl-B-rN.md`.
- Both must cite page numbers and quote text; at least 4 issues in rounds 1-2; numeric scores 1-5 per dimension; each prior issue gets closed/open with evidence.
- For formula-heavy or image-only pages (1a REAL, 1b selection sort, 3a Quine-McCluskey/gates, 3b 2-3-4 split), reviewer B renders the relevant source PDF pages to PNG and reads the images instead of trusting the scrambled `.txt`.
- The implementer fixes both sets, rebuilds, and reruns the checker before the next round.
- Round 3 is a ship/no-ship verdict; no new scope is allowed at that point, only fixes to blockers.

## 11. Risks and decisions

| Risk | Mitigation |
|---|---|
| Reportlab Czech font/diacritics | DejaVu TTF embedded; smoke test before authoring; text extraction check |
| Sub/superscript glyph gaps | `<sub>`/`<super>` markup; grep for U+2080-U+2089/U+00B2/U+00B3/U+207F in the checker |
| Figures too dense at 164 mm | max 90 mm height, 9 pt minimum, inspect at 100 %; split or cut |
| 1a scope explosion (floating point + codes) | 1,700-word cap; explain the pattern, one worked operation each; derivations cut |
| Content becomes a slide dump | 150-word block cap; per-topic contracts; reviewer A checks |
| Over-compression loses exam facts | per-topic "must cover" list; reviewer B re-reads all sources; per-guide word/page budgets |
| Hallucinated numbers | Python recomputation; every number traceable to source or arithmetic |
| Reportlab table overflow | column width budget in the renderer; render and inspect every table |
| Formula extraction is soup | render source PDF pages for formula-heavy sections; read the image |
| Review rubber-stamping | evidence requirement, numeric scores, two independent reviewers, closure rule |

Decisions:
- Use reportlab, not a browser, to avoid Windows Hello/browser risk and keep the build deterministic.
- One PDF per topic, not one per day: the user asked for 6, and separate files are easier to navigate.
- No cover page: the first page must teach.
- Czech only: the course and the exam are Czech; English terms appear once.
- Keep the source page references only in the final small print, not inline, to protect reading flow.
- Include aditivní kód and floating point even though they lengthen 1a: the lecturer taught them and the review found them missing.

## 12. Definition of done

- Six PDFs in `work/out/`, each passing the hard gates.
- A `work/out/README.md` with reading times and the source map.
- Three plan reviews and six implementation reviews on disk, each with a resolved verdict and closed/open status for every prior issue.
- No open critical or major issue in the final review round.
- The user can open any PDF and finish it in under 10 minutes.

## 13. Closure of plan review r1

| r1 issue | Fix in this revision |
|---|---|
| 1a missing floating point and aditivní kód | Added both to the 1a contract, including REAL layout, normalization, rounding, add/mul/div, offset code examples; 1a budget is 1,700 words / 7 pages / 3 figures. |
| 3a missing Quine-McCluskey and gates; 1b missing selection sort and formalization | Added QM steps and half adder to 3a; added selection sort pseudocode/complexity and the formalization rules to 1b; added a 1 µs worked example. |
| Reading-time math impossible; page floor; inflated source counts | Reading time is now 6.5-9.3 min at 1,200-1,700 words; page floor removed; source words recounted from the `.txt` with page markers and headers stripped; source minutes computed by formula; totals 212.3 -> 48.75 min. |
| Figure policy contradictions | Removed the ">= 2 images" gate; added a "figure must replace >= 250 words" gate; 1b gets 2 figures; 3a truth table is a real table; 3b has exactly 3 figures; per-guide figure counts in section 3. |
| Review protocol cannot catch slop | Reviewer B must re-read all 18 sources; formula pages are checked as rendered images; every issue gets a severity, evidence and closure status; numeric scores per dimension; explicit closure rule. |

## 14. Closure of plan review r2

| r2 issue | Fix in this revision |
|---|---|
| Budget arithmetic did not add up | Recomputed from the per-guide table: 9,000 words, 38 pages, 15 figures, 48.75 min for six guides; each guide is 6.5-9.3 min at 200 words/min; section 3 shows the sum row. |
| 5-page floor contradicted 1,200-word guides | Floor removed. Guides are 4-8 pages, with per-guide targets from the layout estimate of 260-300 rendered words per page. |
| "Word count" was undefined | Defined as the rendered PDF text layer minus running header and footer, including headings, quiz, answers and tahák; enforced by `check_guides.py` with +5 % tolerance. |
| Image-only source items were in the contract but not in the workflow | Added mandatory renders: 1a VYUKA pp30-36 and POST pp6-23; 1b VYUKA pp16-34; 3a VYUKA pp17-33. Reviewer B must render and read these pages, not the `.txt`. |
| 2b-2, 3b AVL and 1a rounding deviated from the sources | 2b-2 now shows length 4/capacity 4 -> append -> length 5/capacity 8; the AVL rotation figure is removed because the sources define AVL but do not teach rotation (3b has 3 figures); 1a multiplication now stores 0,8539730E2 and notes the source slide's 0,8539739 as a rounding slip. |

## 15. Closure of plan review r3

| r3 issue | Fix in this revision |
|---|---|
| Octal/hex example was wrong after the r2 edit | Restored `101101011_2 = 553_8 = 16B_16`; `verify_numbers.py` will parse the literal from the guide and recompute it instead of comparing against a second hard-coded value. |
| Section 7 headings contradicted section 3 | 1b is 1,200 words / 5 pages; 2a and 2b are 1,450 words / 6 pages each; all six headings now match the budget table and tasks 3-6. |
| Stale wording in the intro, risk table and r2 closure | Intro says 6.5-9.3 minutes; risk row says "per-guide word/page budgets"; r2 closure no longer adds a nonexistent quiz term; status line says revision 3. |
