# QA notes: filled-solution variants

Task: create filled-solution versions of the three final tests (A days 1-5, B
days 1-5, full 15), with reasoning and solution steps written into the blank
tests. Deliver in order A, B, FULL; commit and push each before starting the
next. Instructions are recorded in `AGENT-INSTRUCTIONS-SOLUTION-VARIANTS.md`.

## Design summary

- Dark red `#8B0000` for solutions, reasoning, and working steps only on light
  panels `#FBF5F5` (contrast 9.29:1) or white (10.01:1).
- Python solution in a `#F8FAFC` code block with syntax colours, no red token
  colour; every palette colour has at least 4.5:1 contrast.
- BST and Huffman trees drawn in dark ink `#12314F` with original box labels
  and working space preserved.
- Blank tests, answer keys, and their builders remain untouched.
- Outputs:
  - `work/out/16-finalni-test-dny1-5-A-reseni-vyplneno.pdf`
  - `work/out/16-finalni-test-dny1-5-B-reseni-vyplneno.pdf`
  - `work/out/15-finalni-test-reseni-vyplneno.pdf`

## Round 1: independent critics (A, before commit)

Three independent critics ran on A previews: visual, product/content, and
engineering. Model route: `opencode-go/deepseek-v4.1-flash` after the `opencode`
route reported the model unavailable.

### Visual critic

Scores: hierarchy 8, contrast 9, code 9, tree 9, spacing 6, consistency 8,
print 8.

- P1 page 4: 105 mm empty frame after shortened solution.
- P1 page 1: meta line wrapped.
- P2 page 5 and 7: empty tree strips.
- P2 page 6: duplicated BFS/DFS labels, missing `a)` marker.
- P2 page 5: duplicate height/inorder text.
- P2 pages 2/3/6: sparse blank frames.
- P2 equations broke at `=`.
- P2 page 1: MC part c widow.
- P2 page 7: total-row left padding.
- P2 variant identity only in meta/footer.

Disposition: title/meta/subtitle tightened, subtitle added, answer frames
filled with reasoning tables/walkthroughs, BFS/DFS marker and duplication
fixed, duplicate BST height/inorder removed, total row padded, Huffman cost
line added.

### Product/content critic

- P1 task 4 worked example used stale `min_so_far`; wrong arithmetic.
- P1 instructions (Pokyny) paragraph dropped.
- P2 task 5 BST prompt labels replaced by generic labels.
- P2 missing explicit Huffman cost calculation.
- P2 BFS/DFS/MST solutions lacked working notes.
- P2 BFS/DFS duplicated labels/punctuation.
- P2 duplicate p5 answers (UDNF table values and BST height/inorder).
- P2 page 1 meta wrap.
- P2 A memory wording ("index" vs loop variable).
- P2 MC reasons mostly restated only the correct option.

Disposition: all fixed: correct walkthrough and trace table, Pokyny restored
verbatim, original box labels restored, Huffman cost line computed, graph
working lines added, duplicates removed, wording fixed, MC reasons now explain
the chosen option.

### Engineering critic

- P0 not delivered: no commit/push, README freshness, checker coverage, QA log.
- P0 checker had no filled-coverage checks and no protection for blank/key.
- P1 page 1 title/Pokyny/meta regressions.
- P1 task 4 walkthrough error.
- P1 fixed-height frames not overflow-validated.
- P2 hardcoded colours/widths; `id(node)` keys; non-deterministic PDF metadata.
- P2 B prose typo ("Slovník počty").
- P2 MC distractor reasons.
- P2 unused imports.

Disposition: delivery in progress for A; checker extended with filled
structure/colour/code/tree/parity/contrast checks, READMEs and QA log updated;
existing A/B blank/key PDFs and builders protected by git clean check;
layout validated by renders and bounds checks. Metadata/content fixes applied.

Measured A geometry before round 1 fixes: 7 pages 595.28 x 841.89 pt, content
x 51.0-544.3, content bottom <= 705.2, footer y 810.9-818.1, no text bbox
overlaps. Baseline hashes of existing 15 and protected A/B files unchanged.

## Round 2: fresh critics on final A

Three fresh critics ran on the rebuilt A previews; no P0 blockers in the PDF.

