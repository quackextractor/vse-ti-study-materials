# Review B (against plan): implementation round 1, six study guides

Reviewer B. I judge the shipped PDFs against the approved plan (`docs/superpowers/plans/2026-11-29-ti-study-guides.md`, revision 3) and against the real source material, not against the author's intent. I did not edit any deliverable; this file is my only write.

Inputs: `work/out/01-1a-cisla.pdf` … `06-3b-stromy.pdf`; all 18 extracted texts in `work/source-text/`; the original PDFs under `moodle/TI-meterial-den1..3`; the 15 PNGs in `work/figures/`.

Method: PyMuPDF text extraction of all 30 pages (with page markers), 120 dpi renders of all 30 pages read as images, 100 % reads of every figure, all six content markdowns, the gate scripts line by line, and the source pages whose text extraction scrambles formulas (1a aditivní kód/REAL, 1b selection sort, 3a QM and gates, 3b 2-3-4 split) rendered to PNG and read.

## 1. Verdict

**REVISE.** One release-blocking defect and four major factual defects. The numeric backbone is in excellent shape (41/41 automated checks pass, and every number I recomputed by hand is right), but three items teach the wrong thing on examinable material, and the plan's own "Accuracy: zero known factual errors" metric is not met.

Must fix before round 2: B1 (raw markdown on 3b p3), M1 (3b leaf depths), M2 (3a Obr. 1 teaches an invalid UDNF), M3 (1a octal grouping direction), M4 (1b 2^50 annotation). M5-M15 are round-2 polish but several are cheap.

## 2. Gate runs

Both commands, run from `C:\Projects\VŠE\TI`:

| Command | Result |
|---|---|
| `python work/scripts/check_guides.py` | exit 0, six rows, all `ok` |
| `python work/scripts/verify_numbers.py` | 41/41 `PASS`, exit 0 |

`check_guides.py` output (pages / words / minutes / figures): 1a 5 / 1682 / 9.16 / 3; 1b 4 / 1198 / 6.74 / 2; 2a 5 / 1398 / 7.74 / 2; 2b 5 / 1408 / 7.79 / 3; 3a 5 / 1479 / 8.14 / 2; 3b 6 / 1571 / 8.61 / 3.

The gate is green, but it is not the gate the plan describes. `work/scripts/check_guides.py:43` opens `OUT / f"{code}.pdf"`, i.e. `work/out/1a.pdf`, not the deliverable `work/out/01-1a-cisla.pdf`. Today the duplicates are byte-identical (MD5 `F9835E72F3743F94C14DBFC0C8F67C14` for 1a, and so on), so nothing wrong was waved through, but after any rebuild that writes only `01-*.pdf` the gate would silently validate a stale file. The script also checks none of: required headings (only `Zdroje`, line 53), `\ufffd`, `■`, "Obr. N" followed by an image, tables-not-images. Its forbidden-glyph set `[\u00b2\u00b3\u00b9\u2070-\u209f\u2080-\u208f]` (line 26) misses U+02B0/U+1D4F, which is exactly what 3b uses (M10). And line 67 computes `minutes = nwords / 200 + 0.75`, a fixed 0.75 instead of `0.25 * figures`, which is why the three two-figure guides print 0.2-0.3 min too much.

## 3. Budgets (plan section 3)

| Guide | Pages (plan / cap) | Words (plan / +5 % cap) | Figures | Printed time | Formula `w/200+0.25f` | Plan time |
|---|---|---|---|---|---|---|
| 1a | 5 / 7 | 1682 / 1785 | 3 | 9.2 | 9.16 | 9.25 |
| 1b | 4 / 5 | 1198 / 1260 | 2 | 6.7 | **6.49** | 6.5 |
| 2a | 5 / 6 | 1398 / 1522 | 2 | 7.7 | **7.49** | 7.75 |
| 2b | 5 / 6 | 1408 / 1522 | 3 | 7.8 | 7.79 | 8.0 |
| 3a | 5 / 7 | 1479 / 1627 | 2 | 8.1 | **7.90** | 8.25 |
| 3b | 6 / 7 | 1571 / 1733 | 3 | 8.6 | 8.63 | 9.0 |

All six are inside the hard 4-8 page range, inside the +5 % word cap, and under the 10 min cap. A block-level count of `work/content/*.md` gives max paragraph 118 / 82 / 125 / 111 / 113 / 98 words, so no block exceeds 150. Figures 3/2/2/3/2/3 = 15, and 3b has exactly three.

Reduction: pages 30 vs 455 = 93.4 % (gate ≥ 85 %). Time 48.1 min (printed) vs 212.3 min = 77.3 % (gate ≥ 70 %). Words 8736 vs 24818 = 64.8 %.

Two footnotes. 1b is 1198 words against the plan's 1,200 floor — two words, invisible, but strictly outside the stated band, and the checker only enforces the ceiling. The 3b badge says 1575 while the checker counts 1571; the checker strips the running header and footer, the badge does not agree with either.

## 4. Arithmetic I re-derived by hand

