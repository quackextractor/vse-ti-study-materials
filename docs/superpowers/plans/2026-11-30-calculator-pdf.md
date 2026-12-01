# Kalkulačka ve cvičeních + sloučená teorie – implementační plán

Status: revision 3 (review round 2 closed)
Date: 2026-11-30
Author: OpenCode
Deliverables: `work/out/07-kalkulacka-cviceni.pdf`, `work/out/08-teorie-vse.pdf`

## 1. Goal

Create two print-ready Czech PDFs:

1. **Kalkulačka ve cvičeních** – a short guide that shows, on a photo of the student's Casio fx-991EX ClassWiz, which keys to press for the Moodle exercises that a calculator makes trivial: base conversions, base arithmetic, two's complement, large powers/factorials, complexity arithmetic, address arithmetic, bitsets and tree formulas. It contains 8 worked families with ring overlays, exact key sequences, mock screens and results; after each family there are 2 open exercises with solutions, so the reader can try the topic immediately.
2. **Teorie TI – všechny taháky** – the six existing theory PDFs merged into one file with a dotted-leader master table of contents, clickable entries, a PDF outline and PDF page numbers that match the viewer.

Both PDFs must have a real, working table of contents with dot leaders. No Unicode sub/superscript glyphs in ReportLab text.

## 2. Non-goals

- No new theory content beyond the six existing guides.
- No calculator emulator; the screen is a labelled mock, not a pixel-perfect simulation.
- No exercises outside the six topics already covered by the Moodle material.
- No web app, no JS, no server.

## 3. Source facts (fixed inputs)

### 3.1 Files

| Input | Path |
|---|---|
| Calculator photo | `C:\Users\Soul\Downloads\fx-991EX_F.png` (759×1420) |
| Manual | `C:\Users\Soul\Downloads\fx-570_991EX_EN.pdf` (46 pages) |
| Manual text | `work/manual-fx991.txt` |
| Manual renders | `work/manual-p5.png`, `work/manual-p6.png`, `work/manual-p24.png` |
| Theory PDFs | `work/out/01-1a-cisla.pdf` … `06-3b-stromy.pdf` |

### 3.2 Key coordinates on the photo (x, y in pixels)

Single source of truth: `work/scripts/calc_data.py`, `KEYS`. These are keycap centres measured on the 759×1420 photo, not label baselines. The renderer and checker read only this table; do not duplicate coordinates in the plan or in `calc_figures.py`. The crop test asserts that each ring centre lies inside the keycap and that the ring does not cover a printed shift label.

### 3.3 Manual facts

- `MENU` → icon 3 is Base-N; press `3` or move to the icon and press `=`.
- In Base-N: `x²` = DEC, `x□` = HEX, `log` = BIN, `ln` = OCT.
- Hex digits A–F are `(−)`, `°' "`, `x⁻¹`, `sin`, `cos`, `tan`.
- Base-N is 32-bit signed; fractions and exponents are not accepted; fractional results are truncated.
- Negative binary/octal/hex is shown as 32-bit two's complement; decimal keeps the minus sign.
- `OPTN` logical menu: 1 Neg, 2 Not, 3 and, 4 or, 5 xor, 6 xnor.
- Factorial is `SHIFT` + `x⁻¹`.
- `log(a,b)` = log base a of b; comma is `SHIFT` + `)`.
- `MENU 1` returns to Calculate.

### 3.4 Exercise data (must be recomputed by the build check)

