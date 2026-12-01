# Recenze plánu: Kalkulačka ve cvičeních (kolo 2)

**Verdikt: REVISE**
**Skóre: 30/50**

Ověřováno proti: plánu `C:\Projects\VŠE\TI\docs\superpowers\plans\2026-11-30-calculator-pdf.md` (rev. 2), r1 recenzi `C:\Projects\VŠE\TI\work\reviews\calc-plan-r1.md`, datům `work/scripts/calc_data.py`, checkeru `work/scripts/check_calc_data.py`, figurkám `work/scripts/calc_figures.py` a PNG v `work/calc-fig/`, manuálu `work/manual-p5.png`, `manual-p6.png`, `manual-p24.png`, `manual-p25.png` a fotce `C:\Users\Soul\Downloads\fx-991EX_F.png`.

Metoda: překreslení souřadnic na fotku, kontrola výřezů kláves, přepočet všech čísel, test text-search nad skutečnými guide PDF (35 s.), kontrola API reportlab 5.1.2 (`TableOfContents(..., key)` skutečně vyrábí `<a href="#key">`), spuštění `python work/scripts/check_calc_data.py` → `OK calc data: 8 examples, 3 exercises, 16 TOC entries`.

## 1. Stav 9 blockerů z r1

| # | Blocker r1 | Stav | Důkaz |
|---|---|---|---|
| 1 | žádné konkrétní sekvence | **uzavřen** | §3.5 (ř. 87–107) má 18 cest; `GOLDEN` v `check_calc_data.py:8–27` sedí 1:1 |
| 2 | 1c řekl `tan` | **uzavřen obsahově, test chybí** | §4.1 (ř. 162) i data mají `°' "`; ale `check_calc_data.py` netestuje mapu A–F ani E1 1c, přestože to Task 1 (ř. 315) slibuje |
| 3 | `KEYS` bez závorek, limit 5 kláves | **uzavřen** | `lparen`/`rparen` v `calc_data.py:47–48`; limit 16 (ř. 313); `log(a,b)` má 8 kláves |
| 4 | exact vs display slitý | **otevřen** | `Case.exact` přidán, ale `Case.result` dál nese komentář místo displeje (viz B2) |
| 5 | 32bitový rozsah a mód | **částečně** | módní tabulka §4.1 (ř. 145) je správná; ale kontrola rozsahu v Task 1 (ř. 316) není v checkeru a je neproveditelná nad stringem (viz M5) |
| 6 | 8 examples vs 18 cases | **uzavřen** | `calc_data.py:124–426` = 8/18; checker ř. 58–59 |
| 7 | kruhový TOC link pass | **otevřen v Tasku 3** | §8.1 (ř. 275) je správně nativní, ale Task 3 (ř. 341) znovu přikazuje PyMuPDF link pass (viz B6) |
| 8 | byte-identical vs stamp | **uzavřen** | §5 (ř. 189) a Task 4 (ř. 355) rozlišují zdrojové soubory a merged stránky |
| 9 | souřadnice jsou popisky | **otevřen** | data mají `log`/`ln` na y=724, skutečné středy jsou ≈748; výřezy `key-x2.png`/`key-log.png` ukazují popisek nad klávesou (viz B1) |

**Závěr: 5 uzavřených, 2 částečné, 2 otevřené.** Tabulka v §13 (ř. 388–398) tvrdí „all 9 above“, což není pravda u #4, #7 a #9.

## 2. Blokery (must fix)

**B1. Souřadnice stále nejsou středy kláves; výřezy a badge míří na popisky.**
§3.2 (ř. 38) a `calc_data.py:15–56`. Reálné středy z fotky: `log` ≈ (512, 748), `ln` ≈ (606, 748), `(−)` ≈ (140, 802), `tan` ≈ (590, 802); data mají `log`/`ln` (522/617, 724), `minus`/`tan` (143/617, 772). Výřezy `key-x2.png` a `key-log.png` obsahují řádek `x³ DEC`/`10^□ BIN` a jen horní půlku klávesy; `3-photo.png` a `7-photo.png` mají badge na popiscích `log`, `Rnd`, `BIN`, `=`.
Oprava: přeměřit středy keycapů (ne popisků), opravit §3.2 i `KEYS`, přidat assert, že vzorkované rohy boxu 60×40 leží uvnitř keycapu, a znovu vygenerovat fotky i výřezy.

