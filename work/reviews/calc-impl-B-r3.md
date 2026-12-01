# Implementation review B (against the plan), round 3

Reviewer B, 2026-11-30, read-only. Method: PyMuPDF 2.2 on both PDFs (page boxes, span geometry, TOC line vs link target vs heading page, image xref + vermillion pixel count, outline, glyphs); both checkers run; values recomputed.

## Verdict: PASS WITH MINORS. Score 42/50 (r2b 38/50).

No blockers, no majors. r2b B1 closed: p23 E1 has three separate answer/key pairs, no "pak BIN" splice. r2b M2 closed: p3 carries a text legend only (0 images), cover photo has 0 vermillion px. r2b M3 closed: p14 4-4 prints `Přesně: 1 099 511 627 776`. Chytáky sit on the last case of each of the 8 families (p7, 9, 10, 14, 16, 18, 19, 21), matching the amended per-family rule. 23 pp.

Verified clean: all 34 PDF1 TOC numbers equal link target + 1 and the heading page; 34 links, one line per entry, leaders flush at x=538. PDF2: 38 pp, 38 links (17+21), printed number = target + 1 for all 38, dots flush at x=544, no wrapped dot line. Values: 1017; 3756; 553/16B; FFFFFFED/ED; 2^50 and 50! exact strings; 3^40 "20 číslic"; 2^45 = 35 184 372 088 832; 11.574; 19.93; 1012/1024; 2050=0802; h=3/8; E1-E3 answers.

## Minors

1. p23 E1-1 asks decimal **and** binary but its path ends at `DEC`; the printed `1011110111_2` has no `, pak BIN` step.
2. p13 step 2 prints `x^-1 C`; the `C` hex label is noise in Calculate mode.
3. p23 E3 paths still omit the final `=` (r2b minor 1).
4. p3 has no photo/screen figure at all; §4.1 still promises one. Acceptable substitute, but the plan should say so.
5. Cover date renders but PyMuPDF `get_text` does not return it — check text-layer searchability (possible vector/annotation text).
6. 4-4 (2^40) repeats 4-1 (2^50) with one digit changed; an artificial 18th case.
7. Gates remain weak: no page-count assert, no printed-vs-target compare, `check_merged_pdf.py` is a stub; plan §3.4/§4.1 still say E2=2^40 and 14-18 pp.
