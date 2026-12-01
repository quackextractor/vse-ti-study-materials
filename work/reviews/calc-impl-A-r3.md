# Implementation review A (as-is), round 3

Reviewer A. 2026-11-30. Read-only. Method: PyMuPDF text/link/bbox/image extraction;
perceptual match of every embedded case photo to `work/calc-fig`; ring-presence test at
`KEYS × 760/759` for every step key; numeric recomputation; TOC row geometry.

## Verdict: ACCEPT

**Score: 42 / 50**

Closure recheck (2026-11-30): both majors closed — p23 E1-1 now reads `MENU 3, HEX,
2F7 =, DEC, BIN`, and PDF 2 leaders now end at x = 513–515 against numbers at x =
533–544 (18–25 pt gutter, no wrap).

| Dimension | Score |
|---|---|
| Numbers and key paths | 4 / 5 |
| Rings per case | 5 / 5 |
| Screens per case | 5 / 5 |
| Part 1 worked / truthful display | 4 / 5 |
| Part 2 open / answers split | 4 / 5 |
| PDF 1 TOC | 4 / 5 |
| PDF 2 TOC | 4 / 5 |
| Layout / overflow | 4 / 5 |
| Czech language | 4 / 5 |
| Budget / glyphs | 4 / 5 |

## Blockers

None.

## Majors (both closed in rebuild)

1. **Closed: PDF 2 p2–3 dot leaders.** Leaders now end at x = 513–515; numbers sit at
   x = 533–544, leaving an 18–25 pt gutter and no wrap.
2. **Closed: PDF 1 p23, E1-1 path.** Now `MENU 3, HEX, 2F7 =, DEC, BIN`, so the printed
   binary `1011110111_2` is reachable.

## Minors

- p1 cover still has no date (only `strana 1`); add `30. 11. 2026`.
- p23 Tahák: `low byte ED` → `nízký bajt`.
- PDF 2 p1 cover says `29. 11. 2026` though built 30. 11., and `35 stran` (means 35 guide
  pages); use the build date and `35 stran taháků`.
- PDF 2 TOC: topic rows 1a–3b have no dot leaders; only subsections are dotted.
- PDF 1 p2 link rectangles cover the title only, not dots or page number.
- p22 E2-1 is `2^45` while plan §3.4/§4.1 says `2^40`; PDF values agree, update the plan.

## Verified

23/38 pages; p3 is text-only (0 images); p14 `Přesně: 1 099 511 627 776`; p23 E1 is three
clean answer blocks; 34/34 and 38/38 printed numbers equal link targets; all 18 case photos
match their case (p9 legitimately reuses 2-1, same key set) with no missing ring; 2F7 = 759,
25! exact, 2^45 exact, 2^40, A[5] = 2040, A[2][3] = 2104, M∩N = {2,7} = 132 = 00000084,
31-tree h = 4 / 16 leaves; no forbidden glyphs; no content overflow (only footers and
`PDF s. N` stamps in the margins).
