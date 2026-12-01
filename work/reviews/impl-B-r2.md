# Review B (against plan): implementation round 2, six study guides

Reviewer B, round 2. I judge the shipped PDFs against the approved plan (`docs/superpowers/plans/2026-11-29-ti-study-guides.md`, revision 3; sections 3, 6, 7, 13 are authoritative) and against the real source material. I did not edit any project file; this review is my only write.

Inputs: `work/out/01-1a-cisla.pdf` … `06-3b-stromy.pdf`; all 18 extracted texts in `work/source-text/`; the six content markdowns in `work/content/`; the 15 PNGs in `work/figures/`; round-1 review `work/reviews/impl-B-r1.md`.

Method: PyMuPDF text and drawing extraction of all 30 pages, 130 dpi renders of all 30 pages read as images, 300 dpi crops of the suspect table cells and figure labels, full reads of 1a-1/1a-2/1a-3/1b-1/2a-2/2b-1/2b-3/3a-2/3a-3/3b-1/3b-2/3b-3 plus page renders for 1b-2/2a-1/2b-2, and targeted source-page reads for the disputed items (1a VYUKA pp. 33-36, POST p. 12; 2a PRE_READ hešování; 3b VYUKA p. 4 and pp. 55-57; 3a VYUKA pp. 9-15, 23-24, 33; 1b VYUKA selection sort).

## 1. Verdict

**REVISE.** Round 1's blocker is gone and 13 of its 13 majors are genuinely fixed (M12 and M15 only partly). The numeric backbone is clean (41/41 `verify_numbers.py` checks pass and every number I recomputed is right), the budgets are met, and all 15 figures now carry the intended insight. Two content defects remain in must-cover material:

- **B1** 2a p3 prints a bit pattern that contradicts its own sentence: `průnik M ∩ {1, 2, 11} = 01100 00000 01000`. Bubble-sorted by hand: M ∩ {1,2,11} = {1, 11}, so the first group must be `01000`. The printed `01100` also sets index 2, which is not in M. This is the exact paragraph round 1 asked for, so the fix introduced a new error.
- **B2** 1a teaches, three times, that the leading `1` of the mantissa **is** stored, while the lecture slide the plan cites (`VYUKA s. 34`) says the opposite and `VYUKA s. 35` makes it an explicit task ("uveďte, které části mantisy se při uložení v počítači podle výkladu neukládají"). Plan section 3 requires stating the disagreement when sources disagree; the plan's own line 141 is self-contradictory here, which is why the author followed POST and not the slide.

Both are two-line fixes in the markdown, plus one rebuild. Everything else is polish: five majors (contract-architecture and terminology, no wrong facts behind them) and ten minors.

## 2. Gate runs

Run from `C:\Projects\VŠE\TI`:

| Command | Result |
|---|---|
| `python work/scripts/check_guides.py` | exit 0, six rows, all `ok` |
| `python work/scripts/verify_numbers.py` | 41/41 `PASS`, exit 0 |

`check_guides.py` output (pages / words / min / badge / figures): 1a 5 / 1751 / 9.51 / 9.5 / 3; 1b 4 / 1200 / 6.50 / 6.5 / 2; 2a 5 / 1468 / 7.84 / 7.8 / 2; 2b 5 / 1410 / 7.80 / 7.8 / 3; 3a 5 / 1497 / 7.99 / 8.0 / 2; 3b 6 / 1652 / 9.01 / 8.9 / 3.

Two caveats about the gate itself, both inherited from round 1: line 43 still opens `OUT / f"{code}.pdf"` (the duplicate files `work/out/1a.pdf` … `3b.pdf`), so the shipped `01-…` files are not the ones the gate measures — they happen to be byte-identical in content, but nothing enforces that; and the checker cannot see the 2a bit-pattern error or the 1a REAL sentence, because both are semantically wrong, not format-wrong.

## 3. Scores

