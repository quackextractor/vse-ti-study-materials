# Filled solution PDF variants plan

Date: 2026-12-16
Instructions: `AGENT-INSTRUCTIONS-SOLUTION-VARIANTS.md` (local, gitignored).
User request ref: m01902.

## Goal

Add a new filled-solution PDF for each final test, in this order: days 1-5 A,
days 1-5 B, comprehensive final test 15. Each PDF is the existing blank test
page-for-page (same questions, options, tables, boxes, task-per-page layout)
with model answers, reasoning and solution steps filled into the answer spaces
in dark red. MC items get the correct choice plus a one-line reason.
Code is shown in a syntax-coloured code block, not red. Tree drawings stay in
dark ink for readability; surrounding solution labels/notes are dark red.
Existing blank tests and answer-key PDFs remain unchanged.

## Approach

- Add `work/scripts/filled_solution_common.py`: dark-red palette, solution
  paragraph/panel helpers, filled header, syntax-coloured Python block
  (`tokenize` + `XPreformatted`), filled truth/Huffman tables, contained
  solution box, and ReportLab tree drawings (BST + Huffman) in dark ink.
- Add `work/scripts/build_filled_solutions.py`: imports META/TASKS from the
  existing builders (no edits to them), defines MC reasoning and approach
  metadata per variant, renders each filled variant with one task per page,
  and accepts a variant argument so outputs can be produced sequentially.
- Sequential delivery: A build + visual QA/critics/fixes + commit/push; then
  B; then 15. Commit and push after each variant. No questions to user.
- Update `README.md`, `work/out/README.md`, and `check_final_tests.py`
  (adds checks for new filled PDFs, dark-red solution spans, syntax-colour
  spans, dark-ink trees, page count 7, preserved baseline hashes, stale refs).

## Design iteration pipeline (PDF adaptation)

1. Render every page at 110 dpi to `work/tmp/filled-preview/` and inspect.
2. Round 1: three fresh independent critic subagents in parallel (visual,
   product/content, engineering), returning P0/P1/P2 findings with page refs;
   critics do not edit files. Fix all P0/P1, rebuild, re-render.
3. Round 2: rerun three critics on the fixed render focusing on regressions
   and weakest page; fix all P0/P1; verify contrast (dark red on panel/paper,
   syntax token colours on code background), grayscale readability, no
   clipping/overlap, page count 7, answer parity with existing key/test data.
4. Pass log: `docs/qa-notes-filled-solutions.md` records critics, findings,
   dispositions, checks, commit hashes.

## Acceptance per variant

- Output exists at `work/out/<variant>-reseni-vyplneno.pdf`, 7 pages, A4,
  same task per page and same question text/options/tables/boxes as blank.
- All solution text rendered in dark red; MC items include correct choice and
  reasoning; code block is syntax-coloured with no red tokens; trees drawn in
  dark ink with dark-red solution labels; no clipping/overlap; readable print.
- Automated checks pass (`python work/scripts/check_final_tests.py` plus
  focused filled-solution checks), blank/key PDF hashes unchanged, README
  links updated. Commit and push before starting next variant.
