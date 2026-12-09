# Days 4-6 guides, merged theory and final test

Date: 2026-12-09. Repo: `C:\Projects\VŠE\TI`. Author of the pipeline: earlier sessions.

## Objective

Six new Czech study guides for days 4-6 (two topics per day), extend the combined
theory PDF from 6 to 12 topics, build a 60-point final exam with answer key, and
add 6 x 10 questions to the quiz app at `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`.

The guides are the main deliverable: 6-8 pages, at least two figures each, 1500-2000
words, reading time about 9-11 minutes, same visual language as 1a-3b.

## Source inventory

Local text extracts in `work/source-text2/` (page markers `===== PAGE n =====`).

| Code | Topic | PRE_READ | VYUKA | POST | Total pages | Extract words |
|---|---|---|---|---|---|---|
| 4a | Halda a Huffman | 8 p / 1684 w | 29 p / 1094 w | 45 p / 1116 w | 82 | 3894 |
| 4b | Parsovací stromy | 8 p / 1392 w | 29 p / 1861 w | 23 p / 1432 w | 60 | 4685 |
| 5a | Grafy | 12 p / 2088 w | 18 p / 705 w | 35 p / 2009 w | 65 | 4802 |
| 5b | Modularní aritmetika a kryptografie | 8 p / 2184 w | 29 p / 1260 w | 39 p / 1782 w | 76 | 5226 |
| 6a | Fulltextové vyhledávání | 7 p / 1451 w | 48 p / 2511 w | 33 p / 1582 w | 88 | 5544 |
| 6b | Třídy složitosti | 8 p / 1654 w | 18 p / 864 w | 22 p / 1384 w | 48 | 3902 |

All six sources were read in full before writing. Key facts per topic are in the
working notes below; the guide must not contradict them.

### 4a must-know facts

- Huffman: binary prefix code; frequent characters short codes. Build by repeatedly
  merging two least frequent nodes; left edge 0, right edge 1. ABRACADABRA example:
  A 5, B 2, R 2, C 1, D 1 -> codes A 0, B 10, R 111, C 1100, D 1101; 23 bits versus
  33 bits for fixed 3-bit codes.
- Prefix code property: no codeword is a prefix of another; characters sit in leaves,
  every internal node has two children.
- Heap: binary tree, all layers full except last, last layer filled left to right,
  every node <= descendants (min-heap). Minimum at root in O(1). Insert appends at
  first free place and bubbles up; remove root moves last node to root and bubbles
  down with the smaller child. Both O(log2 n). Duplicates allowed (<=).
- Array storage, indexing from 0: children 2i+1, 2i+2, parent (i-1)//2; from 1:
  2i, 2i+1, parent i//2. Example heap [1, 3, 2, 6, 4, 5].
- Heapsort: build heap by n inserts, then n times remove root -> O(n log2 n).

### 4b must-know facts

- Syntax: is the expression written according to the rules? Semantics: what does it
  mean. Static semantics checked before run (declaration, types), dynamic at run time.
- Grammar G = (N, T, S, P) (also written (N, Sigma, P, S)): nonterminals, terminals,
  start symbol, production rules. Context-free: left side is one nonterminal.
- Parse tree: root = start symbol, internal nodes = nonterminals, leaves left-to-right
  = input string; records which productions were used. AST: simplified, operators
  inside, numbers/operands in leaves, no E/T/F helper nodes, no parentheses.
- Language vs grammar: language is the set of allowed strings, grammar generates it.
  Generation starts from S; recognition asks whether a string can be derived.
- Ambiguity: grammar E -> E+E | E*E | cislo gives two parse trees for 2+4*3, so two
  meanings. Fix: E -> E+T | T; T -> T*F | F; F -> cislo | (E), which encodes precedence.
- 2+4*3 parses as 2+(4*3); (2+4)*3 needs parentheses through F -> (E).
- Leftmost/rightmost derivation; lexer turns characters into tokens and drops spaces;
  pipeline: characters -> lexer -> tokens -> parser -> parse tree -> semantic analysis
  -> value; recursion evaluates AST.

### 5a must-know facts

- Graph G = (U, H): U vertices, H edges. Undirected edge {i,j}; directed edge (i,j).
  No loops, no multiple edges (otherwise multigraph); finite sets.
- Degree in undirected graph; in-degree and out-degree in directed graph. Sum of
  degrees = 2|H| in an undirected graph.
- Walk (sled): vertices and edges may repeat. Trail (tah): edges distinct, vertices may
  repeat. Path (cesta): vertices distinct (so edges too). Cycle: closed trail with only
  first=last vertex repeated.