| Dimension | Score | Basis |
|---|---|---|
| Source coverage | 4 | Every section-7 bullet of all six topics is present and worked with numbers; one 1a bullet (REAL "first 1 not stored") is present but inverted, and 3b's use list adds five uses the sources never mention. |
| Accuracy | 3 | One wrong bit string (2a) and one claim that contradicts the lecture slide (1a). All 41 automated checks, both truth-table derivations, the QM run, the adder carry logic, all address arithmetic and every conversion I recomputed are correct. |
| Budget | 5 | Words within ±3 % of every target, pages 4-6, 15 figures with exactly 3 in 3b, 48.65 min vs 212.3 min (−77 %), 30 pages vs 455 (−93 %). |
| Figure fidelity | 4 | All 15 figures match their section-6 intent and are legible; nits: 3a-3 carries an internal title, 1b-2's `n0 = 1` label collides with its legend, 3b-1 is drawn at 62 mm and has the smallest type in the set. |
| QA | 4 | Gates green, no text outside margins, correct glyphs, real tables; but the checker still reads the duplicate filenames, leftovers remain in `work/out` and `work/figures`, and three pages are a third to a half empty. |
| Czech | 4 | Fluent, consistent vykání, correct diacritics, no calques of English syntax; terminology still drifts in four places (see M3, M7, M8, m4). |
| **Overall** | **3** | Good study material with two must-cover defects that a reader cannot detect. Not shippable as-is, but close: two edits plus a rebuild. |

## 4. Blockers

### B1 — 2a p3: the worked bitset intersection is wrong (new in round 2)

`work/out/03-2a-datove-struktury.pdf` p3, „Množina, bitset a hashovací tabulka", source `work/content/2a.md:70`:

> `P = 11111 11111 11111`, `M = 11000 00010 01100`; průnik `M ∩ {1, 2, 11} = 01100 00000 01000`.

`M = {0, 1, 8, 11, 12}`, so `M ∩ {1, 2, 11} = {1, 11}`. In five-bit groups (0-4, 5-9, 10-14) that is:

- group 0: only index 1 set → `01000`
- group 1: nothing → `00000`
- group 2: only index 11 set → `01000`

The printed first group `01100` sets indices 1 **and 2**, and index 2 is not in M — the sentence contradicts itself 12 words earlier. A student who copies this pattern into the exam answer writes a set that contains a value the guide just excluded.

**Exact fix** in `work/content/2a.md:70`: replace `průnik M ∩ {1, 2, 11} = 01100 00000 01000` with `průnik M ∩ {1, 2, 11} = 01000 00000 01000 (jen bit 1 v první pětici a bit 11 ve třetí)`. Rebuild and re-extract; add the case to `verify_numbers.py` so it cannot regress a third time.

### B2 — 1a: the REAL mantissa claim contradicts the lecture slide

`work/out/01-1a-cisla.pdf` p3 (body), p4 (Obr. 3 caption and Chyták), source `work/content/1a.md:77`, `:87`, `:101`:

> `work/content/1a.md:77` — „Mantisa je normalizovaná na `0,5..0,9999999`, takže první bit za „0,“ je vždy `1`. Ukládá se celých 23 bitů mantisy včetně této jedničky; „0,“ se neukládá."
> `work/content/1a.md:101` — „**REAL ukládá 23 bitů mantisy včetně první jedničky.** „0,“ se neukládá, ale jednička ano. Přesnost se počítá z 23 bitů, ne z 24."

The lecture says the opposite, `work/source-text/1a_cisla_a_num_dat_typy_VYUKA_BEZ_RESENI.txt` p34:

> „Mantisa" je vždy tvaru 0,1… Takže: - nula před desetinnou čárkou - desetinná čárka - jednička za desetinnou čárkou se v počítači neukládají.

and p35 turns exactly that into a task: „Nakonec uveďte, které části mantisy se při uložení v počítači **podle výkladu** neukládají." The guide's answer to that task would be marked wrong.

The course is genuinely inconsistent: `POST s. 12` says 23 mantissa bits cover `0,5..0,9999999`, which only works if the leading 1 is inside those 23 bits, and the p36 truncation example keeps it („uloží se 0,1101 … 111"). Plan line 141 carries the same contradiction, and plan section 3 says: when sources disagree, say so. The guide instead picks one side and states the other side's answer as a trap.

**Exact fix** in `work/content/1a.md` (all three places):

1. `:77` replace the last two sentences with: „Výklad (VYUKA s. 34) říká, že se neukládá nula před čárkou, čárka ani první jednička za ní; přesnost se přesto počítá z 23 bitů. Model předmětu (POST s. 12) bere 23 bitů mantisy včetně té jedničky, protože 23 bitů pokrývá `0,5..0,9999999`, a příklad se zkrácením na 23 bitů jedničku zachová. Na otázku „které části se neukládají" odpověz trojici: 0, čárka, první 1."
2. `:87` caption: drop „včetně první jedničky", keep „Ukládá se 23 bitů mantisy; nula před čárkou a čárka se neukládají." 
3. `:101` Chyták: replace with „**Na „co se neukládá" odpověz podle výkladu tři věci.** Nula před čárkou, čárka a první jednička za ní. Model předmětu přesto počítá přesnost z 23 bitů a příklad se zkrácením jedničku zachová — napiš obojí, ztratíš bod jen za jednu polovinu."

This is the one place where the plan and the source conflict; resolving it in the guide is worth more than any other content edit, because it is an explicitly rehearsed exam item.

## 5. Majors

**M1 — 1b never names the Czech term.** Source VYUKA uses „třídění přímým výběrem" 20 times; the extracted PDF contains „třídění" 0 times and heads the section „Selection sort". A student who has only the guide cannot map the slide's term onto the algorithm. Fix: heading „Selection sort (třídění přímým výběrem)" and one mention in „Co musíš umět" („zapsat třídění přímým výběrem").