| Exercise | Result |
|---|---|
| 14₁₀ → binary | 1110₂ |
| 3F9₁₆ → decimal | 1017₁₀ |
| 7254₈ → decimal | 3756₁₀ |
| 101101011₂ → octal / hex | 553₈ / 16B₁₆ |
| 1101₂ + 1011₂ | 11000₂ |
| 101101₂ + 111011₂ | 1101000₂ |
| −19 in 8-bit two's complement | 32-bit FFFFFFED, dolní byte ED = 1110 1101 |
| 2^50 | 1 125 899 906 842 624 |
| 3^40 | 12 157 665 459 056 928 801 |
| 50! | 3.04140932×10^64 |
| n = 10^6, 1 µs/op, n² | 10^12 µs = 11.574 days |
| n = 10^6, 1 µs/op, n log₂ n | 19.93 s |
| A[3], base 1000, s = 4 | 1012 |
| A[1][2], row-major, m = 4, base 1000, s = 4 | 1024 |
| M = {0,1,8,11,12}, M ∩ {1,2,11} | {1,11}, 2050, binary 0000 1000 0000 0010 |
| perfect tree n = 15 | h = 3, leaves = 8 |
| 2^31 | 2 147 483 648 |
| E1: 2F7₁₆ | 759₁₀, 1011110111₂ |
| E1: 11101₂ + 10111₂ | 110100₂ = 34₁₆ |
| E2: 2^45 | 35 184 372 088 832 |
| E2: 25! | 15 511 210 043 330 985 984 000 000 |
| E2: n = 10^7, 1 µs/op, n² | 10^14 µs = 1 157.4 days |
| E3: A[5], base 2000, s = 8 | 2040 |
| E3: A[2][3], row-major, m = 5, base 2000, s = 8 | 2104 |
| E3: M = {0,2,7,10,14}, N = {2,7,9} | M ∩ N = {2,7} = 132 = 00000084 |
| E3: perfect tree n = 31 | h = 4, leaves = 16 |

### 3.5 Exact key paths (the data module must use these)

`MENU,3` enters Base-N. `MENU,1` enters Calculate. `x2` is the DEC key, `xbox` HEX, `log` BIN, `ln` OCT.

| Code | Path | Final screen |
|---|---|---|
| 1a-1 | `MENU,3,1,4,=,log` | `0000 0000 0000 1110` |
| 1a-2 | `MENU,3,xbox,3,tan,9,=,x2` | `1017` |
| 1a-3 | `MENU,3,ln,7,2,5,4,=,x2` | `3756` |
| 1a-4 | `MENU,3,log,1,0,1,1,0,1,0,1,1,=,ln` | `00000000553`; then `xbox` → `0000016B` |
| 1b-1 | `MENU,3,log,1,1,0,1,+,1,0,1,1,=` | `0000 0000 0000 0000` / `0000 0000 0001 1000` |
| 1b-2 | `MENU,3,log,1,0,1,1,0,1,+,1,1,1,0,1,1,=` | `0000 0000 0000 0000` / `0000 0000 0110 1000` |
| 1c | `MENU,3,x2,minus,1,9,=` → `-19`; `xbox` → `FFFFFFED`; `OPTN,3,tan,tan,=` | `000000ED` |
| 2a | `MENU,1,2,xbox,5,0,=` | `1.125899907×10^15` |
| 2b | `MENU,1,3,xbox,4,0,=` | `1.215766546×10^19` |
| 2c | `MENU,1,5,0,SHIFT,inv,=` | `3.04140932×10^64` |
| 3a | `MENU,1,1,e10,6,x2,div,8,dot,6,4,e10,1,0,=` | `11.57407407` |
| 3b | `MENU,1,log,2,SHIFT,),1,e10,6,),=` | `19.93156857` |
| 4a | `MENU,1,1,0,0,0,+,3,mul,4,=` | `1012` |
| 4b | `MENU,1,1,0,0,0,+,(,1,mul,4,+,2,),mul,4,=` | `1024` |
| 5 | `MENU,3,x2,6,4,0,3,OPTN,3,2,0,5,4,=,log` | `0000 0000 0000 0000` / `0000 1000 0000 0010` |
| 6a | `MENU,1,log,2,SHIFT,),1,6,),sub,1,=` | `3`; then `2,xbox,3,=` → `8` |
| 6b | `MENU,1,2,xbox,3,1,=` | `2147483648` |

For 1a-4 the `16B` hex display uses `tan` for `B` only if the user re-enters it; the conversion `BIN→HEX` shows `16B` directly. For 5, the device shows all 32 bits; the guide also prints the low 16 bits `0802` because that is what fits on the page.

### 3.6 Display conventions

