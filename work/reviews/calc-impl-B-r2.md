# Implementation review B, round 2: kalkulačka + teorie PDFs

Reviewer B, 2026-11-30. Read-only review against
`docs/superpowers/plans/2026-11-30-calculator-pdf.md` (rev. 3) and
`docs/superpowers/plans/2026-11-29-ti-study-guides.md`.

Snapshots (workspace was being rebuilt during review, so everything below is
tied to frozen copies):

- PDF1 `%TEMP%\opencode\b2\p1.pdf`, 24 pages, 17 719 295 B, MD5 `644B7895F35B7DE508560E97203792D0`,
  build 13:07:57. Live file changed again at 13:09:58.
- PDF2 `%TEMP%\opencode\b2\p2.pdf`, 38 pages, 1 589 023 B, MD5 `AE4D805F691BCE1B0F6C29E6D5766B46`,
  build 12:55:49.

## Verdict: REVISE, 42/50

Blocker 1: `work/scripts/check_calc_data.py` fails (gate red).
Blocker 2: PDF1 p23 answer key for exercise E1 is scrambled and partly wrong.

| Area | Score |
|---|---|
| Plan conformance | 7/15 |
| Correctness | 12/15 |
| Figure fidelity | 7/10 |
| TOC / navigation | 7/8 |
| Layout | 5/6 |
| Czech | 4/6 |

## Actual checker output

`python work/scripts/check_calc_pdf.py`:

```
PDF1 (24, 34, 34, 18, {})
PDF2 (38, 39, {})
OK calculator PDFs
```

`python work/scripts/check_calc_data.py`:

```
FAIL calc data: n^2 pro n = 10^6, 1 µs/op
Traceback (most recent call last):
  ...
AssertionError
```

at `work/scripts/check_calc_data.py:84`, `assert case.label in GOLDEN, case.label`.
Cause: `work/scripts/calc_data.py:322` labels the case `n^2 pro n = 10^6, 1 µs/op`
(ASCII caret) while `work/scripts/check_calc_data.py:20` keys the golden entry as
`n² pro n = 10^6, 1 µs/op` (superscript). The same superscript label is used at
`check_calc_data.py:103-104`, so that check would fail next. Not a PDF defect,
but the build's data gate does not pass and was reported as passing.

`check_calc_pdf.py` is too weak to support "OK": it asserts `len(toc) >= 30`
(not 34), `>= 30` links (not 34), only that link targets are in the outline
target set (not that the printed number equals the target), and never asserts
24 pages. `work/scripts/check_merged_pdf.py` is a 342-byte stub.

## Blockers

1. **p23 answer key, exercise E1 broken.** The three E1 answers are spliced:
   - E1-1 answer followed by the E1-1 path "MENU 3, HEX, 2F7 =, DEC";
   - E1-2 answer `110100_2 = 34_16` followed by `pak BIN. Součet: BIN, 11101 + 10111 =, HEX. B je °' ".`
     (that is E1-1 part 2 + E1-2 path + E1-3 answer);
   - E1-3 shown as `°' " (klávesa B)"`.

   Root cause: `Exercise.answer_steps` is split on `"; "` into three chunks at
   `work/scripts/calc_data.py:462`; chunk 2 is overloaded with both the
   conversion continuation and the following exercise. E2/E3 pair correctly.
   Fix: restructure E1 into per-part `(answer, steps)` pairs, not one
   semicolon string; assert in `check_calc_data.py` that E1 has three answers
   and that 1c contains `°' "` and `B`.

2. **`check_calc_data.py` fails** (see output above). Fix the label mismatch
   (prefer one canonical `n^2` spelling in both files) and rerun; the gate must
   be green before shipping.

## Majors

1. **PDF1 p4/p5: family 1 order and labels contradict the plan.** Plan §4.1
   lists 14→bin first and §3.5 names it `1a-1`; the PDF prints 3F9 as `1-1`
   (p4) and 14→bin as `1-2` (p5). Either reorder the two cases or amend the
   plan; currently "all 18 cases in the plan's order" is not met.
2. **PDF1 p11-p14: exact vs display values are not distinguished.** `Výsledek:`
   shows only the display string (e.g. `1.125899907×10^15`) for 2^50, 3^40,
   50!, 2^40. The exact integers (`1 125 899 906 842 624`,
   `12 157 665 459 056 928 801`,
   `30 414 093 201 713 378 043 612 608 166 064 768 844 377 641 568 960 512 000 000 000 000`,
   `1 099 511 627 776`) never appear in Part 1. Add a second line
   `Přesně: …` (only where the exact value fits) or state explicitly that the
   display is rounded. This is the difference the guide exists to teach.
3. **PDF1 p12: "Výsledek; 19 číslic" is false.** 3^40 =
   12 157 665 459 056 928 801 has **20** digits; the display
   `1.215766546×10^19` is a 10-digit mantissa. Fix the "Proč" cell
   (`work/scripts/calc_data.py:282`) to "20 číslic; displej ukáže 10 platných".
4. **PDF1 p3 does not implement the promised "Jak číst" page.** §4.1 asks for
   key groups 1-8, a screen legend and a Base-N warning. Actual page has three
   paragraphs, a 10-row key table, a stale ringed photo and one caption. No
   numbered groups, no screen legend (no mock with [Dec]/[Hex] arrows
   explained). Add the screen legend or cut the promise from the plan.