All of the following are correct in the PDFs and in the source; I list them because "verified" should mean verified.

- 1a: 100101₂ = 37; 7254₈ = 3756; 3F9₁₆ = 1017; 14 → 1110₂; 13 div 5 = 2, 13 mod 5 = 3; 1101₂ + 1011₂ = 11000₂ (13 + 11); 7254₁₀ → 16126₈ (check 4096 + 3072 + 64 + 16 + 6); 101101011₂ = 363 = 553₈ = 16B₁₆; 1011,101₂ = 11,625; 7254,341₈ = 3756,439453125; 3F9,0C₁₆ = 1017,046875; 0,625 → 0,101₂; ranges 0..255 / 0..65 535 / 0..4 294 967 295; 23 = 00010111; 7 bits for 0..100; ±23 sign-magnitude; −26 and −19 in two's complement; 16-bit −5; 127 + 1 → −128; aditivní 4-bit −5 → 0011, [1101] → 5, 8-bit −128 → 0000 0000, 0 → 1000 0000, +127 → 1111 1111; 753,29 = 0,75329·10³; 111,01₂ = 0,11101·2³; 1011,01₂ = 0,101101·2⁴; 0,00101001₂ = 0,101001·2⁻²; 28 → 23 bit truncation (1101 1001 1000 0100 0110 111); 12345678 + 0,87654321 stores 12345678; 1234,567 + 0,004321 stores 1234,571 (lost 0,000321); 0,3141592E4 · 0,2718281E−1 = 0,8539729843352E2 → 0,8539730E2; relative error 2⁻²⁴ ≈ 6·10⁻⁸.
- 1b: (n−1) + … + 1 = n(n−1)/2; swaps ≤ n−1; [5,3,8,1] takes 6 comparisons; 3n² + 2n − 5 ≤ 4n² for n ≥ 2 with c = 4, n0 = 1 (and f(1) = 0); n is O(n²) but not Θ(n²); 2⁵⁰ = 1 125 899 906 842 624 ≈ 1,126·10¹⁵ s ≈ 35,7 mil. let (year 3,15·10⁷ s); 10⁶ ops at 1 µs = 1 s; n² → 11,6 dne; n log₂ n → 19,9 s; n³ → ~31 700 let; 10× slower buys √10 ≈ 3,16×, ∛10 ≈ 2,15×.
- 2a: head insert `p.dalsi = zac; zac = p` is O(1) and the reversed order destroys the list; (rear + 1) % N plus a count or a reserved slot.
- 2b: 1000 + 3·4 = 1012; 0,4,8,16,24,32 and the 1/8 reserve are literally in the source; 1000 + (1·4 + 2)·4 = 1024; 1000 + (2·3 + 1)·4 = 1028; 500 + (2·3 + 1)·4 = 528.
- 3a: truth table 00→0, 01→0, 10→1, 11→0; maxterms x1∨x2, x1∨¬x2, ¬x1∨¬x2; UDNF x1∧¬x2; UKNF reduces to the same; QM example Σ(0,1,2) → ¬x1 ∨ ¬x2, both implicants essential; half adder s = x⊕y, p = x∧y; 1+1+1 → 11₂; 11₂ + 01₂ = 100₂.
- 3b: n = 2^(h+1) − 1, leaves 2^h, h = log₂(n+1) − 1; 1023 → 9, 10⁶ → 19; array 2i+1 / 2i+2 / (i−1) div 2; traversals of 7(3(1,5),10(8,12)); BST insert 6 at 11→3→7→5; search 10 has three edges; 15 nodes → h = 3, height 4 → 16 leaves.

The 1a float treatment deserves a specific note: the source slide prints a wrong sum for 12345678 + 0,87654321 (`124345678,87654321`) and a wrong rounded product (`0,8539739 E2`). The guide silently repairs the first and explicitly flags the second in the body ("Slide v tomto místě vytiskl 0,8539739; správné zaokrouhlení sedmé číslice je 0, takže používej 0,8539730."). That is the right call, and it is the single best paragraph in the set.

## 5. Defects

### B1 (blocker) — 3b p3: raw markdown header rendered in the body

**Quote (PDF p3):** `… degenerovaný má 2³¹ uzlů na cestě. | operace | vyvážený strom | degenerovaný strom |` followed by a headerless three-row table (`hledání O(log n) O(n)`, `vložení …`, `minimum …`).

**Evidence:** this is the only `|` character in all six PDFs (I scanned the codepoint stream of every page); the 120 dpi render shows it as body text on the same line as the paragraph, with the table's header row missing and the body rows starting immediately. Cause is in the source markdown, not the builder: `work/content/3b.md:90` ends the paragraph and starts the table header on one physical line, so the row splitter never sees a table.

**Fix:** put a blank line between the paragraph and `| operace | vyvážený strom | degenerovaný strom |`, rebuild, and add a regression check to `check_guides.py` for `|` in rendered text.

### M1 (major) — 3b p1 and p2: two of three leaves are given the wrong depth