**M2 — „Za 60 sekund" is prose in all six, plan §4 item 3 says „4-5 bullets".** 1a p1: three paragraphs („Číslo v jakékoli soustavě je…", „Počítač ukládá jen bity…"). 1b p1: three paragraphs. Same shape in 2a, 2b, 3a, 3b. The content is right; the shape is not. Fix: split each into 4 bullets of one sentence, keep bold lead-ins, keep the existing inline Chyták.

**M3 — badge strip shows the wrong fields.** Plan §4 item 2: „reading time, pages, number of must know items". All six print reading time, **word count**, day · **figure count**, source pages („9.5 min čtení | 1746 slov | Den 1 · 3 obrázky | místo 74 stran slídů z článku"). Reading time is right and recomputed — that part of round 1's M11 is closed. Fix: swap the second and third cells for „5 stran" and „5 bodů must-know" (or add both if the strip fits; it currently has slack).

**M4 — 3b adds five uses the sources never mention.** `work/out/06-3b-stromy.pdf` p4: „Sítě: směrovací tabulky a hledání nejkratší cesty", „Souborové systémy: adresáře a soubory jako hierarchie", „Kompilátory: abstraktní syntaktický strom a tabulka symbolů", „Grafika a hry: scéna a kvadrantový strom pro kolize", „Rozhodování: rozhodovací stromy v učení a klasifikaci". Plan line 226 lists only database uses, and none of the 127 source pages contains these. Round 1's M12 was „restore účtová hierarchie and kategorie produktů, drop the untaught ones" — the restore happened, the drop did not. Fix: keep the six database uses (index podle ID zákazníka, transakce, filtr podle rozsahu dat, účtová hierarchie, kategorie produktů, nejkratší cesta) and either cut the other five or move them behind one line „mimo předmět: souborové systémy, kompilátory, herní scény".

**M5 — 1a quiz has 8 items, contract says 5-7.** `work/out/01-1a-cisla.pdf` p5. Fix: drop Q3 (8bitový aditivní kód overlaps Q8) and Q6 (overflow is already the Chyták on p4), renumber answers; 6 items left, still covers every block.

**M6 — 2a invents a load-factor number and drops the course's spelling.** p3: „když překročí rozumnou mez (často 0,75), tabulka se zvětší" — 0,75 appears nowhere in `2a_*` sources, and the source's term is „hešovací" (12 occurrences in PRE_READ), while the guide writes „hashovací" 15 times and „hešovací" 0 times. Fix: „když poměr počtu prvků ke kapacitě překročí mez, tabulka se zvětší (přehashuje)" and use „hešovací tabulka (hash table)" at first mention, „hešovací" afterwards.

## 6. Minors