- Decimal comma in Czech prose; calculator screens may show `1.125899907×10^15` with a decimal point, because that is what the device shows.
- Thousands separated by thin spaces in prose, not in key sequences.
- Base-N screens are padded as the device shows them: BIN as two 16-bit lines, HEX 8 digits, OCT 11 digits, DEC unpadded.
- No `₀₁₂` or `⁰¹²` glyphs in ReportLab text; use `<sub>`, `<super>` or plain `2^50`. Data labels may carry subscripts for the table; the renderer converts them before they reach the PDF text layer.
- All numbers in captions and answers must come from one Python data module, not retyped.

## 4. Information architecture

### 4.1 PDF 1 – `07-kalkulacka-cviceni.pdf`

Page numbers below are a target; the build derives the real numbers from the TOC and the checker records them. Final build: 22 pages, 30 TOC entries (including Řešení cvičení and Tahák).

| Page | Content |
|---|---|
| 1 | Cover: title, subtitle, calculator name, date, “9 témat: řešené příklady + cvičení k vyzkoušení hned po tématu” |
| 2 | Dotted TOC, 32 entries, clickable |
| 3 | “Jak číst tento průvodce”: photo with key groups, legend, screen legend, Base-N warning |
| 4–22 | 19 case pages (one page per case) and, after each family's last case and Chytáky, a compact “Zkus sám” block with 2 exercises and their solutions/key paths |
| 23 | Řešení cvičení (8 groups) + Tahák: key map, Base-N, two's complement, log, factorial, AND/OR/XOR |

Families 1–8 end with two practice exercises on the same topic; family 9 adds the decimal-fraction method without a practice block.

1. **Převody mezi soustavami** – 14→bin, 3F9→dec, 7254→dec, 101101011→oct/hex; practice `2A7₁₆`, `100101₂`.
2. **Aritmetika v Base-N** – 1101+1011, 101101+111011; practice `1101+1001`, `2A+3F`.
3. **Dvojkový doplněk** – −19, 32-bit FFFFFFED, dolní byte ED; practice −37, −1.
4. **Velké mocniny a faktoriál** – 2^50, 3^40, 50!, 2^40; practice 2^40, 30!.
5. **Složitost a čas** – n² days, n log₂ n seconds at 1 µs/op; practice n=10^8.
6. **Adresy prvků** – A[3], A[1][2] row-major; practice A[7], A[2][3] with m=6.
7. **Bitové množiny** – 6403 AND 2054 = 2050, hex 0802; practice M={0,2,9,12}, N={2,3,12}.
8. **Stromy** – n=15 → h=3, leaves=8; 2^31 nodes; practice n=63, n=1 048 575.

Modes are fixed: families 1, 2, 3 and 7 run in Base-N (`MENU 3`); families 4, 5, 6 and 8 run in Calculate (`MENU 1`). Base-N is signed 32-bit, so `2^31` must stay in Calculate; `2^50` and `3^40` are also Calculate only. The data check rejects any Base-N case whose exact result is outside −2 147 483 648 … 2 147 483 647.

Each case page contains, in this order (one page per case, because every case has its own ring set and screen):

- H2 family title and one-line promise only on the first case of the family.
- H3 case label and one-line zadání.
- Two-column block: left = annotated photo with rings for this case (68 mm wide), right = mock screen (80 mm) for this case.
- “Sled kroků” table: step number, key(s), what the screen shows, why; one row per key press.
- “Výsledek” line; u velkých čísel navíc “Přesně:” s celým integerem. “Chytáky” 2–3 bullets na poslední stránce rodiny (ne na každé případové stránce).
- Caption under the photo: `Obr. N: ... . ...`.

Practice block, after the family's last case and Chytáky: H3 “Zkus sám” and two numbered prompts only. The answers and key paths sit in the final “Řešení cvičení” section on the last page, before the Tahák, so the reader can actually try each topic before checking. The block uses `Practice` data in `calc_data.py`, is wrapped in `KeepTogether`, and never starts a separate Part 2. Correct answers and paths are in that module and are checked by `check_calc_data.py`; examples: `2A7₁₆` → 679 → 1010100111₂; `−37` → FFFFFFDB / low byte DB; 30! → 265 252 859 812 191 058 636 308 480 000 000; n=10^8, n² → 115 740,7 days and n log₂ n → 2 657,5 s; M∩N = {2,12} = 00001004₁₆.

### 4.2 PDF 2 – `08-teorie-vse.pdf`