5. **PDF1 case-page contract: Chytáky are per family, not per case.** §4.1 says
   each case page carries 2-3 traps. Only the last case of each family has
   them; 12 of 18 case pages have no traps. Either add 2 bullets per case or
   amend §4.1 to "per family, on the last case page".

## Minors

- PDF1 cover has no date; §4.1 requires one. Tahák p24 has `30. 11. 2026`, so
  only the cover is missing it.
- PDF1 footer is `strana N`, plan asks `strana N / 24`; header carries the
  title, so this is cosmetic.
- PDF1 p13 step 2 shows `SHIFT → x^-1 C` in Calculate mode. The `C` suffix
  comes from the global `KEY_LABEL` in `work/scripts/build_calc_pdf.py:74` and
  is meaningless outside Base-N. Use mode-aware labels.
- PDF1 p15 step 3: `Klávesy` wraps and leaves a lone `0` on line 2; the
  `Displej` cell shows the computed `÷ 8.64×10^10` instead of what the device
  displays mid-entry. Rebalance `colWidths` (`build_calc_pdf.py`, `[10,55,38,60]`)
  and show the literal screen text.
- PDF1 p14 `4-4 2^40` duplicates Part 2 exercise E2-1 and is not in §4.1's
  family-4 list (which has 3 cases). It is the 18th case that makes the TOC
  count work, so the plan list needs the fourth entry rather than the PDF
  dropping it; still, a duplicate case is weak content.
- PDF1 mock tags `[Hex→Dec]`, `[Dec→Bin]`, `[Oct→Dec]`, `[Bin→Hex]` are not
  device tags; §7.3 requires `[Hex]`, `[Dec]`, `[Bin]`, `[Oct]` (or Math). Five
  pages affected (`work/scripts/calc_figures.py` tag logic).
- PDF1 p10/p24 still say "Low byte ED" (English) next to Czech text; p13 mixes
  `x-1` with `x^-1`. Use "dolní bajt" and one symbol spelling.
- PDF1 p1 and p3 use the stale `work/calc-fig/1-photo.png` (13:01:55) instead
  of the regenerated `1-1-photo.png`; the cover shows rings that nothing
  explains, and p3 repeats the case-1 figure. Use a ring-free photo on the
  cover and a group-numbered photo on p3.
- PDF2 p2, first TOC row (1a): number sits at x=538.8 while every other number
  is at x=533.3 (6 pt). Align the first row.
- PDF2 outline has 39 entries (cover + 6 + 32); §8.2 says 6 top-level. The
  cover-title outline entry is harmless, but the plan/code should agree.
- `work/scripts/calc_data.py` `TOC_PDF1` is still 16 entries and contains a
  nonexistent "Příloha – když kalkulačka neposlouchá"; the builder ignores it
  and builds 34 entries. Dead contradictory data; delete or update to 34.
- PDF1 is 17.7 MB (was 8.5 MB): 18 near-identical ~695 KB photos. Downsample
  the photo to ~150 dpi or reuse one image with a ring overlay; 17.7 MB is
  awkward to email. The "size down" claim in the handoff is false.
- PDF1 TOC page is ~65% full and p22/p23/p24 are ~50-55%; no page is under
  40%, so the amended layout budget passes, but the three back pages could be
  tightened.
- PDF2 stamp is `PDF s. N` without `/ 38`; this matches the task brief, but
  §8.2 still says `/ TOTAL`.
- PDF1 p2 TOC links are injected by a PyMuPDF text-search pass
  (`build_calc_pdf.py:309-321`) instead of reportlab-native anchors, contrary
  to §8.1. It works (34/34 correct) but is brittle: a repeated title would
  link the wrong row. Prefer `TOCEntry` 4-tuples with keys.

## Verified fixed from r1

- Rings are on keycaps, not shift labels, for all six sampled cases (1-1, 1-2,
  1-3, 3-1, 4-3, 5-2, 7-1); ring diameter ~5 mm, key order matches the table.
  r1 B1/B2 fixed. Rings only graze the blue shift labels, they do not hide
  them.
- Calculator LCD is masked on every photo; the owner's spreadsheet is gone
  (r1 B2).
- Part 2 now has all three exercises on one page (p22), as the amended plan
  allows (r1 M1, first half).
- 24 pages, inside the amended 22-26 budget (r1 M3).
- PDF1 TOC has 34 entries with real dot leaders; all 34 printed numbers equal
  their link targets, and the outline matches (r1 M4, and prior A B4 for PDF1).
- PDF2: 38 pages, 38 TOC links, every printed number matches a >= 13 pt
  heading on that page, 2a heading is on p15, offset is guide page + 3
  (front matter = cover + 2 TOC pages).
- PDF2: 35/35 guide pages byte-identical in text to their sources after
  removing the `PDF s. N` stamp; no duplicated guide covers/TOCs, no content
  edits.
- PDF2: all 38 pages stamped `PDF s. N`; 0 missing.
- PDF2 cover Czech is now correct ("Všech 6 témat v jednom PDF").
- 18 distinct screen mocks (no family-first-case reuse); 18 case pages each
  carry photo + screen.
- All plan numbers present and correct in the text layer: 2F7=759, 25!,
  2^40, n=10^7→1157.4 days, A[5]=2040, A[2][3]=2104, M∩N=132=00000084,
  31-node tree h=4/16 leaves, 2^31=2147483648.

## Not re-checked

Live files changed during review (PDF1 at 13:09:58). Scores apply to the
snapshot hashes above; rerun the two checkers after the fixes and re-diff.