- Connected undirected graph: path between every pair. Weakly connected directed:
  forgetting orientation gives a connected undirected graph. Strongly connected:
  directed path both ways between every pair. Components of connectivity.
- Subgraph, spanning subgraph (same vertices, subset of edges), articulation
  (removal increases components), bridge (edge whose removal increases components).
- Complete graph K_n, planar graph (can be drawn without crossings), K4 is planar.
- Colouring: adjacent vertices different colours; chromatic number chi(G). Clique =
  complete subgraph; clique number gamma(G) <= chi(G). Independent set: no edges
  inside; independence number alpha(G). Bipartite graph: vertices split into two
  independent sets, equivalent to 2-colouring. Matching: edges with no shared vertex;
  perfect matching covers every vertex.
- Tree = connected undirected graph without cycles; n vertices -> n-1 edges; exactly
  one path between any two vertices; removing a leaf leaves a tree; a connected graph
  has at least n-1 edges. Spanning tree = spanning subgraph that is a tree. Every
  connected graph has one.
- Representations: adjacency matrix n x n, A^k counts walks of length k, reachability
  matrix A + A^2 + ... + A^(n-1); incidence matrix n x r (undirected 1/0, directed
  1 out / -1 in). Adjacency list: array of neighbour lists, O(n+m) memory, good for
  sparse graphs.
- Traversals: BFS uses a queue, visits by levels, O(n+m); DFS uses a stack/recursion,
  goes deep, O(n+m). Both mark visited vertices.
- Shortest paths: unweighted -> BFS; non-negative weights -> Dijkstra with a priority
  queue, O((n+m) log n). MST: Kruskal sorts edges and adds those that do not create a
  cycle (union-find); Prim grows one tree with the cheapest crossing edge; both
  O(m log n).

### 5b must-know facts

- Division with remainder: n = p*q + r, 0 <= r < p; q = floor(n/p), r = n mod p.
  Negative: -31 = (-5)*7 + 4, so -31 div 7 = -5 and -31 mod 7 = 4.
- Congruence n = m (mod p) iff p | (n-m); equivalence relation (reflexive, symmetric,
  transitive). Arithmetic transfers: sums and products can be reduced mod p at every
  step. Fast exponentiation: 3^10 mod 7 = 4 via 3^2=2, 3^4=4, 3^8=2.
- GCD: gcd(m,n) = gcd(n, m mod n); gcd(m,0)=|m|. Euclid: gcd(42,12)=6; gcd(86,20)=2;
  gcd(-51,72)=3. Complexity O(1+log2(s+1)), s = min(|m|,|n|).
- Bezout: d = gcd(m,n) = s*m + t*n. Inverse m^-1 mod p exists iff gcd(m,p)=1; then
  1 = s*m + t*p gives the inverse. Examples: 3^-1 mod 7 = 5; 10^-1 mod 37 = 26
  (extended Euclid gives -11, class <-11> = 26); 6 has no inverse mod 10; 4^-1 mod 15 = 4.
- Linear congruence m*z = b (mod p): z = m^-1 * b (mod p). Example 4z = 5 (mod 7) ->
  z = 2*5 = 10 = 3 (mod 7); all z = 3 + 7k. Diophantine 4x+7y=5 -> (3+7k, -1-4k).
- RSA: p, q primes, t = p*q, r coprime to (p-1)(q-1), public key (r,t), private
  s = r^-1 mod (p-1)(q-1); encrypt K = X^r mod t, decrypt X = K^s mod t. Example
  p=11,q=13,t=143,r=7, s=103; X=38 -> K=38^7 mod 143. Breaking needs factoring t,
  believed hard; 2048+ bit t today.

### 6a must-know facts

- FSM: finite set of states Q, input alphabet X, start state, transition function
  delta: Q x X -> Q. Deterministic: one reaction per state and input. Table rows =
  states, columns = symbols.
- Acceptor adds F subset Q; accepts when it ends in F; empty word accepted iff start
  in F.
- State diagram: nodes states, edges transitions labelled by symbols; start arrow from
  outside; accepting states double circle.
- Mealy: output lambda: Q x X -> Y (depends on state and input); Moore: lambda: Q -> Y
  (depends on state only).
- Search automaton (Aho-Corasick): find all occurrences of a finite set K in one pass.
  Built from a trie of patterns plus fail links. State = longest suffix of the read text
  that is a prefix of some pattern. Missing tree edge -> follow fail link without
  consuming the symbol; at state 0 with no edge the symbol is consumed and ignored.
  Output lambda(s) reports patterns ending in s.