1. **3a-3 carries an in-figure title** — `work/figures/3a-3.png` prints „z pravdivostní tabulky k formule", which duplicates the caption's job (plan §6: no title inside the figure). Delete the title row and raise the boxes; the figure is 64,5 mm tall, so there is room.
2. **1b-2 label collision** — `work/figures/1b-2.png`: the annotation „n0 = 1" is drawn at the legend's top-left corner, so the subscript 0 sits on the legend frame. Move the dashed line's label to `(1, 40)` above the marker or drop it (the caption already says „od n₀ = 1").
3. **1b-2 legend plus no direct labels** — 1b-1 labels every curve at its right end and has a legend too; 1b-2 has only a legend. Pick one convention across the pair (direct labels, as 2b-3 does).
4. **3b-1 is the smallest type in the set** — 62,4 x 90 mm for a 6-node tree leaves the page's left third empty while the nodes shrink to ~7 pt effective. 100 x 90 mm still fits the 164 mm column.
5. **Half-empty pages** — 1a p4 is ~45 % blank below the last Chyták, 3b p5 ~50 % blank below the quiz, 2b p2 ~30 % below Obr. 2. Plan bans padding; moving the quiz up (1a p4) and the Tahák up (3b p5) would also save a page in 3b.
6. **Badge vs gate disagree in 3b** — badge 8.9 min, gate 9.01 min (frontmatter counts 1633 words, the PDF layer 1652). Harmless, but the badge should be computed from the same count as the gate.
7. **3b says „dokonalý binární strom"**; source VYUKA p4 says „dokonale vyvážený binární strom". Glossary-level drift, but the exam question uses the slide's word.
8. **3a says „esenciální"**; no source uses it (POST has „nezbytný" once). Keep the QM term but gloss it once: „esenciální (nutný) implikant".
9. **Leftovers and duplicate paths** — `work/out/1a.pdf` … `3b.pdf`, `work/out/test.pdf`, `work/figures/_crop1..12`, `work/figures/_page_*`, `work/figures/test.png`, `work/content/test.md`, `work/content/_smoke.md`; `work/scripts/check_guides.py:43` still resolves `OUT / f"{code}.pdf"`. Fix the path first, then remove the duplicates in the same commit so the gate provably opens the shipped files.
10. **1a p2 „Za 60 sekund" contains a Chyták box before „Co musíš umět"** — allowed, but it makes the „60 seconds" promise longer than 60 seconds of reading; the box belongs after the third paragraph of the section, not between sections.

## 7. Must-cover audit (plan §7)

Every bullet checked against the PDF text and, where a formula or figure was involved, against the source page.

| Topic | Bullets | Verdict |
|---|---|---|
| 1a | 18 | 17 present and right; REAL „first 1 not stored" inverted (B2). Spot-checks recomputed: 100101=37, 7254₈=3756, 3F9₁₆=1017, 1101011=107, 14→1110, 0,625→0,101, 1101+1011=11000, 101101011=553₈=16B₁₆, 3A₁₆=111010, 1011,101=11,625, 7254,341₈=3756,439453125, 3F9,0C=1017,046875, 10,101=2,625, 23=00010111, 7 bits for 0..100, ±23, −26/−19, −128..127, 127+1, aditivní 4/8-bit, semilog, 0,8539730E2 with the source's rounding slip flagged, division 0,2760735·10⁻¹ with „ztratí se osm číslic". The 28→23-bit truncation is right. |
| 1b | 13 | 13/13. Selection sort with Python pseudocode, n(n−1)/2, ≤n−1 swaps, [5,3,8,1]=6 comparisons; formalization grading sentence verbatim in substance; minimum algorithm n−1 comparisons; Big O c=4, n0=1; Ω/Θ; 2^50=1 125 899 906 842 624 → 35,7 mil. let; 1 µs table (1e6, ~20 µs, 1 s, ~19,9 s, ~11,6 dne, ~31 700 let); 10× faster → 10×/3,16×/2,15×/≈3,3×; 3^n and n^n in three places; seven-row class table. Only the Czech name is missing (M1). |
| 2a | 10 | 8/10 fully: static array, LSS, Python `class Prvek`, stack, queue, circular queue, hash table (Karel/Petr = 17, chaining, open addressing, O(n) worst), decision table. Bitset bullet present but the intersection answer is wrong (B1). |
| 2b | 10 | 10/10. Address arithmetic 1000+4i, A[3]=1012, CPython 0,4,8,16,24,32 with ~1/8 reserve, all operation complexities, sorted-prefix insert [1,3,5,7,2]→[1,2,3,5,7], comparison table, „when not to use", 3×4 row-/column-major 1024/1028, uses. |
| 3a | 15 | 15/15. Propositions, six connectives, 2^n rows, implication false only for 1→0, laws incl. `A→B = ¬A∨B`, syntax with „nic jiného formulí není", precedence chain, tautology/satisfiable/contradiction, DNF/KNF/UDNF/UKNF, construction rule incl. the 0→positive inversion, worked `f = x1 ∧ ¬x2` with a correct truth table and correct UKNF reduction, De Morgan, Boolean function `f:{0,1}ⁿ→{0,1}`, gates + half adder + full adder `c_out=(a∧b)∨(c_in∧(a⊕b))` with 1+1+1=11₂, ALU/multiplexer/dekoder/komparátor, QM worked Σ(0,1,2)→¬x1∨¬x2 with both implicants essential plus the `(x1∧x2)∨(x1∧¬x2)=x1` merge the plan names. |
| 3b | 13 | 13/13 on the technical bullets. Tree properties, terminology (root depth 0, height of one node 0), perfect-tree formulas with `h=log₂(n+1)−1` and „n uzlů má výšku aspoň ⌊log₂n⌋", pointer and array representation (2i+1/2i+2), all four traversals incl. explicit-stack preorder and BFS queue, BST rules/search/insert/O(h), degenerate 5-10-15-20-25 → height n−1, AVL in text only with rotations named and no figure (correct), 2-3-4 node shapes, equal leaf depth, leaf split with the middle key going up and the parent changing [10,12]→[5,10,12], **internal** 4-node split with two subtrees each way, O(log n) guarantee. Uses overreach (M4). |