**B2. `Case.result` není displej; mock screen ukazuje komentář.**
§6 (ř. 222) definuje `result` jako „what the device shows“, ale data mají `result="000000ED; bajt ED = 1110 1101"` (`calc_data.py:234`), `"553₈ = 16B₁₆"` (:175), `"2050 = 0x0802 = {1,11}"` (:383), `"h = 3, listů 8"` (:407). `calc_figures.py:87–91` kreslí `case.result`; `3-screen.png`, `7-screen.png`, `8-screen.png` to skutečně zobrazují. `Case.exact` se navíc defaultuje na `result` (:98–100), takže „exact“ není exact.
Oprava: zavést `display: str` (přesně to, co je na displeji, případně 2 řádky) a `answer: str` (shrnutí); screen používá jen `display`; checker testuje rovnost `display`, ne substring. Upravit §6 (ř. 222) a §7.3 (ř. 261).

**B3. Base-N displej neodpovídá zařízení: BIN je 32 bitů ve dvou řádcích, HEX 8 číslic, OCT 11.**
Manuál `work/manual-p24.png` (tisk. 23) ukazuje `[Bin]`, `11+1` a dva řádky `0000 0000 0000 0000` / `0000 0000 0000 0100`; převod na hex je `0000022B`. §7.3 (ř. 262) však dělí jen výsledky „delší než 16 bitů“ a data mají `"1110"` (:152), `"11000"` (:200), `"553"`/`"16B"` (:175). To je přesně neuzavřený r1 M1.
Oprava: všechna Base-N BIN čísla zapisovat jako 2×16 bitů, HEX na 8 číslic, OCT na 11; mock screen musí mít dvě výsledkové linky (300 px na to stačí); doplnit pravidlo do §7.3 a assert do checkeru.

**B4. E2(c) má špatného jmenovatele; výsledek 1 157,4 dne z uvedeného výrazu nevyjde.**
§4.1 (ř. 162) a `calc_data.py:451` používají `(1×10^7)^2 ÷ (86400×1×10^7)` = **115,74**, ne 1 157,4. Checker (`check_calc_data.py:52`) testuje `10**14/86400/10**6`, ne tento výraz, takže chybu maskuje.
Oprava: jmenovatel `86400×1×10^6` (= 8,64×10^10 µs/den); v checkeru parsovat/ověřit celý výraz a spočítat 1 157,407.

**B5. PDF 2 má o jednu stránku špatný součet.**
§4.2 (ř. 172): „2 TOC pages + 35 guide pages = 37“; ale strana 1 je cover a TOC jsou 2, takže 1 + 2 + 35 = **38**; při 3 TOC stranách **39**, ne 38. `§8.2` (ř. 284) a Task 4 (ř. 355) počítají `front_pages + 35` správně, takže si plán odporuje.
Oprava: opravit ř. 172 a `TOTAL` ve stampu odvozovat z buildu; assert 38 (nebo 39).

**B6. Task 3 vrací kruhový PyMuPDF link pass, který r1 B7 zakázal.**
§10 (ř. 341): „After multiBuild, add PyMuPDF links for every TOC line; add outline“ přímo proti §8.1 (ř. 275): „no PyMuPDF link pass is needed for PDF 1“. Kdo udělá Task 3 podle ř. 341, znovu řeší `get_toc`/`set_toc` a 0/1-based stránky.
Oprava: ř. 341 smazat nebo přepsat na „outline přes `canv.addOutlineEntry` v `afterFlowable`; žádný PyMuPDF link pass“; pokud PyMuPDF zůstane, výslovně `page = pageNum - 1`.

**B7. Task 4 testuje 30 sekcí, dat má 32.**
§10 (ř. 355): „outline has 6 top-level entries and 30 second-level entries“; `THEORY_TOC` má 32 sekcí (`calc_data.py:470–492`, checker ř. 63) a §8.2 (ř. 282) říká 32. Test by poctivé implementaci spadl.
Oprava: 32; assert `sum(len(s) for _,_,s in THEORY_TOC) == 32` a `len(outline) == 6 + 32`.

**B8. Text-search TOC v PDF 2 bere první výskyt, ne nadpis; dva odkazy míří na špatnou stranu.**
§8.2 (ř. 283, 287) hledá normalizovaný text a bere první hit. Nad skutečnými guide PDF: `Zásobník a fronta` má první hit na s. 1 (tělo), nadpis je na s. 2; `Binární vyhledávací strom (BST)` první hit s. 1, nadpis s. 3. Filtr na velikost písma 13 pt dá správně s. 2 a s. 3.
Oprava: hledat jen spany s velikostí nadpisu (13 pt), nebo použít outline/anchory jednotlivých guide; prohledávat až od `front_pages + 1`; assert, že cíl odkazu = strana nadpisu podle fontu.