| Page | Content |
|---|---|
| 1 | Cover: “Teorie TI – všech 6 taháků”, subtitle, date, list of 6 topics |
| 2–3 | Master dotted TOC: 6 topics, each with its `##` sections; page numbers = merged PDF pages |
| 4… | The six guides in order 01→06, content unchanged except a `PDF s. N` stamp and link annotations |

Master TOC entries must be clickable and must match the merged PDF page numbers. A small gray `PDF s. N` stamp goes in the bottom-right corner of every merged page so the printed number matches the TOC. Expected total: 1 cover + 2 TOC pages + 35 guide pages = 38; if the TOC needs 3 pages, total 39 and every page number shifts by one.

## 5. File structure

| File | Responsibility |
|---|---|
| `work/scripts/calc_data.py` | Single source of truth: examples, cases, key coordinates, screen strings, exact/display answers, `TOC_PDF1`, `THEORY_TOC`. No PDF code. |
| `work/scripts/check_calc_data.py` | Numeric and structural checks; no PDF needed. |
| `work/scripts/calc_figures.py` | Annotated calculator photos, cropped keycaps, mock screens. Writes `work/calc-fig/*.png`. |
| `work/scripts/build_calc_pdf.py` | ReportLab builder for PDF 1, two-pass TOC, outline, links. |
| `work/scripts/merge_theory.py` | Builds the master TOC/cover, merges the six PDFs, stamps pages, adds links and outline. |
| `work/scripts/check_calc_pdf.py` | Asserts numbers, page counts, TOC entries, links, forbidden glyphs, image presence. |
| `work/scripts/check_merged_pdf.py` | Asserts merged page count, TOC page numbers, links, outline, stamps. |
| `work/calc-fig/` | Generated figures (PNG, 220 dpi). |
| `work/out/07-kalkulacka-cviceni.pdf` | Deliverable 1. |
| `work/out/08-teorie-vse.pdf` | Deliverable 2. |

No edits to `work/scripts/build_guides.py`; the six source PDFs on disk stay byte-identical (hash before/after). The merged pages necessarily differ: they carry the `PDF s. N` stamp and links.

## 6. Data model

```python
# calc_data.py
CALC_IMAGE = Path(r"C:\Users\Soul\Downloads\fx-991EX_F.png")

# Single source of truth: work/scripts/calc_data.py, KEYS.
# The coordinates in that file are the only set used by the renderer and checker.
# Do not duplicate a second coordinate table in this plan or in calc_figures.py.

@dataclass(frozen=True)
class Step:
    keys: tuple[str, ...]   # key ids, in order
    screen: str             # one line, what the display shows after this step
    why: str                # Czech, <= 90 chars

@dataclass(frozen=True)
class Case:
    label: str              # "14 -> bin", "3F9 -> dec"
    steps: tuple[Step, ...]
    result: str             # exactly what the device shows, padded/split
    exact: str              # numeric exact value, no units
    answer: str = ""        # Czech prose answer, units allowed
    expression: str = ""    # task expression
    screen_expr: str = ""   # final-step expression shown on the mock screen
    tag: str = ""           # "Hex→Dec", "Bin", "Math"; empty = infer

@dataclass(frozen=True)
class Example:
    code: str               # "1a", "1b", ...
    title: str
    promise: str
    mode: str               # "Base-N" or "Calculate"
    cases: tuple[Case, ...] # first = primary, annotated on the photo
    traps: tuple[str, ...]  # 2-3 bullets
    source: str             # "1a PRE_READ s. 3"
```

`EXAMPLES: tuple[Example, ...]` has exactly 9 entries in the order of §4.1; each has 1–4 cases (19 total) and the first is the primary. `EXERCISES` has exactly 3 entries, each with `prompt`, `parts`, `answer_steps`, `answers`. The figure script renders only `cases[0]` on the photo and screen; later cases get only keycaps and a result cell, to keep the page readable.

`THEORY_TOC: tuple[tuple[str, str, tuple[str, ...]], ...]` is exactly six `(guide_code, topic_title, five_section_titles)` entries, in order 1a…3b. `TOC_PDF1` is the 34-entry list: 18 cases + 8 family headings + part/answers/tahák entries, as emitted by the build. Both are data, not parsed from markdown at build time.