**Quote (p1):** `Strom na obrázku má kořen 10 v hloubce 0, listy 1, 7 a 12 v hloubce 3, takže výška je 3.` **Quote (Obr. 1 caption, p2):** `Kořen 10 má hloubku 0, listy 1, 7 a 12 hloubku 3; výška celého stromu je 3.`

**Evidence:** `work/figures/3b-1.png` draws 10 → 5 → 3 → 1 (so 1 is at depth 3), but 10 → 5 → 7 and 10 → 15 → 12 put 7 and 12 at depth 2. Only one of the three leaves is at depth 3. The height (3) is right; the leaf depths are not. Secondary: 12 is drawn as the **right** child of 15, which contradicts the guide's own rule on p3 ("vlevo menší, vpravo větší") and the sibling figure 3b-2, where 14 carries 12 on the left.

**Fix:** change both sentences to `listy 1, 7 a 12 leží v hloubkách 3, 2 a 2, výška stromu je 3`, and redraw 12 as 15's left child. If you want the "all leaves at the bottom" look, use 10 → (5 → (3 → 1, 7 → 8), 15 → 12) and keep the sentence; as drawn it is simply false.

### M2 (major) — 3a p3, Obr. 1: the figure teaches an invalid UDNF and contradicts the table above it

**Quote (figure, `work/figures/3a-3.png`):** `ohodnocení x1 x2 / 0 0` → `řádek tabulky / f = 1` → `minterm (pro 1) / ¬x1 ∧ ¬x2` → `UDNF OR mintermů / ¬x2`. Caption: `Obr. 1. Z jednoho řádku s hodnotou 1 vznikne minterm; UDNF je OR všech takových mintermů.`

**Evidence:** the table on the same page, four lines above, says 0 0 → f = 0 with maxterm x1 ∨ x2, and the single f = 1 row is 1 0 → minterm x1 ∧ ¬x2. UDNF = x1 ∧ ¬x2, as the text below the table says. The figure therefore contradicts the table, the text, its own caption ("řádek s hodnotou 1" — it shows the 0 0 row), and the source, whose Příklad 3/4 in `3a_vyrokova_logika_POST_READING.txt` p8-12 is exactly this function (f(0,0) = 0, f(1,0) = 1) with UDNF x1∧x2′. A lone minterm cannot collapse to ¬x2: ¬x2 is 1 on 00 and 10, so it is not even a minterm of this function.

**Fix:** in `work/scripts/make_figures.py` (the 3a-3 block) set the first box to `1 0`, the minterm to `x1 ∧ ¬x2`, the UDNF box to `x1 ∧ ¬x2`, regenerate, and re-read the PNG before rebuilding.

### M3 (major) — 1a p2: the octal grouping rule points the wrong way

**Quote:** `Osmičkové a šestnáctkové převody zkracuje seskupení bitů: trojice zleva odpovídá osmičkové cifře, čtveřice šestnáctkové.`

**Evidence:** the very next clause groups the hex example from the right (`1 0110 1011`), so the sentence refutes itself inside one breath. The source imposes the other direction: `1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt` p19/p22 converts 1101011 to 153₈, which works only when you pad the left (`001 101 011`). For a 10-bit number, triads from the left put the first digit on the wrong weight. This is a conversion rule the exam tests directly.

**Fix:** `seskupuj trojice (osmičková) nebo čtveřice (šestnáctková) od nejnižšího bitu, tj. zprava, a zleva doplň nuly`.

### M4 (major) — 1b p2, Obr. 1: 2⁵⁰ is annotated onto the 2²⁰ point

**Quote (figure):** label `2⁵⁰ ≈ 1,1·10¹⁵` with an arrow that lands on the tip of the 2ⁿ curve at n = 20.

**Evidence:** at n = 20 the curve is 2²⁰ ≈ 1,05·10⁶, and the y-axis tops out at 10⁶; the label is off by nine orders of magnitude from the point it decorates. The caption (`Křivka 2n u n = 20 už přerůstá všechny polynomy`) is correct and does not need the 2⁵⁰ claim at all.

**Fix:** drop the arrow and the label, or annotate the endpoint as `2²⁰ ≈ 10⁶` and move the 2⁵⁰ sentence into the caption as text ("při n = 50 by to bylo 1,1·10¹⁵, mimo osu").

### M5 (major, cheap) — 1a p3: garbled sentence in the division paragraph, and no worked division

**Quote:** `Při dělení se mantisy dělí a exponenty odečítají. Limitem je exponent: přetečení nebo podtečení znaménka, že číslo už nejde reprezentovat.`

**Evidence:** "podtečení znaménka" is not a thing (underflow applies to the exponent), and the clause has no main verb — "přetečení nebo podtečení znaménka, že …". The contract also asks for a worked division, and the source has one (`1a…POST_READING.txt` p23-26: 0,5141117·10³ : 0,1862227·10⁵ = 0,276073593605935·10⁻¹ → stored 0,2760735·10⁻¹, "ztráta 8 platných cifer"). The guide reproduces every other float example with numbers but drops this one.