**B9. Glyph gate je v rozporu s vlastními daty; build by na sobě spadl.**
§9 (ř. 299) zakazuje U+2080–209C a U+2070–207F, ale labely mají `3F9₁₆` (U+2081/2086), `1101₂` (U+2082), `KEY_LABEL["inv"] = "x⁻¹ (C)"` (U+207B). Task 5 (ř. 362) zakazuje `□`, ale `KEY_LABEL["xbox"] = "x□ (HEX)"` a text plánu sám `x□` používá. Buď text layer obsahuje zakázané glyfy, nebo se klávesy nedají popsat.
Oprava: v datech držet plain labely (`3F9 (hex)`, `x^2`, `x^-1`, `x^[]`) a převádět až v rendereru; sken rozšířit na U+00B2/B3/B9 a U+207A–207E; kontrolu `□` omezit na text mimo názvy kláves.

**B10. Figurky jsou při 62 mm nečitelné a badge kolidují s popisky.**
§7.1 (ř. 247): badge r=19 px a číslo 26 px při fotce 62 mm → 26/1500×62 mm ≈ 1,07 mm ≈ **3 pt**, hluboko pod §9 (ř. 296) „minimum 8 pt“. §7.3 (ř. 261): výsledek 18 px při 88 mm ≈ **5,9 pt**, také pod minimem. `3-photo.png`/`7-photo.png` mají čísla na popiscích `BIN`, `Rnd`, `log`; `7-screen.png` má výsledek 18 px.
Oprava: fotku zvětšit na 90–100 mm, nebo číslované badge zrušit a používat keycap strip; číslo badge ≥ 8 pt při finální šířce; výsledek na mocku ≥ 24 px; přidat gate „vytiskni v 100 % a přečti každé číslo“.

## 3. Vážné (majors)

**M1. Mode tag lže.** §7.3 (ř. 259) předepisuje `[Math]`/`[LineIO]` v Calculate; zařízení bracket tag v Calculate nemá, jen malé indikátory Math/Deg (manuál `manual-p5.png`). `calc_figures.py:74–82` navíc pro výsledky `11000`, `000000ED`, `2050...` nemá branch, takže `2-screen.png`, `3-screen.png`, `7-screen.png` ukazují `[Base-N]`, což na displeji nikdy není. Oprava: tag odvodit ze skutečné báze (`[Dec]`/`[Hex]`/`[Bin]`/`[Oct]`); v Calculate tag vynechat nebo dát mimo obrazovku.

**M2. Labely kláves nejsou módově závislé.** `xbox` je v Base-N HEX, ale v Calculate `x^□`; totéž `log`/`ln`/`x2`/`minus`/`dms`/`inv`/`sin..tan`. `KEY_LABEL` (`calc_data.py:58–80`) má jediné `x□ (HEX)`, takže kroky rodin 4–6 a 8 ukážou u mocniny/faktoriálu „(HEX)“. Oprava: `label_for(key, mode)` a render podle módu; upravit §3.5 (ř. 85).

**M3. Cesta k n log n nepočítá n log n.** §3.5 (ř. 100) a `calc_data.py:317–326` počítají jen `log(2, 1×10^6) = 19,93`; sekundy vyjdou jen proto, že n = 10^6 a 1 µs × 10^6 = 1 s. Pro jiné n to neplatí. Oprava: `1×10^6 × log(2,1×10^6) × 1×10^-6` nebo v textu výslovně uvést násobení n a převod µs.

**M4. Task 3 netestuje všech 18 displejů.** §10 (ř. 343) tvrdí „all 18 cases“, ale chybí `000000ED`, `1.099511628×10^12`, `2147483648`; `3` a `8` jsou substringy. Oprava: seznam `display` stringů přesně po jednom na case a test rovnosti, ne substring.

**M5. Range test v Task 1 je neproveditelný a má špatnou mez.** §10 (ř. 316): `abs(int(exact)) <= 2_147_483_647`; `exact` obsahuje mezery a komentáře (`"1 125 899 906 842 624"`, `"000000ED; ..."`), `int()` spadne; dolní mez −2 147 483 648 je platná, ale `abs(...) <= 2 147 483 647` ji zamítne. Oprava: přidat numerické `value: int | None` a testovat `-2_147_483_648 <= value <= 2_147_483_647`.

**M6. Chybí test mapy A–F a odpovědi 1c.** Task 1 (ř. 315) ho slibuje, `check_calc_data.py` ho nemá. Oprava: `AF = {"A": "minus", "B": "dms", "C": "inv", "D": "sin", "E": "cos", "F": "tan"}` a assert, že E1 1c obsahuje `dms`, ne `tan`.