## 7. Figure design

### 7.1 Annotated photo

- Load the photo at native size and scale by `1500 / 759`; print it 75 mm wide, so one source pixel is ~0.1 mm and the rings stay visible.
- Mask the owner's unrelated LCD table with a dark rounded rectangle; the mock screen is separate.
- For every distinct key in the case, draw a 5 px vermillion `#D55E00` ellipse around the keycap, no number. The numbered order lives in the step table directly below; this avoids 13 overlapping badges and keeps the key labels readable.
- Repeated keys get one ring, not several; the table repeats the key as needed.
- No title inside the image; the caption carries the message.

### 7.2 Step table as the ordered strip

The “press this, then this” line is the table: each step has a numbered key sequence (`1 MENU → 2 3 → 3 x□ → ...`), a screen cell and a one-line why. The photo gives the spatial location; the table gives the order. Do not render a separate keycap strip; it duplicated the table and made the page longer.

### 7.3 Mock screen

- 760×300 px, background `#D8E8C8`, dark green text `#17351A`, 2 px border `#6F7F63`.
- Line 1: mode tag as the device shows it (`[Dec]`, `[Hex]`, `[Bin]`, `[Oct]`) at 28 px; in Calculate show `Math`, never `Calculate`.
- Line 2: `screen_expr` (final-step expression) in DejaVu Sans Mono 32 px; 28 px when longer than 24 characters; never below 28 px (8 pt at 80 mm).
- Line 3: result right-aligned, bold 42 px; if long, use 30 px minimum (8 pt at 80 mm).
- Base-N results are padded and split exactly as on the device: BIN into two 16-bit lines, HEX 8 digits, OCT 11 digits.
- A faint 1 px grid at 20 % opacity to suggest an LCD, no glare.
- No Casio logo; this is a schematic, and the caption says so.

### 7.4 Caption formula

`Obr. N: <co je vidět>. <co si odnést>.` Czech, <= 220 characters.

## 8. TOC and links

### 8.1 PDF 1

- Use `reportlab.platypus.tableofcontents.TableOfContents` with `dotsMinLevel=0`.
- For every heading, generate a stable key (`f"h-{n:03d}"`), call `canv.bookmarkPage(key)` and `notify("TOCEntry", (level, text, page, key))` in `afterFlowable`. TableOfContents turns a 4-tuple into `<a href="#key">` and draws the dots; no PyMuPDF link pass is needed for PDF 1.
- Add the PDF outline with `canv.addOutlineEntry(text, key, level=level, closed=False)`; do not call `set_toc` on top of reportlab's outline.
- `doc.multiBuild(story)` resolves page numbers and keys in the same pass.
- Check: every TOC line has at least 4 dots, every page number is an integer, and every TOC line has an internal link whose target is the heading page.

### 8.2 PDF 2

- `THEORY_TOC` in `calc_data.py` is an explicit whitelist: 6 topics, 4–7 content sections each (32 entries). Titles are prefixed with the guide code (`1a · Poziční soustava`) so text search is unique; no `###`, no administrative sections.
- Find each section's page in its guide PDF with PyMuPDF, but accept only spans whose font size is >= 13 pt (the H2 size); body text on page 1 otherwise steals the match for `Zásobník a fronta` and `Binární vyhledávací strom (BST)`. Search from the first content page, not the cover. If a heading is split across lines, match its first 30 characters among 13 pt spans.
- `front_pages = 1` cover + `len(toc_pages)`. Build the TOC PDF with `offset = front_pages`; get its page count; rebuild with the new offset; repeat until stable (max 3).
- Merge with pypdf: cover + TOC, then 01…06.
- Stamp `PDF s. N / TOTAL` at `(width-58, 16)` in 7 pt gray on every merged page. The TOC page and the cover explain: “Velké číslo v obsahu = strana tohoto PDF; drobné `strana X / 6` v patičce patří původnímu taháku.”
- Add links on the TOC pages with PyMuPDF: find the prefixed title, take the first hit, insert `LINK_GOTO` with `page = target_page - 1` (0-based).
- Add outline with `doc.set_toc`: level 1 = six topics, level 2 = 4–7 sections; page numbers are 1-based merged pages.
- Check: `len(merged.pages) == front_pages + 35`; first content page == `front_pages + 1`; every TOC number in range; every link target equals the recorded page; outline has 6 top-level entries.