Visual critic scores: hierarchy 8, contrast 8, code 7, tree 9, spacing 5,
consistency 7, print readiness 9. P1: bottom whitespace on pages 2/3/6 and
inside the fixed 188 mm task 4 box, tight right padding on page 6 b), plus
minor callout padding/tree gap polish. Disposition: solution panel padding
increased (right 7 pt, top/bottom 3.2 pt); task 4 filled further with a
correctness/edge-case paragraph (blank-test one-task-per-page boxes intentionally
stay); remaining whitespace is the preserved blank answer space, not lost
content.

Product/content critic: P1 MC 1a arithmetic wording made the solution look
false; P1 MC 1c reasoning described key equality instead of hash collision;
P2 DFS working note had misplaced "(návrat)" though order was correct.
Disposition: all fixed in build data and re-rendered.

Engineering critic: no deliverable P0; P1 QA log round 2 pending, filled build
PDF timestamp made checker dirty the committed output, MC 1c reason issue.
Disposition: QA log updated; checker now snapshots the filled output, verifies
semantic stability on rebuild and restores committed bytes (same protection as
blank/key); MC wording fixed. P2 notes: fixed-frame overflow containment is
covered by rendered geometry/visual review rather than a separate box-internal
assertion; `id(node)` drawing keys left as-is (deterministic in current
lifetime); variant validation checks symbol set and costs.

## Round 3: fresh critic on B

Independent content/QA critic on the rebuilt B previews: no P0; all answers,
calculations, truth table/UDNF, BST, Huffman codes/cost, RSA, BFS/DFS/Dijkstra
and Kruskal recomputed correct; no clipping/overlap/overflow.

- P1 fixed: Huffman edge 0/1 labels were solution red instead of dark ink;
  changed `filled_solution_common.py` edge labels to dark ink (shared, so A
  was rebuilt and re-checked too).
- P1 fixed: B task 6c Kruskal working line repeated the accepted/rejected edge
  list already in the solution line; replaced with concise component insight.
- P1 addressed: task 4 fixed-height frame whitespace; added a second compact
  duplicates walkthrough `[2, 2, 2], c = 4` (result 0 -> 1 -> 3). Remaining
  lower whitespace is preserved blank-answer space in the unchanged 188 mm
  box.
- P2 left: line breaks inside long formulas; bottom whitespace on one-task
  pages 2/3/6; minor Czech wording "střed index 4"; both harmless and match
  the preserved blank layout/protected key wording.

## Round 4: fresh critic on FULL (all 12 topics)

Independent content/QA critic on the rebuilt FULL previews: no P0 and no P1.
All 8 MC items, task 2 calculations, task 3 trace/complexity, task 4
algorithm/trace/edges, task 5 truth table/UDNF/BST, task 6 BFS/DFS/Dijkstra/
Kruskal, task 7 Huffman/grammar/RSA/Aho-Corasick/NP-completeness recomputed
correct; no raw HTML, clipping, overlap, or overflow.

Fixes made before/after that pass:
- P0 fixed: FULL page 1 overflowed one MC solution onto an otherwise blank
  page 2; added compact MC item spacing for FULL only, yielding the blank
  test's 7-page layout with all task 1 content and solutions on page 1.
- P1 fixed: MC option `<sub>0</sub>` HTML leaked literally into solution 1b;
  MC solution rendering now converts simple sub tags to Unicode subscripts
  (`n₀`) and strips residual markup.
- P2 fixed: DFS solution panel now carries the item label like BFS; Huffman
  note wording `správný`; `mezi 1 a n+1`; FULL task 4 edge-case line
  (`[1,2,3] → 4`, empty → 1, all-negative → 1).
- P2 left: standard implicit conjunction in UDNF terms, monospace variable
  name `hodnoty` in plain prose; content is mathematically correct and
  consistent with the protected key.

## Automated checks

`python work/scripts/check_final_tests.py` runs structure/content/math/geometry
for 15, 16A, 16B; builds and validates expected filled variants; checks filled
page count, A4, footers, metadata, instructions, content bounds, dark-red
solution spans, MC answers/reasons, key-answer parity, task 4 code block
colours and contrast, tree ink/vector drawings, graph working text, Huffman
cost and answers; verifies blank/key builders untouched and baseline hashes.

## Commits

- Variant A: commit 3347514 "Add filled-solution variant A" on 2026-12-16,
  pushed to origin/main.
- Variant B: commit dfbe5df "Add filled-solution variant B" on 2026-12-16,
  pushed to origin/main.
- Full: commit "Add filled-solution full variant" on 2026-12-16, pushed to
  origin/main; includes shared polish and refreshed A/B outputs.