**M7. Task 4 bere entry z markdownu, §6/§8.2 z whitelistu.** §10 (ř. 353) „entries from markdown headings“ proti §6 (ř. 239) a §8.2 (ř. 282) „THEORY_TOC, not parsed from markdown“. Oprava: používat `THEORY_TOC`, assert 6/32. Témata v datech navíc neodpovídají obálkám guide: `1a` „Čísla a datové typy“ vs „Čísla a numerické datové typy“, `1b` „Algoritmy a složitost“ vs „Algoritmy a výpočetní složitost“, `2b` „Pole“ vs „Pole a operace na něm“, `3b` „Stromy“ vs „Stromy I“.

**M8. Task 2 slibuje výstupy, které neexistují.** §10 (ř. 323) čeká `{code}-keys.png` a `render_keymap`; `calc_figures.py` vyrábí jen `key-*.png` a `render_keymap` nemá; v `work/calc-fig/` není žádná `*-keys.png` ani mapa. Oprava: doplnit generátory, nebo změnit interface a výstupní jména; per-step strip (r1 M10) stále chybí.

**M9. Rozpočet stránek je nedoložený.** §4.1 (ř. 150) dává fotce 62×116 mm, screen 88 mm, k tomu tabulku kroků, „Další případy“ a chyby; u rodin 1 a 4 se 4 cases to na jednu stránku nevejde. §4.1 (ř. 127) pripouští „some 2 pages“, ale Task 3 (ř. 342) asserts 14–18; při dvou rodinách na 2 strany je 18–20. Oprava: stránkový rozpočet na rodinu a assert až po layoutu, nebo povolit 2 strany a upravit TOC i rozsah.

**M10. Exercise odpovědi nemají display hodnoty.** `calc_data.py:452` dává u E2 jen exact (`1 099 511 627 776`, `15 511 ...`), ale guide slibuje exact/display; zařízení ukáže `1.099511628×10^12` a `1.551121×10^25`. Oprava: doplnit obě hodnoty.

## 4. Drobné (minors)

- `0x0084` a `0x0802` jsou zkrácené; zařízení má `00000084` a `00000802` (§4.1 ř. 162, `calc_data.py:383/465`). Označit jako 16bitovou zkratku, nebo psát 8 číslic.
- Determinismus (§9 ř. 302) není v Task 5 testován; přidat druhé buildování a porovnání textové vrstvy.
- `check_calc_data.py:61` testuje `len(TOC_PDF1) >= 14`, plán §6 (ř. 239) říká 16; srovnat na `== 16`.
- `why` limit je v plánu 90 znaků, checker povoluje 95 (`check_calc_data.py:79`).
- `Case.exact` default na `result` (`calc_data.py:98–100`) maskuje chybějící exact; vyžadovat explicitní hodnotu tam, kde se liší.
- §7.1 (ř. 245) tvrdí „~235 dpi at 62 mm“; 759 px / 62 mm = 311 dpi, 235 dpi je při 82 mm. Upscale na 1500 px je 2× a nic nepřidá.
- `m` v E3 znamená počet sloupců, ale zadání to neříká (§4.1 ř. 160); doplnit „m = počet sloupců“.
- §3.1 (ř. 33) neuvádí `manual-p25.png` (tisk. 24), přitom právě ta nese převod a OPTN příklady; doplnit.
- Dvě čísla stránek (guide `strana X / 6` a `PDF s. N`) jsou vysvětlená, ale zůstávají vizuálně matoucí; zvážit překrytí staré patičky.
- `TOC_PDF1` názvy E1–E3 neodpovídají `Exercise.title` (`Převody a sčítání`), builder musí předponovat; sjednotit.

## 5. Skóre

| Oblast | Body |
|---|---|
| Soulad se zadáním a rozsah | 4/5 |
| Číselná správnost | 8/10 |
| Sekvence a obrazy displeje | 4/12 |
| TOC, linky, merge | 6/10 |
| Implementovatelnost a datový model | 5/8 |
| Testy a akceptační brány | 3/5 |
| **Celkem** | **30/50** |

**Verdikt: REVISE.** Klíčové cesty jsou už konkrétní a číselně až na E2(c) správné; nativní reportlab kotvy jsou dobré rozhodnutí. Plán ale stále ukazuje na displeji komentáře místo toho, co zařízení opravdu zobrazí, souřadnice nejsou středy kláves, PDF 2 má špatný součet stran a tři testovací brány (range, 30 vs 32, glyph `□`) by poctivou implementaci shodily. Po opravě B1–B10 a M1–M10 může jít do r3.