## 9. Global constraints

- A4, margins 18 mm left/right, 17 mm top/bottom.
- DejaVu Sans / DejaVu Sans Mono, embedded.
- Body 9.6/13.4 pt; captions 8.2/10.8; tables 8.2; code 7.8; H2 14; H3 10.5.
- Minimum 8 pt for any printed label.
- No text below 7 pt except the PDF page stamp.
- Czech diacritics everywhere; no English UI labels.
- No Unicode sub/superscript glyphs in the final text layer; the builder converts data labels such as `3F9₁₆` to `<sub>` markup. The check scans for U+2080–U+209C, U+2070–U+207F, U+00B2/B3/B9. `□` is allowed only in the literal key name `x□`.
- Every worked number appears in `calc_data.py` and is asserted by `check_calc_pdf.py`.
- Page count: PDF 1 14–18 pages; PDF 2 = 6 guides + 2–3 TOC/cover pages.
- Build must be deterministic: same inputs → byte-identical text layer (ignore PDF timestamps).

## 10. Tasks

### Task 1: Data module and numeric checks

**Files:** create `work/scripts/calc_data.py`, `work/scripts/check_calc_data.py`.

**Interfaces:** `KEYS`, `Step`, `Case`, `Example`, `EXAMPLES`, `EXERCISES`, `THEORY_TOC`, `TOC_PDF1`.

- [ ] Write `check_calc_data.py` with assertions for every row in §3.4: `int("1110",2)==14`, `int("3F9",16)==1017`, `int("7254",8)==3756`, `int("101101011",2)==int("553",8)==int("16B",16)`, `0b1101+0b1011==0b11000`, `0b101101+0b111011==0b1101000`, `(-19)&0xFFFFFFFF==0xFFFFFFED`, `2**50==1125899906842624`, `3**40==12157665459056928801`, `math.factorial(50)` starts `304140932...`, `10**12/86400/10**6==11.574074...`, `10**6*math.log2(10**6)/10**6==19.931568...`, `1000+3*4==1012`, `1000+(1*4+2)*4==1024`, `6403 & 2054 == 2050 == 0x0802`, `2**4-1==15 and 2**3==8`, `2**31==2147483648`.
- [ ] Assert `len(EXAMPLES)==8`, total cases == 18, `len(EXERCISES)==3`, every example has 1–4 cases, every case has 2–8 steps, every step has 1–16 keys, all key ids exist in `KEYS`, every screen string is <= 44 chars, no step uses a key not present on the photo.
- [ ] Assert `len(THEORY_TOC)==6`, codes `1a…3b`, 32 unique section titles, 4–7 per topic; `len(TOC_PDF1)==34`.
- [ ] Assert the exact key paths in §3.5: a `GOLDEN` dict maps case label -> tuple of keys, and each `Case` matches it. Assert the A–F map is `[minus, dms, inv, sin, cos, tan]`; assert E1 answer 1c is `dms`, not `tan`.
- [ ] Assert every Base-N case with `value` is in `-2_147_483_648 .. 2_147_483_647`; assert `2^31`, `2^50` and `3^40` are `Calculate`. Assert the A–F map `minus, dms, inv, sin, cos, tan` and that E1 1c is `dms`.
- [ ] Assert `result` and `exact` differ for `2^50`, `3^40`, `50!`, `2^45`, `n²`, `n log n`, `2^31`; both strings are non-empty.
- [ ] Assert the three exercises have answers for every part and no duplicate answer strings; assert the exact E1–E3 values from §3.4 (`int("2F7",16)==759`, `0b11101+0b10111==0b110100`, `2**40==1099511627776`, `math.factorial(25)==15511210043330985984000000`, `10**14/86400/10**6==1157.407...`, `2000+5*8==2040`, `2000+(2*5+3)*8==2104`, `17541 & 644 == 132`, `2**5-1==31`).
- [ ] Run `python work/scripts/check_calc_data.py`; expect `OK calc data: 8 examples, 18 cases, 8 practice sets`.