## 8. Figure audit (15/15 present, plan §6)

| Figure | Intent | Result |
|---|---|---|
| 1a-1 | positional weights 3F9,0C | Correct: 768/240/9/0/0,046875 and the sum 1017,046875; negative powers clearly to the right of the comma; „váha klesá" arrow. |
| 1a-2 | −5 in 4 bits, three codes | Correct: 1101 / 1011 / 0011 with „−5 + 8 = 3". The one line that closes the round-1 gap. |
| 1a-3 | REAL 1+23+8 strip + truncation | Correct layout and correct bit counts; box widths explicitly declared „nejsou v poměru bitů" (honest); truncation panel repeats the 28→23 example. Caption carries B2's wrong sentence. |
| 1b-1 | growth curves, log y | Correct: 2^20 annotation now on the n=20 point (round-1 M4 closed), six labelled curves, direct labels at the right ends. Legend is redundant with the labels. |
| 1b-2 | 3n²+2n−5 under 4n² | Correct shape, correct crossover at n=1, shaded region labelled „zde je f(n) ≤ 4n²". Label collision (minor 2). |
| 2a-1 | array vs linked list | Correct; block layout and pointer arrows read cleanly. |
| 2a-2 | stack vs queue + circular inset | Correct: LIFO column, FIFO row with dequeued/enqueued ends, ring 0-7 with front/rear arrows and „mod 8". |
| 2b-1 | address arithmetic | Correct: 1000/1004/1008/1012 highlighted/1016, „+4 bajty za každý index". |
| 2b-2 | length 4/capacity 4 → append → 5/8 | Correct: 10-13 full, 10-14 in an 8-slot array with three empty slots, reallocation arrow, amortization line. |
| 2b-3 | row- vs column-major 3×4 | Correct: every one of the 12 cells in both panels matches `1000+(i·4+j)·4` and `1000+(j·3+i)·4`; A[1][2] highlighted at 1024 and 1028. |
| 3a-2 | gates + half adder | Correct: AND/OR/XOR/NOT shapes, XOR→součet, AND→přenos. |
| 3a-3 | UDNF/UKNF pipeline | Now correct (round-1 M2 closed): „1 0 → f = 1 → x1 ∧ ¬x2 → UDNF x1 ∧ ¬x2" with the UKNF note. Internal title (minor 1). |
| 3b-1 | tree anatomy | Correct: 10→5→{3→1, 7} and 15→12 as the left child of 15 (round-1 M1 closed), depth labels 0/1/2/3. |
| 3b-2 | BST search + degenerate chain | Correct: 11 → 3 → 7 → 10 highlighted, 14→12, and the 5-10-15-20-25 right chain. |
| 3b-3 | 2-3-4 split | Correct: 4-node [3,5,7] → 3 stays, 5 up, 7 new sibling, parent [10,12]→[5,10,12]; dashed „…" slots declared in the caption. Internal redistribution is text-only, which is the right call. |

All figure boxes are within 164 x 90 mm (max 163,6 x 90,0 mm in 3b), all images sit inside the 18/17 mm margins, and every `Obr. N` is followed by its image on the same page.

## 9. Budget audit (plan §5, §13)