**Fix:** replace with `Při dělení se mantisy dělí a exponenty odečítají a výsledek se normalizuje. 0,5141117·10³ : 0,1862227·10⁵ = 0,276073593605935·10⁻¹; po uložení na 7 cifer 0,2760735·10⁻¹, ztratí se 8 cifer. Limitem je exponent: přetečení i podtečení znamená, že číslo už nejde reprezentovat.`

### M6 (major, content gap) — 3b p4: the internal 4-node split is missing

**Quote (guide):** the split block gives leaf split plus `když se štípne kořen, vznikne nový kořen`.

**Evidence:** the contract (section 7, 3b) and the source both require the cascade case: `3b_stromy_1.txt` p10 — `Štěpíme-li vnitřní 4-uzel, tak se mezi vzniklé uzly rozdělí nejen klíče, ale i čtyři podstromy, dva vlevo a dva vpravo.` The same page adds that a root split produces three nodes (`uzel se rozštěpí na tři uzly`), which the guide compresses to "a new root appears". That is the one part of 2-3-4 insertion a written exam asks about, and it is absent.

**Fix:** add one sentence after the leaf rule: `U vnitřního 4-uzlu se dělí i potomci: dva zůstanou vlevo, dva jdou s novým pravým bratrem; při štěpení kořene vzniknou tři uzly a nová kořenová úroveň.`

### M7 (major, content gap) — 2a p3: bitset block has no bit pattern

**Quote:** `Příklad: P = {0, …, 14} a M = {0, 1, 8, 11, 12}; průnik je bitový AND, sjednocení OR, rozdíl AND NOT a doplněk NOT.`

**Evidence:** the per-block rule (plan section 4: definition → why → worked numeric example → trap) is not met here: the reader never sees a single bit. The source supplies exactly this worked table (`2a_datove_struktury_PRE_READ.txt` p3: `index 0 … 13 / hodnota 1 1 0 0 0 0 0 0 1 0 0 1 1 0`). Note the source's own table has 14 cells for a 15-element universe — when copying it, use 15.

**Fix:** add `M = 1 1 0 0 0 0 0 0 1 0 0 1 1 0 0 (indexy 0…14)` and one computed line, e.g. `M ∩ {1, 2, 11} = 0 1 0 0 0 0 0 0 0 0 0 1 0 0 0`.

### M8 (major, contract item) — 1a: the hex → binary example is missing

**Quote:** n/a — the string `3A` does not occur anywhere in `01-1a-cisla.pdf`.

**Evidence:** the contract lists `3A₁₆ = 111010₂`, and the source asks it as item 3 of the same exercise whose items 1 and 2 the guide does cover (`1a…VYUKA_BEZ_RESENI.txt` p22: `Převeďte číslo [3A]₁₆ do dvojkové soustavy`). The guide converts binary → octal/hex and decimal → octal, but never hex → binary.

**Fix:** after `… tedy 16B₁₆` add `a naopak 3A₁₆ = 0011 1010₂ = 111010₂`.

### M9 (major, contract item) — 1b p4: 3ⁿ missing from the exponential family

**Quote (tahák):** `exponenciála | 2n, n!, nn; nepoužitelné pro velké n` (i.e. 2ⁿ, n!, nⁿ).

**Evidence:** the contract names `2^n, 3^n, n!, n^n`, and the source's hierarchy slide (`1b…POST_READING.txt` p2) contains 3ⁿ between 2ⁿ and n!. `grep` for `3^n` in `02-1b-algoritmy.pdf` returns nothing, so the omission is total, not just in the tahák.

**Fix:** `2^n, 3^n, n!, n^n` in the tahák and one clause in the body, e.g. `už 3ⁿ je pro n = 40 za hranicí`.

### M10 (major, gate rule) — 3b uses Unicode modifier letters as superscripts

**Quote (p1):** `na úrovni k je 2ᵏ uzlů, celkem n = 2⁰ + 2¹ + … + 2ʰ = 2ʰ⁺¹ − 1`; p5 and p6 repeat `2ʰ`.

**Evidence:** a full codepoint scan finds U+02B0 (six occurrences) and U+1D4F (one) in 06 only — no other PDF contains a banned glyph. Plan section 5 requires sub/superscripts to be reportlab `<sub>`/`<super>` "only"; `work/scripts/build_guides.py:116` converts `[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+` and nothing else, so `ʰ` and `ᵏ` survive as modifier letters. Visually they read correctly, but the same formula is typeset two different ways on p1 (2ʰ⁺¹ with a raised +1) and in the p6 tahák, and the checker cannot see either.

**Fix:** add `ʰ→h` and `ᵏ→k` to the conversion map (or author `2^(h+1)`, `2^(k)`), regenerate, and add U+02B0/U+1D4F to the checker's BAD set.

### M11 (major, QA) — badges disagree with the plan's own formula

**Quote:** 1b badge `6.7 min čtení`, 2a `7.7`, 3a `8.1`.