### Task 2: Figures

**Files:** create `work/scripts/calc_figures.py`; output `work/calc-fig/{code}-photo.png` and `{code}-screen.png`.

**Interfaces:** `render_photo(example) -> Path`, `render_screen(example) -> Path`.

- [ ] For each example, assert the output PNG is >= 1200 px wide (photo), >= 640 px (screen), and not blank (`ImageStat.Stat(im.convert("L")).stddev[0] > 10`).
- [ ] Photo: one ring per distinct key; assert ring centres are inside the keycap box, not on the printed label.
- [ ] Visually inspect all 8 photos + 8 screens at 100 %; no ring covers a key label, no screen line overflows.
- [ ] Run `python work/scripts/calc_figures.py`; expect `OK figures: 8 photos, 8 screens`.

### Task 3: PDF 1 builder

**Files:** create `work/scripts/build_calc_pdf.py`.

**Interfaces:** `build(out: Path) -> int` returns page count; `TOC` entries from `calc_data.TOC_PDF1`.

- [ ] Build cover, TOC, “Jak číst”, 18 case pages, 3 exercise pages, answers, tahák.
- [ ] Use `TableOfContents` with dot leaders; register H2/Part headings in `afterFlowable`.
- [ ] Use a custom `NumberedCanvas` footer `Kalkulačka · strana X / Y` and header `TI · cvičení s kalkulačkou`.
- [ ] Use only the native reportlab anchors from §8.1 (`bookmarkPage` + 4-tuple `TOCEntry` + `addOutlineEntry`); do not run a PyMuPDF link pass for PDF 1.
- [ ] Assert page count 22–26; TOC has 34 entries; every entry has a page number and an internal link whose target equals the heading's page; no forbidden glyphs; every `Obr.` has an image on the same page.
- [ ] Assert the text layer contains each `Case.result` at least once, including the padded/split values (`0000 0000 0000 0000` + `0000 0000 0000 1110`, `0000016B`, `000000ED`, `0000 0000 0000 0000` + `0000 1000 0000 0010`, `2147483648`); the final step screen must equal `result`, so a repeat there is allowed; do not use substrings like `3` or `8`.
- [ ] Run `python work/scripts/build_calc_pdf.py`; expect `OK 07-kalkulacka-cviceni.pdf: N pages`.

### Task 4: Theory merge

**Files:** create `work/scripts/merge_theory.py`.

**Interfaces:** `collect_headings() -> list[Entry]`, `build_toc(entries, offset) -> Path`, `merge(out) -> int`.

- [ ] Read the six guide PDFs in order; assert each opens and has 5–6 pages.
- [ ] Build cover + master TOC with dot leaders; entries from `THEORY_TOC` (not markdown headings); page numbers = offset + page in guide.
- [ ] Merge and stamp `PDF s. N`; add links and outline.
- [ ] Assert merged pages == front_pages + 35; first content page == front_pages + 1; every TOC number is within range; every link target (0-based + 1) equals the printed TOC number; outline has 6 top-level entries and 32 second-level entries; the six input PDF hashes are unchanged.
- [ ] Run `python work/scripts/merge_theory.py`; expect `OK 08-teorie-vse.pdf: N pages, M TOC entries`.

### Task 5: QA and deliverables

**Files:** create `work/scripts/check_calc_pdf.py`, `work/scripts/check_merged_pdf.py`; update `work/out/README.md`.

- [ ] Extract text from both PDFs; assert no `■`, `\ufffd`, no raw `<sub>`/`<super>`, no `TODO`. `□` is allowed only inside a key label (`x□`); assert it never appears elsewhere.
- [ ] Render every page at 110 dpi to `work/render/calc-*.png` and `work/render/theory-*.png`; inspect covers, TOC, one dense example, one exercise, one merged transition.
- [ ] Check grayscale legibility of the annotated photo and the mock screen.
- [ ] Copy final files to `work/out/07-kalkulacka-cviceni.pdf` and `work/out/08-teorie-vse.pdf`; update README table with page counts and inputs.
- [ ] Run both checks; expect `OK calc PDF` and `OK merged PDF`.