| Topic | Words (target) | Δ | Pages (max 8) | Figures | Min (target) | Source pp. |
|---|---|---|---|---|---|---|
| 1a | 1751 (1700) | +3,0 % | 5 | 3 | 9,51 (9,25) | 8+36+30 = 74 |
| 1b | 1200 (1200) | 0 % | 4 | 2 | 6,50 (6,5) | 5+46+18 = 69 |
| 2a | 1468 (1450) | +1,2 % | 5 | 2 | 7,84 (7,75) | 7+33+21 = 61 |
| 2b | 1410 (1450) | −2,8 % | 5 | 3 | 7,80 (8,0) | 6+32+21 = 59 |
| 3a | 1497 (1550) | −3,4 % | 5 | 2 | 7,99 (8,25) | 8+33+24 = 65 |
| 3b | 1652 (1650) | +0,1 % | 6 | 3 | 9,01 (9,0) | 11+62+54 = 127 |
| Total | 8978 (9000) | −0,2 % | 30 (38) | 15 (15) | 48,65 (48,75) | 455 |

All within the ±5 % word tolerance, all inside 4-8 pages, all under the 10-minute cap, 3b has exactly 3 figures, and the reduction against the source estimate is 48,65 / 212,3 = 77 % (threshold 70 %). Source page counts printed in the footers match the plan's 455 total.

## 10. Round-1 items

Closed (13): B1 raw markdown on 3b p3; M1 3b leaf depths and the 12-as-right-child error; M2 3a Obr. 1; M3 1a octal grouping; M4 1b 2^50 annotation; M5 1a division worked example; M6 3b internal 4-node split; M7 2a bit strings (but see B1); M8 1a 3A₁₆; M9 1b 3^n; M10 Unicode superscripts; M11 badge formula (recomputed per figure count); M13 3b figure heights.

Partly closed (2): M12 3b use list — the two missing database uses are back, the five untaught ones remain (M4 here). M15 terminology — 1a/3b/3a improved, but 1b still has no Czech sort name, 3b still says „dokonalý", 3a still says „esenciální" without a gloss, 2a still says „hashovací".

Still open from round 1 (4): M14 invented 0,75 load factor (M6 here); M17 „Za 60 sekund" prose (M2 here); M18 checker still opens the duplicates and leftovers remain (minor 9); M19 wasted pages (minor 5). M16 (1a strawman 2^n−1) and M20 (3b minimum worst case) are effectively gone from the text.

## 11. Accuracy spot-audit of new material (round 2 additions)

Everything below was recomputed and is right: the 28→23-bit truncation and „posledních pět bitů se zahodí"; relative error 2^-24 ≈ 6·10⁻⁸; `1234,567 + 0,004321` → 1234,571 with 0,000321 lost; the QM run Σ(0,1,2) with „řádek 11 zůstane 0"; the UKNF reduction `(x1∨x2)∧(x1∨¬x2) = x1` and then `x1∧(¬x1∨¬x2) = x1∧¬x2`; the full-adder carry `(a∧b)∨(c_in∧(a⊕b))` and 1+1+1=11₂; `11₂+01₂=100₂`; the 3b array representation and the `2^31 → 31` step claim (source VYUKA p57 says exactly that); the 3b table's O(log n)/O(n) split with the „minimum is the root of this right chain" note; the 2b CPython capacity sequence and the 1/8 reserve; the 2b per-cell addresses in Obr. 3.

Two places where I checked the guide against a source slide that is itself wrong, and the guide handled it correctly: 1a flags the `0,8539739` printing slip and uses the 7-digit result; 3a's truth table for `f = x1 ∧ ¬x2` is correct (the plan's own line 207 sketch implies `f = ¬x2`, which would be a different table).

## 12. Recommendation for round 3

1. Fix B1 (`work/content/2a.md:70`), B2 (`work/content/1a.md:77`, `:87`, `:101`), M1, M4, M5, M6 — all are markdown-only.
2. M2 and M3 in the same pass: bulletise „Za 60 sekund" and swap the badge fields, which touches only the block list per guide.
3. Fix `check_guides.py:43` to open `01-…`/`06-…`, then delete the duplicate PDFs and the `_crop*`/`_page_*` leftovers.
4. Add the 2a intersection and the REAL stored-bit answer to `verify_numbers.py` / a text assertion, so the two blockers cannot come back.
5. Optional: 3a-3 title, 1b-2 label, 3b-1 width, and the half-empty pages — these are the difference between 4 and 5 on figures and QA.

With B1 and B2 fixed and a rebuild, I would ship.