- Complexity O(n + l + z): n text length, l sum of pattern lengths, z occurrences.
- Example K={on, ono, oni, nic}: states 0 eps, 1 o, 2 on(out on), 3 ono(out ono),
  4 oni(out oni), 5 n, 6 ni, 7 nic(out nic); fail 2->5, 3->1, 4->6, others 0.
  Text ononic outputs on, ono, on, oni, nic.
- Example K={he,she,his,hers} with text ushers outputs she, he, hers.

### 6b must-know facts

- Decision problem: answer ANO/NE. Optimisation problem: find min/max value.
  Decision variant: "is there a solution with value at most / at least K?"
- P: decision problems solvable by a deterministic algorithm in O(n^k), k fixed
  constant independent of n. O(n^100) is still polynomial but may be useless.
- PO: optimisation analogue of P (find optimum in polynomial time). Example: maximum
  of a list in O(n).
- NP: decision problems whose YES answer has a certificate of polynomial length that
  can be verified in polynomial time. NP = nondeterministic polynomial, not
  non-polynomial. Certificate examples: Hamiltonian cycle (vertex order), clique
  (k vertices, check k(k-1)/2 pairs), colouring (colours, check every edge), SAT
  (assignment), composite number (non-trivial divisor), subset sum (subset).
- P subset of NP: a polynomial algorithm can verify by ignoring the certificate.
  Open question P = NP (Millennium Prize, 1 million USD).
- NPC: U in NP and every V in NP reduces polynomially to U. NPC contains only decision
  problems. SAT is NP-complete (Cook 1971, Levin 1973); clique, colouring, Hamiltonian
  cycle are NPC too.
- NPH: every NP problem reduces to it; need not be a decision problem. TSP
  optimisation, knapsack optimisation, maximum clique are NPH. NPC subset of NPH.
- Reduction direction: to prove U NP-complete, show U in NP and SAT <= U (a known
  NP-complete problem reduces to U), not U <= SAT.
- If one NPC problem has a polynomial algorithm, then P = NP.

## Output budget

| Code | Pages | Words | Figures | Reading time |
|---|---|---|---|---|
| 4a | 7 | 1850 | 2 (+1 if space) | ~9.8 min |
| 4b | 7 | 1800 | 2 | ~9.5 min |
| 5a | 8 | 2000 | 3 | ~10.8 min |
| 5b | 7 | 1800 | 2 | ~9.5 min |
| 6a | 8 | 1900 | 2 | ~10.0 min |
| 6b | 7 | 1700 | 3 | ~9.3 min |

Total 44 pages, 11 050 words, 14 figures, about 59 minutes. The plan is a target;
the gate allows +/-5 % words and 4-8 pages. Adjust frontmatter `words` to the actual
count before building, so the badge matches.

## Guide structure (same as 1a-3b)

Frontmatter: code, title, promise (one sentence), minutes, words, day, pages, figures,
source (PRE_READ x s. + VYUKA y s. + POST z s.), replaces.

Sections in order:

1. `## Za 60 sekund` - 3-5 bullets with the whole topic, then `> **Klíčová věta:**`.
2. `## Co musíš umět` - 4-6 bullets, counts toward the badge.
3. Four to six topic sections with worked examples, tables, figures, `###` subsections.
4. `## Chytáky` - 4-6 blockquote callouts, each one trap.
5. `## Rychlokvíz` - 6 questions.
6. `## Tahák` - 2-column table pojem | pravidlo.
7. `## Odpovědi` - answers, starts a new page.
8. `## Zdroje` - one line with the three source files and page ranges, date 9. 12. 2026.

Voice: Czech, informal "ty", short sentences, no emoji, no em dashes. Explain why, not
just what. Every abstract claim gets a concrete number or example. Do not copy slide
wording; rewrite.

## Figures

Use `work/scripts/make_figures.py` helpers (`box`, `arrow`, `_tnode`, `_tedge`, `save`).
Palette BLUE #0072B2, ORANGE #E69F00, GREEN #009E73, VERM #D55E00, GREY #8A97A5.

| Name | Content |
|---|---|
| 4a-1 | heap as tree and as array, index formulas; 6 nodes [1,3,2,6,4,5] |
| 4a-2 | Huffman tree for ABRACADABRA with weights and 0/1 edge labels |
| 4b-1 | same expression 2+4*3 as parse tree (E/T/F) and as AST side by side |
| 4b-2 | two parse trees for 2+4*3 under the ambiguous grammar, different meanings |
| 5a-1 | one graph annotated with walk/trail/path/cycle terms, or directed vs undirected |
| 5a-2 | adjacency matrix and adjacency list of the same 5-vertex graph |
| 5a-3 | BFS layers and Dijkstra/MST sketch on a weighted graph |
| 5b-1 | modular clock/classes modulo 5 and inverse pairs |
| 5b-2 | RSA schema: public key encrypts, private key decrypts, factoring barrier |
| 6a-1 | state diagram of the ticket or fan automaton with input/output labels |
| 6a-2 | trie for K={on, ono, oni, nic} with fail links and outputs |
| 6b-1 | P, NP, NPC, NPH sets for P != NP |
| 6b-2 | reduction direction SAT <= U and the two conditions for NPC |
| 6b-3 | certificate verification: candidate solution -> polynomial verifier -> ANO/NE |