## 11. Review protocol

- Plan: 3 rounds with one deepseek-flash reviewer; each round must load `study-guide-authoring`, `study-visuals`, `pdf`, `writing-plans`; reviewer writes `work/reviews/calc-plan-r{1,2,3}.md` with score /50 and blockers.
- Implementation: 3 rounds, two reviewers each: A as-is, B against this plan; both load the same skills; A writes `work/reviews/calc-impl-A-r{n}.md`, B `calc-impl-B-r{n}.md`.
- Fix every blocker and major before the next round; record closures in §13.
- Reviewer B must re-open the manual pages and the photo; no review from memory.

## 12. Review focus

1. **Wrong key path** – a sequence that works in the text but not on the device (e.g. `DEC` before `=`); test each sequence against the manual and, where possible, the calculator.
2. **TOC page numbers off by the TOC pages** – the classic merge bug; test the first entry and the last entry after merging.
3. **TOC links land on the wrong page** – search the title, not the page number; test every link.
4. **Unreadable overlay** – badges covering key labels or each other; test at 100 % print size.
5. **Stale numbers** – a result retyped in prose; test that every number comes from `calc_data.py`.
6. **Screen mock lies** – showing a result the device would round or truncate differently; test against the manual's display rules.

## 13. Closure log

**Round 1 closures (review `work/reviews/calc-plan-r1.md`, 25/50)**

| # | Blocker | Closure |
|---|---|---|
| 1 | no concrete key sequences | §3.5 lists all 18 paths; `GOLDEN` in `check_calc_data.py` asserts them |
| 2 | 1c said `tan` | §4.1 and answer 1c use `°' "` (B); E1 answer says `tan` is F |
| 3 | `KEYS` missing parens/comma, 5-key cap | added `lparen`/`rparen`; cap 16; `log(a,b)` path has 8 keys |
| 4 | exact vs display conflated | `Case.exact` + `Case.result`; screens use `result`, text may show `exact` |
| 5 | 32-bit Base-N overflow | mode table + `2^31` in Calculate; Base-N cases stay in range |
| 6 | 8 examples vs 18 cases | data has 8 examples / 18 cases; plan says so |
| 7 | TOC link pass circular | native reportlab anchors + `bookmarkPage`/`TOCEntry`; no PyMuPDF pass for PDF 1 |
| 8 | byte-identical vs stamp | source hashes unchanged; merged pages stamped |
| 9 | coordinates are labels | 1500/759 scale, key centres, masked LCD, 68 px badges with 52 px spacing assert |

**Round 2 closures (review `work/reviews/calc-plan-r2.md`, 30/50)**

| # | Blocker | Closure |
|---|---|---|
| B1 | coordinates are labels | all key centres remeasured on the grid (log/ln y=765, tan y=815, 4th/5th columns x=510/650); photo uses rings, no badges |
| B2 | `result` carries commentary | `Case.result` is now the exact screen; `Case.answer` is the prose summary; `exact` is numeric |
| B3 | Base-N not padded | BIN 2×16 bits, HEX 8 digits, OCT 11 digits; renderer splits lines |
| B4 | E2(c) wrong denominator | `86400×1×10^6`; answer 1 157.4 days; checker asserts the formula |
| B5 | PDF 2 total 37 | 1 cover + 2 TOC + 35 = 38 (39 if 3 TOC pages) |
| B6 | Task 3 PyMuPDF pass | removed; native reportlab anchors only |
| B7 | Task 4 expects 30 | 32 sections; outline 6+32 |
| B8 | text search hits body | only spans >= 13 pt; search from content page |
| B9 | glyph gate self-contradiction | gate applies to final text; source labels converted by builder; `□` only in key names |
| B10 | figures < 8 pt | photo 75 mm, rings not numbers; screen result min 28 px |

| Round | Reviewer | Score | Open blockers | Closed |
|---|---|---|---|---|
| plan r1 | deepseek-flash | 25/50 | 9 | all 9 above |
| plan r2 | deepseek-flash | 30/50 | 10 | all 10 above |
| plan r3 | pending | | | |
| impl r1 A/B | pending | | | |
| impl r2 A/B | pending | | | |
| impl r3 A/B | pending | | | |