**Evidence:** 1198/200 + 0.5 = 6.49; 1398/200 + 0.5 = 7.49; 1479/200 + 0.5 = 7.90. The three-figure guides match (1a 9.16, 2b 7.79, 3b 8.63), so the badge builder adds 0.75 for two-figure guides. Same constant as `check_guides.py:67`, which is why the gate agrees with the wrong number.

**Fix:** `minutes = words / 200 + 0.25 * n_figures` in both the builder and the checker; reprint the badges.

### M12 (major, source fidelity) — 3b p4-5: the use-case list drifts off the source

**Quote:** `Databáze: ID zákazníka, vyhledání transakce, filtrování podle rozsahu dat. • Souborové systémy … • Kompilátory … • Grafika a hry … • Rozhodování …`

**Evidence:** the source list is fixed and shorter (`3b_stromy_1.txt` p1): vyhledávání zákazníků podle ID, indexování transakcí, filtrování podle data, **hierarchie účtů**, **kategorizace produktů**. The guide drops the last two — both named in the contract and both from the economics framing of the course — and adds four uses (filesystems, compilers, graphics, decision trees) that no 3b source teaches.

**Fix:** restore `hierarchie účtů` and `kategorizace produktů`; keep at most one of the added uses as `navíc`.

### M13 (major, design) — 3b: all three figures are 92 mm tall against a 90 mm cap

**Quote (plan section 5):** figures max 164 × 90 mm. Measured display boxes: 3b-1, 3b-2, 3b-3 all 163.6 × **92.0** mm.

**Evidence:** PyMuPDF image rects per page; every other guide's figures are within the cap (tallest is 2a-1 at 88.4 mm).

**Fix:** clamp `max_height=90` in the image placement for the three 3b figures.

### Minor defects and observations