Figures must be legible at 94 % of 174 mm width, no text below 7 pt equivalent, Czech
diacritics in DejaVu, and meaningful in grayscale (colour + shape/label).

## Pipeline changes

1. `check_guides.py`: add TARGETS and FILES entries for 4a-6b with the budget above;
   keep 4-8 pages and 1-5 figures hard bounds. FILES names:
   `09-4a-halda-huffman.pdf`, `10-4b-parsovaci-stromy.pdf`, `11-5a-grafy.pdf`,
   `12-5b-modularni.pdf`, `13-6a-automaty.pdf`, `14-6b-tridy.pdf`.
2. `merge_theory.py`: GUIDES extended to 12; cover text and counts updated; TOC section
   list added to `calc_data.THEORY_TOC`; assertion that TOC has 12 topics.
3. `build_final_test.py`: new script modelled on `build_test.py`, 60 points, 90 minutes,
   six tasks, answer key in a separate PDF, same fonts and footer, name/group line,
   work space boxes.
4. `verify_numbers.py`: add checks for every new numeric example (Huffman bit counts,
   heap indices, graph counts, modular/Euclid/RSA values, complexity arithmetic).
5. `README.md` and `work/out/README.md`: describe 12 guides, merged PDF, final test and
   quiz; no change history prose.
6. Quiz: append 60 questions in the app's existing JSON/JS format, no code changes if
   the data file is declarative; run its own tests/lint if present.

## Final test blueprint (60 points, 90 minutes)

| Task | Topic | Points | Form |
|---|---|---|---|
| 1 | Čísla, algoritmy, struktury (1a-3b) | 10 | 5 short answers, 2 each |
| 2 | Halda a Huffman (4a) | 10 | decode/encode + heap insert/remove trace |
| 3 | Parsovací stromy (4b) | 10 | grammar derivation + parse tree vs AST |
| 4 | Grafy (5a) | 10 | degrees/trail/path + BFS/Dijkstra or MST |
| 5 | Modularní aritmetika (5b) | 10 | Euclid + inverse + RSA decrypt |
| 6 | Automaty a třídy (6a-6b) | 10 | automaton trace + classify problems |

Answer key: point allocation per sub-step, exact results, common wrong answers.

## Timing

Target 4-5 hours of focused work. Order: figures and pipeline first after the plan
review, then guides 4a, 4b, 5a, 5b, 6a, 6b (write, build, check, fix each), then merge,
test, quiz, README. Build only the affected guide while iterating; run the full gate at
the end.

## Risks

| Risk | Mitigation |
|---|---|
| Words outside +/-5 % after layout | count with `count_words.py`, adjust before build; badge recomputed from frontmatter |
| Overflow or an empty page | check_guides OVERFLOW/EMPTY; shorten text or move a figure |
| Bad figure legibility | render page to PNG at 150 dpi and inspect |
| Source slide errors | recompute every number in verify_numbers.py; guide explains corrected values |
| Merge TOC misses a section | section names must match bold headings exactly; merge prints entry count |
| Quiz format mismatch | read the app's data file and its README before editing; run its tests |
| Scope creep | no changes to 1a-3b content beyond shared scripts and README |

## Definition of done

- `python work/scripts/make_figures.py` writes 14 new figures.
- `python work/scripts/build_guides.py` builds 12 PDFs.
- `python work/scripts/check_guides.py` prints `hard gates passed`, all 12 rows `ok`
  except allowed `words~`/`min~` warnings, no hard failure.
- `python work/scripts/verify_numbers.py` prints all checks passed.
- `python work/scripts/merge_theory.py` produces 12-topic 08 with cover and TOC.
- `python work/scripts/build_final_test.py` produces test and key, 60 points sum.
- Quiz has 60 new questions and its tests pass.
- READMEs updated; git status shows only intended files.

## Review protocol

- Round 1: plan review by two independent subagents (content completeness; pipeline and
  exam feasibility). Fix findings.
- Round 2: after 4a and 4b, review those two guides against sources and gates.
- Round 3: after all six, review cross-guide consistency, merged PDF and final test.
- Each round records findings in `work/reviews/days4-6-round-N.md` (create directory).
