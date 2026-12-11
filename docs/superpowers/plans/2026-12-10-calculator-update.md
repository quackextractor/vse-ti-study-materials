# Calculator Guide Update Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add two calculator examples to the Casio fx-991EX guide: Huffman average length/entropy and modular arithmetic.

**Architecture:** Data first. `work/scripts/calc_data.py` remains the single source for examples, key paths, screens, and practice. The checker is updated to the new expected counts before the data is added, then figures and the PDF are rebuilt. Two independent review rounds follow.

**Tech Stack:** Python 3.13, ReportLab, PyMuPDF, Pillow; Casio fx-570/991EX manual as the key-path authority.

**Spec:** `AGENT-INSTRUCTIONS-CALCULATOR-UPDATE.md`

## Global Constraints

- Keep examples 1-9, their numbering, screenshots and answers unchanged.
- Add exactly examples 10 and 11, two cases each, 2-8 steps per case.
- Do not add calculator examples for 4b, 6a or 6b.
- No `mod` key exists. No remainder function was found in the manual. Do not invent either.
- Use only keys in `KEYS`; no new key coordinates.
- Screens stay within 44 characters; guide stays 26-28 pages.
- Update both READMEs and all counts.
- Two review rounds, two reviewers each; no open blocker at ship.

## Exact values

- Huffman average: `0.4*1 + 0.2*2 + 0.25*3 + 0.15*3 = 2.0`.
- Entropy: `-(0.4*log2(0.4) + 0.2*log2(0.2) + 0.25*log2(0.25) + 0.15*log2(0.15)) = 1.903701696`.
- `3^13 = 1594323`; `1594323 / 7 = 227760.428571...`; integer part `227760`; remainder `3`.
- `2^10 = 1024`; `1024 - 1000*1 = 24`.
- Practice: average for `0.5, 0.25, 0.15, 0.1` with lengths `1,3,3,3` is `2.0`; entropy is `1.742737649`.
- Practice: `5^11 mod 13 = 8`; `7^8 mod 100 = 1`.

## Files

- Modify: `work/scripts/calc_data.py` (two examples, two practice sets).
- Modify: `work/scripts/check_calc_data.py` (golden paths, displays, counts, numeric asserts).
- Modify: `work/scripts/build_calc_pdf.py` (HOWTO, cover counts, date, sources, cheat sheet, dynamic TOC links).
- Modify: `work/scripts/check_calc_pdf.py` (counts, multi-page TOC links).
- Modify: `work/out/README.md`, `README.md` (counts).
- Create: `work/reviews/calc-update-A-r1.md`, `calc-update-B-r1.md`, `calc-update-A-r2.md`, `calc-update-B-r2.md`.

### Task 1: Raise checker expectations

- [ ] Update `check_calc_data.py` to expect 11 examples, 23 cases, 10 practice sets, `THEORY_TOC` 12 topics / 70 sections, codes `1..11`.
- [ ] Add `GOLDEN` entries for the four new cases and `expected_displays` for deterministic results.
- [ ] Add numeric asserts for both Huffman values, both modular values, and the intermediate quotient.
- [ ] Run `python work/scripts/check_calc_data.py`; expect failure on missing examples.

### Task 2: Add data for examples 10 and 11

- [ ] Example 10: `Přesná délka a entropie`; cases `Průměrná délka kódu` and `Entropie`; 3 and 6 steps; three traps.
- [ ] Example 11: `Modulární aritmetika`; cases `3^13 mod 7` and `2^10 mod 1000`; 5 and 3 steps; two traps.
- [ ] Add `PRACTICE["10"]` and `PRACTICE["11"]` with two parts each.
- [ ] Run `check_calc_data.py`; expect `OK calc data: 11 examples, 23 cases, 10 practice sets`.

### Task 3: Render and build

- [ ] Update `HOWTO` and cover text to `11 témat` / `u deseti`.
- [ ] Update date to `10. 12. 2026`, sources to `1a–6b`, and add three cheat-sheet rows.
- [ ] Make TOC link insertion scan every TOC page, not only page 2.
- [ ] Run `calc_figures.py`, `build_calc_pdf.py`, `check_calc_data.py`, `check_calc_pdf.py`, `render_pages.py`.
- [ ] Inspect new pages at 100-110 dpi; fix wraps, near-empty pages, unreadable screens.

### Task 4: Update counts and READMEs

- [ ] Update `check_calc_pdf.py` to 23 case pages, at least 33 TOC entries/links, dynamic TOC pages.
- [ ] Update `work/out/README.md` calculator row (23 cases, 11 examples, 10 practice sets, page count) and merged row if touched.
- [ ] Update top-level `README.md` calculator line with examples/practice sets and page count.
- [ ] Run both checkers; expect `OK calc data` and `OK calculator PDFs`.

### Task 5: Review round 1

- [ ] Dispatch reviewer A: reader-facing layout, real calculator action, plausible keys.
- [ ] Dispatch reviewer B: compare arithmetic and key paths to 4a/5b sources, `calc_data.py`, TOC, counts.
- [ ] Write both reports to `work/reviews/calc-update-*-r1.md`.
- [ ] Fix blockers and majors; rebuild and re-check.

### Task 6: Review round 2

- [ ] Dispatch fresh reviewer A and reviewer B on the fixed build.
- [ ] Write reports to `work/reviews/calc-update-*-r2.md`.
- [ ] Fix remaining blockers/majors; rebuild and re-check.

### Task 7: Final report

- [ ] Report pages, examples, cases, practice sets, exact values, gates, PDF paths, and the `mod`/precision limitation.