- **M14 (minor) — 2a p3, invented detail:** `když překročí rozumnou mez (často 0,75)`. No 2a source mentions a load factor; the source only names chaining and open addressing. True in general, untaught here. Delete the parenthesis or write `v praxi`.
- **M15 (minor) — terminology drift:** 1b never uses `třídění přímým výběrem`, although that is the source's heading (`1b…VYUKA_BEZ_RESENI.txt` p33) and the exam's term; 2a writes `hashovací` where all 2a sources write `hešovací`; 3b writes `dokonalý binární strom` where the source writes `dokonale vyvážený`; 3a writes `esenciální` where the source (POST p23) writes `nezbytné termy`. Each costs a point on a written answer.
- **M16 (minor) — 1a p2, strawman:** `Kapacita se počítá jako 2^n hodnot, ne 2^n − 1.` Nobody claims 2ⁿ − 1 values; the sentence confuses "count of values" with "max value". Reword: `2^n hodnot; 2^n − 1 je jen nejvyšší hodnota bez znaménka`.
- **M17 (minor) — structure vs plan section 4:** badges show words + figure count + source pages, not pages + must-know count; `Za 60 sekund` is a prose paragraph, not 4-5 bullets; 3a and 3b carry an empty badge cell where 1a-2b say `místo N stran` (and 3b's omission hides the fact that its source is 127 pages).
- **M18 (minor) — gate and leftovers:** see section 2. Point the checker at `01-*.pdf`; add the four missing checks; delete `work/out/test.pdf` and the six duplicate PDFs, and the `_crop*`/`_page_*` files in `work/figures` (leftovers, not deliverables).
- **M19 (minor) — wasted pages:** 1a p5 carries only quiz answers + tahák + Zdroje and is roughly 45 % empty; 3b p6 is roughly 60 % empty. Neither is a gate violation, but the plan bans padding and 3b's last page reads as unfinished. Rebalancing 1a to 4 pages and 3b to 5 would also keep the deck's page counts closer to its own plan.
- **M20 (minor) — 3b p3, table nuance:** the leaked table's `minimum | O(log n) | O(n)` is the worst case, but the guide's own degenerate example grows rightward (5→10→15→20→25), where the minimum is the root, i.e. O(1). Add `(nejhorší případ; vpravo rostoucí řetěz má minimum v kořeni)` so the example and the table stop contradicting each other.

## 6. Closure table

Status legend: present / partial / missing. Evidence cites PDF page and the shortest decisive quote.

### 1a Čísla a numerické datové typy

| Plan item (section 7) | Status | Evidence |
|---|---|---|
| Positional polynomial, weights | present | p1 `3·16² + 15·16 + 9 = 1017`, Obr. 1 |
| div/mod identity, 13 div 5 | present | p1 `pro 13 div 5 je podíl 2 a zbytek 3` |
| Base → dec: 100101, 7254₈, 3F9 | present | p1 `100101₂ = 32 + 4 + 1 = 37` |
| Repeated division 14 → 1110 | present | p1 `14 div 2 = 7, zbytek 0 … Zbytky čteš odzadu: 1110₂` |
| 0,625 → 0,101 | present | p2 `0,625·2 = 1,25 → 1 … Výsledek 0,101₂` |
| Binary addition 1101+1011=11000 | present | p1 `Výsledek 11000₂ = 24` |
| Octal/hex shortcut, 553₈, 16B₁₆ | partial | p2 has both numbers and the example, but states the rule as `trojice zleva` (M3) |
| 3A₁₆ = 111010₂ | missing | no `3A` in the PDF (M8) |
| Fraction values (4 examples) | present | p2 `1011,101₂ = 11,625`, `7254,341₈ = 3756,439453125`, `3F9,0C₁₆ = 1017,046875` |
| 8/16/32-bit ranges, 23, 7 bits | present | p2 `0..255`, `0..4 294 967 295`, `23 je v 8 bitech 00010111`, `7 bitů nejmenší počet` |
| Sign-magnitude, two's complement, 127+1 | present | p2-3 `+23 = 0 0010111`, `−26 … 11100110`, `127 + 1 se v 8 bitech otočí na −128` |
| Aditivní kód (all five facts) | present | p2 `−5 → 3 → 0011`, `1101 je 13 − 8 = 5`, `−128 → 0000 0000`, `Kladná čísla začínají jedničkou`, `NON(kód) + 1`; Obr. 2 |
| Semilog (x = m·zᵉ, 4 examples) | present | p2-3 `753,29 = 0,75329 · 10³`, `0,00101001₂ = 0,101001 · 2⁻²` |
| REAL layout, normalization, 23 bits, truncation | present | p3 `24 bitů mantisy … 8 bitů exponentu`, `0,5 … 0,9999999`, `28 bitů` → `23 bitů`; Obr. 3 |
| Rounding (both additions) | present | p3 `12345678 + 0,87654321 … uloží jen 12345678`, `ztratí se 0,000321` |
| Multiplication, stored value, source slip | present | p3 `0,8539729843352·10²`, `0,8539730·10²`, slip flagged |
| Division | partial | p3 one garbled sentence, no numbers (M5) |

### 1b Algoritmy a výpočetní složitost

| Plan item | Status | Evidence |
|---|---|---|
| Algorithm definition | present | p1 `konečný a jednoznačný postup` |
| Formalization, syntax not penalized | present | p1 `Zápis může být pseudokód; drobné syntaktické chyby se nepenalizují` |
| Min/index, O(n), fixed count | present | p1-2 `provede n−1 porovnání`, `nejde o „nejlepší případ“` |
| Selection sort n(n−1)/2, swaps ≤ n−1 | present | p2 pseudocode + `n(n−1)/2`, `Prohození je nejvýš n−1` |
| Worked sort [5,3,8,1] | present | p2 `[1, 3, 8, 5], [1, 3, 8, 5], [1, 3, 5, 8]; celkem 3+2+1 = 6` |
| Elementary ops, worst case | present | p2 `aritmetika, přístup do pole, porovnání, přiřazení`, `Zajímá nás nejhorší případ` |
| obsahuje_7, f(n) = n | present | p2 `obsahuje_7(A, n) je f(n) = n` |
| Big O + 3n²+2n−5 ≤ 4n² | present | p2 `c = 4 … pro n ≥ 2; pro n = 1 … f(1) = 0 ≤ 4` |
| Ω/Θ, n is O(n²) not Θ | present | p2 `Ω je dolní odhad a Θ znamená oba směry`, `n je O(n2), ale není Θ(n2)`; tahák rows Ω/Θ |
| 10× input, 10× faster | present | p3 `10^k`, `√10 ≈ 3,16`, `2,15`, `log2 10 ≈ 3,3` |
| 2ⁿ, 3ⁿ, n!, nⁿ | partial | tahák `2n, n!, nn` — 3ⁿ absent (M9) |
| 2⁵⁰ numbers | present | p3 `1,126·10¹⁵`, `35,7 milionu let`, table |
| 1 µs table | present | p3 `19,9 s`, `11,6 dne`, `31 700 let` |

### 2a Datové struktury

| Plan item | Status | Evidence |
|---|---|---|
| Static array vs LSS structure | present | p1 `info`, `dalsi`, `zac`, `None` |
| O(1) head insert, O(n) search/predecessor | present | p1 `nalezení předchůdce pro smazání je O(n)` |
| Doubly / cyclic variants | present | p1 `obousměrný seznam má navíc ukazatel na předchůdce`, `Cyklický seznam nemá None` |
| Python class Prvek, references, insert order | present | p1-2 code + `p.dalsi = zac zkopíruje referenci`, reversed order warning |
| Stack LIFO + uses | present | p2 `rekurze, závorky, undo` |
| Queue FIFO + BFS | present | p2 `tisk, BFS, plánování` |
| Circular queue, mod, count/slot | present | p2 `(rear + 1) % N`, `počet prvků nebo jeden slot rezervovaný` |
| Bitset P/M + ops, worked example | partial | p3 names P and M and the operators, no bit string (M7) |
| Hash, average O(1), Karel/Petr 17 | present | p3 `h("Karel") = h("Petr") = 17` |
| Chaining / open addressing, worst O(n) | present | p3 `řetězením … otevřeným adresováním`; `nejhorší O(n)` in the body |
| dict/HashMap/unordered_map | present | p3 `v dict, HashMap a unordered_map` |
| Decision table | present | p3 real table `operace | pole | spojový seznam | hashovací tabulka` |

### 2b Pole a operace na něm

| Plan item | Status | Evidence |
|---|---|---|
| Array definition, n vs Nmax | present | p1 `n je počet uložených prvků, Nmax je kapacita` |
| adresa = base + i·s, A[3] = 1012 | present | p2 `1000 + 3·4`; Obr. 1 |
| Static vs dynamic, CPython, 1/8 | present | p2 `0, 4, 8, 16, 24, 32`, `rezervu asi 1/8` (both verbatim in source) |
| len/cap append figure | present | p2 Obr. 2 `délka 4 / kapacita 4` → `délka 5 / kapacita 8` |
| Ops table | present | p3 real table, `vložení na index k … posun n−k prvků` |
| Sorted-prefix insert O(i), save-and-shift | present | p4 code + `[1, 3, 5, 7, 2]` → `[1, 2, 3, 5, 7]` |
| Comparison table | present | p4 real table |
| When not to use | present | p4 `Kdy pole nepoužít … O(n) za posun` |
| 2D row/col major, 1024/1028 | present | p4 `(i·m + j)·s`, `(j·r + i)·s`; Obr. 3 |
| Uses | present | p5 tahák + body |

### 3a Výroková logika

| Plan item | Status | Evidence |
|---|---|---|
| Proposition, connectives table, 2ⁿ rows | present | p1 table + `Pravdivostní tabulka má 2n řádků` |
| Implication 1→0 only, XOR exactly one | present | p1 `nikdy 1 ⇒ 0`, `právě jedna je pravda` |
| Laws (De Morgan, A∨¬A, ⇒, ⇔) | present | p2 table |
| Precedence ¬ > ∧ > ∨ > ⇒ > ⇔ | present | p1 `Priorita je ¬ > ∧ > ∨ > ⇒ > ⇔` |
| Tautology / satisfiable / contradiction | present | p2 with examples A∨¬A, A∧¬A |
| DNF/KNF/UDNF/UKNF definitions | present | p2 definitions + minterm/maxterm table |
| Construction, worked f = x1∧¬x2 | partial | p3 table and text correct, but Obr. 1 on the same page contradicts them (M2) |
| De Morgan on complete conjunction | present | p2 `¬(A ∧ B ∧ C) = ¬A ∨ ¬B ∨ ¬C` |
| Boolean functions, f = ¬(x1 ⇒ x2) | present | p3 `f = x1 ∧ ¬x2 je totéž co ¬(x1 ⇒ x2)` |
| Gates, half/full adder, ALU, mux, decoder, comparator | present | p3 + Obr. 2 `s = x ⊕ y, p = x ∧ y` |
| QM: grouping, dash, primes, essential, (xy)∨(x¬y)=x | present | p3 `x1∧x2 a x1∧¬x2 … výsledek je x1`, worked Σ(0,1,2) |
| Truth table is a real table, not a figure | present | p3 five-column reportlab table |

### 3b Stromy I

| Plan item | Status | Evidence |
|---|---|---|
| Tree properties | present | p1 `právě jedna cesta … žádný cyklus` |
| Terminology, depth 0, height, one-node height 0 | present | p1 `Kořen má hloubku 0`, `Strom o jediném uzlu má výšku 0` |
| Perfect tree formulas, 1023 → 9, 10⁶ → 19, floor bound | present | p1 all present |
| Pointer and array representation | present | p2 `klic … levy, pravy`, `2i + 1`, `(i − 1) div 2` |
| Traversals incl. iterative stack, BFS, inorder sorted | present | p2 table + `Push pravé před levé` |
| Leaf depths in the figure | **missing** | p1 and Obr. 1 caption give 12 and 7 depth 3; they are at 2 (M1) |
| BST rules, insert as leaf, O(h+1) | present | p3 `6 < 11 … 6 > 5 vpravo`, `O(h + 1)` |
| Degenerate n−1, 5..25 chain | present | p3 `Vznikne řetěz výšky n − 1`; 3b-2 |
| AVL ≤ 1, rotations, O(log n) | present | p4 `rotacemi (jednoduchými nebo dvojitými)` |
| 2-3-4 node definitions, ascending, equal leaf depth | present | p4 `2-uzel: 1 klíč, 2 děti … 4-uzel: 3 klíče, 4 děti` |
| Split rule | present | p4 `levý klíč zůstane, prostřední nahoru, pravý sourozenec`; Obr. 3 |
| Internal split, four subtrees, root → three nodes | missing | not in the PDF (M6) |
| O(log₂ n), DB uses | partial | complexity present; uses drift from the source list (M12) |
| Exactly 3 figures | present | 3 embedded images, 92 mm tall (M13) |

### Structure, design, figures, QA (plan sections 4, 5, 6, 9)

| Plan item | Status | Evidence |
|---|---|---|
| Header band + badges | partial | badges carry words/figures/source pages, not pages/must-know (M17) |
| Za 60 sekund, 4-5 bullets | partial | prose paragraph in all six |
| Co musíš umět, 3-5 items | present | 5-7 bullets each |
| Core blocks: definition → why → worked → trap | present | 2-4 blocks per guide, all with numbers except 2a bitset (M7) |
| Chytáky 4-6 | present | 6 in each |
| Rychlokvíz 5-7 + separated answers | present | 5-6 questions, `Odpovědi` section |
| Tahák | present | one table per guide |
| Zdroje + date | present | page ranges match the real sources (74/69/61/59/65/127 pages) |
| Blocks ≤ 150 words | present | max 125 (2a) |
| A4, margins, DejaVu Serif | present | 0 text blocks outside 18/17 mm ± 2 mm |
| Sub/superscripts via reportlab only | partial | 3b uses U+02B0/U+1D4F (M10) |
| Figures ≤ 164 × 90 mm | partial | 3b at 92.0 mm (M13) |
| Caption `Obr. N:` states the insight | present | all 15 |
| Tables are real tables | partial | 3b p3 header leaked (B1) |
| 15 figures, 1-3 per guide | present | 3/2/2/3/2/3 |
| 3a truth table as a table | present | p3 |
| 3b exactly 3 figures | present | 3 |
| Forbidden glyphs, U+FFFD, ■ | partial | 3b U+02B0/U+1D4F; none of U+FFFD/■ |
| `Obr. N` followed by an image | present | verified page by page |
| check_guides.py exit 0 | present | exit 0, but the script checks `1a.pdf` (M18) |

## 7. Review-closure rules

The rule is "no blocker open". **Not met:** B1 is open. It is a one-line markdown fix, but until it is rebuilt the document ships with a literal table header in the body, which is precisely the kind of defect the six-guide project exists to avoid.

Majors, judged individually by the plan's rule ("a major is acceptable only with a stated reason"):

- M1 (3b leaf depths) — **not acceptable.** It contradicts the guide's own figure and teaches the exact skill listed under `Co musíš umět` ("spočítat hloubku, výšku, listy"), which the quiz then tests.
- M2 (3a Obr. 1) — **not acceptable.** It is a wrong formula in the figure that sits directly under the correct table; a student who reads the figure learns ¬x2 as the UDNF of x1∧¬x2.
- M3 (1a grouping direction) — **not acceptable.** Wrong rule for a conversion the exam asks for, and the guide's own hex example contradicts it.
- M4 (1b 2⁵⁰ annotation) — **not acceptable.** The annotation is off by nine orders of magnitude from the point it marks; a misleading figure is worse than no figure.
- M5 (division sentence) — **acceptable for one round, not for ship:** it is a language defect plus a missing worked example, not a false rule; the surrounding float content is the strongest in the set.
- M6-M9 (missing items) — **acceptable for one round:** each is an omission, no reader is taught something false, and each fix is a sentence.
- M10-M13 — **acceptable for one round:** visual/QA, no content risk.

## 8. Scores (1-5)

| Criterion | Score | Reason |
|---|---:|---|
| Source coverage | 4 | Every topic is covered at contract level; gaps are 3A₁₆ → binary, worked float division, internal 2-3-4 split, 3ⁿ, bitset bits, and a drifted use list. |
| Accuracy | 3 | 41/41 numbers verified, and the float/rounding handling is excellent, but four factual defects (M1-M4) and one garbled clause (M5) sit on examinable material. |
| Budget compliance | 5 | All six inside 4-8 pages, +5 % words, 10 min, 15 figures; 93.4 % page and 77.3 % time reduction. Only blemish is the badge constant. |
| Figure fidelity | 3 | 11 of 15 figures are exactly right (1a-1/2/3, 1b-2, 2a-1/2, 2b-1/2/3, 3a-2, 3b-2); 3a-3 is wrong, 1b-1 has a 9-order annotation error, 3b-1 has wrong leaf depths and a BST-order slip, 3b-3 omits the internal split. |
| QA gates | 3 | Both scripts exit 0, but the checker validates duplicates, misses four of its own checks, and its glyph set cannot see what 3b actually contains; one literal-markdown defect and one glyph-rule violation shipped green. |
| Czech terminology | 4 | Natural Czech, consistent "ty", decimal comma and thin-space thousands, no emoji; four drifts from the course vocabulary (M15). |
| Overall | 3 | Strong skeleton, correct arithmetic, real tables, honest citations — held at 3 by one blocker and four majors. |

## 9. Required before round 2

1. B1, M1, M2, M3, M4 fixed and each re-verified in the rendered PDF, not just in the markdown.
2. M5-M9 folded in (one sentence each).
3. M10 glyph conversion; M11 badge formula; M13 height clamp; M18 checker pointed at the deliverables with the missing checks added.
4. Regenerate all six, re-run both gates, and confirm that the gate table now includes a heading, `\ufffd`/`■`, `Obr.`→image and `|`-in-text check.

After that, this reviewer expects 4-5 across the board and a ship verdict.
