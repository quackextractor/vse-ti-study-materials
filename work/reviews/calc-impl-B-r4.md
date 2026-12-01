# Implementace – revize B (proti plánu a novému záměru), kolo 4

Recenzent B, 2026-11-30, read-only. Metoda: PyMuPDF (text, odkazy, cíle, razítka, glyfy), vizuální kontrola renderu p2, p4, p7, TOC PDF 2 a výřezu klávesnice, přepočet všech čísel, oba checkery.

## Verdikt: REVISE. Skóre 36/50 (r3: 42/50 – regrese po sloučení).

Nový záměr je v PDF skutečně proveden: žádná „Část 1/Část 2“, každá rodina má hned po sobě `Chytáky` a blok `Zkus sám` + `Řešení`, kryt i obsah s tím počítají (`8 témat: řešené příklady + cvičení k vyzkoušení hned po tématu`, s. 1), řetězec „Část“ se v textu nevyskytuje. To je správně a je to hlavní přínos této revize. Blokuje ale faktická chyba na displejích první rodiny.

## Blocker

**B1 – s. 4, 5, 6, 7: displej ukazuje špatnou soustavu.** Všechny čtyři mock displeje rodiny 1 mají nahoře výchozí (vstupní) soustavu, ne tu, na kterou se přepíná:
- s. 4 (`1-1`, 3F9→dec): `[Hex]` + `3F9` + `1017` – má být `[Dec]`;
- s. 5 (`1-2`, 14→bin): `[Dec]` + `0000 … 1110` – má být `[Bin]`;
- s. 6 (`1-3`, 7254₈→dec): `[Oct]` + `3756` – má být `[Dec]`;
- s. 7 (`1-4`, 101101011₂→hex): `[Bin]` + `0000016B` – má být `[Hex]`.

Příčina: `work/scripts/calc_figures.py:73-74` bere `case.tag.split('→')[0]`, tedy zdrojovou soustavu. Oprava: každému `Case` dát cílovou soustavu (např. `tag="Hex→Dec"` → číst část za šipkou) nebo v `render_screen` určit tag z posledního kroku / `result` (BIN 2×16 bitů → Bin, 8 hex znaků → Hex, 11 oktalových → Oct, jinak Dec), pak znovu `calc_figures.py` + `build_calc_pdf.py`. Týká se jen rodiny 1; u 2-x, 3-1 a 7-1 tag sedí.

## Majory

**M1 – s. 20, 21: sloupec Displej u rodiny 8 ukazuje výraz, ne výsledek po `=`.** `8-1` krok 2 končí `=` a v Displeji je `log(2,16)−1` (zařízení ukáže `3`), krok 3 končí `=` a je tam `2^3` (ukáže `8`); `8-2` krok 2 končí `=` a je tam `2^31` (ukáže `2147483648`). Mezivýsledek `h = 3` se tak na displeji nikde neobjeví, jen v „Proč“. Oprava v `calc_data.py`: `Step.screen="3"` a `"8"` / `"2147483648"`; výraz nechat v `Zadání`/`screen_expr`.

**M2 – 13× „Calculate“ ve sloupci Displej proti „Math“ na témž displeji.** s. 11, 12, 13, 14, 15, 16, 17, 18, 20, 21 (řádek `MENU → 1`) tvrdí `Calculate`, zatímco obrázek displeje na stejné stránce má `Math`. Plán §7.3 výslovně zakazuje `Calculate` na displeji („in Calculate show `Math`, never `Calculate`“); čtenář vidí na jedné stránce dvě různé hodnoty téhož kroku. Oprava: `Step.screen="Math"` (nebo `Main Menu → Math`) u všech `MENU,1` kroků.

**M3 – s. 14: cvičení 4-1 opakuje řešený případ 4-4.** `4-4 · 2^40` (1.099511628×10^12) a hned pod ním `Zkus sám 1. Vypočítej 2^40.` se stejným výsledkem `1 099 511 627 776`. Student dostane odpověď dvakrát na jedné stránce. Oprava: změnit bod 1 cvičení (např. `3^30`, `2^60`) nebo vypustit případ 4-4 a vrátit rodinu 4 na 3 případy; případ 4-4 je stejně umělé 18. case (v plánu §4.1 rodina 4 obsahuje jen 2^50, 3^40, 50!).

## Minory

1. **s. 2: TOC neobsahuje žádný ze 8 bloků `Zkus sám`.** Po sloučení je cvičení klíčová část, ale skočit na něj nelze; přidat level-2 řádek „Cvičení“ k rodině (nebo ho sloučit s řádkem rodiny).
2. **Mrtvá data `TOC_PDF1`** (`calc_data.py:529-546`, 16 položek) stále obsahuje `Část 1 – osm rodin příkladů` a `Část 2 – tři otevřená cvičení`; builder ji nepoužívá a PDF má 29 položek. `check_calc_data.py` navíc tiskne `16 TOC entries` a `3 exercises` (E1–E3), které se v PDF už nevyskytují. Sladit data s realitou, jinak příští revize ověří neexistující obsah.
3. **Plán není amendovaný**, i když zadání tvrdí opak: `docs/superpowers/plans/2026-11-30-calculator-pdf.md` §4.1 stále popisuje s. 22 „Part 2 intro“, s. 23 „Answers to Part 2“, 34polohové TOC a 22–26 stran; §3.4/§4.1 mají E2 = 2^40 proti PDF 2^45. PDF je napřed, plán zaostává.
4. **ASCII superscripty:** `x-1` na s. 11 („faktoriál SHIFT + x-1“) a s. 7 („C je x-1“) jde číst jako „x minus 1“; na klávese je `x⁻¹`. Použít `<super>-1</super>` nebo `1/x`. Totéž `x^2` jako název klávesy DEC (s. 4, 6, 10, 15) – na klávesnici je vytištěno `x²` a vedle se pro mocninu používá `x□`; hrozí záměna.
5. **Zalomení binárních skupin v popiscích:** s. 8 `… 0000 0000 0001 / 1000.`, s. 19 `… 0000 1000 0000 / 0010.` – 16bitová skupina se láme uprostřed. Vynutit zlom po 16 bitech nebo nedělitelné mezery uvnitř čtveřic.
6. **Řešení hned pod zadáním** (s. 7, 9, 11, 14, 16, 18, 20, 21) ruší smysl „Zkus sám“; zvážit společnou stránku odpovědí nebo řešení až za rodinou. Není v rozporu se zadáním, jen pedagogicky slabší.
7. **Slabé brány:** `check_calc_pdf.py:30-33` ověřuje jen množinu cílových stran, ne „vytištěné číslo == cíl + 1“ pro každou položku; smyčka razítek začíná na indexu 4 (`:76`), takže chybějící razítko na s. 3–5 projde; `check_merged_pdf.py` je stub; PDF 2 tiskne `PDF s. N` bez `/ TOTAL`, ačkoli §8.2 žádá `PDF s. N / TOTAL` (funkční, jen jiný text).

## Ověřeno bez závady

- **Nový záměr:** 8× `Chytáky` na posledním případu rodiny (s. 7, 9, 10, 14, 16, 18, 19, 21) a 8× `Zkus sám` hned po rodině (s. 7, 9, 11, 14, 16, 18, 20, 21). Dvě cvičení přetékají na další stranu (3 → s. 11, 7 → s. 20), ale vždy před nadpisem následující rodiny. Žádná „Část 1/2“.
- **Checkery:** `python work\scripts\check_calc_data.py` → `OK calc data: 8 examples, 18 cases, 3 exercises, 8 practice sets, 16 TOC entries`; `python work\scripts\check_calc_pdf.py` → `PDF1 (22, 29, 29, 18, {})`, `PDF2 (37, 39, {})`, `OK calculator PDFs`.
- **TOC PDF 1:** 29 položek, všech 29 vytištěných čísel odpovídá skutečné straně (1-1→4, 1-2→5, 1-3→6, 1-4→7, 2→8, 2-1→8, 2-2→9, 3→10, 3-1→10, 4→11, 4-4→14, 5→15, 5-2→16, 6→17, 6-2→18, 7→19, 7-1→19, 8→20, 8-1→20, 8-2→21, Tahák→22); 29 odkazů, cíl = číslo − 1; tečkovaní v jedné linii, čísla vpravo (vizuálně s. 2).
- **Teorie:** 37 stran = 1 obálka + 1 TOC + 35; TOC na jedné straně, 6 témat + 32 sekcí, všech 38 titulů nalezeno na vytištěné straně; 38 odkazů se shodou cíl = číslo − 1; outline 1+6+32; razítko `PDF s. N` na s. 1–37 a vždy N = skutečná strana; obálka `35 stran … 30. 11. 2026`.
- **Glyfy:** žádný z U+2080–209C, U+2070–207F, U+00B2/B3/B9, `■`, `\ufffd`, žádné `<sub>`/`<super>`/`TODO`; `□` jen 13× v názvu klávesy `x□`.
- **Čísla a klávesy (přepočteno):** 3F9=1017; 7254₈=3756; 101101011₂=553₈=16B₁₆; 1101+1011=11000₂; 101101+111011=1101000₂; −19 → FFFFFFED, AND FF → ED; 2^50, 3^40, 50!, 2^40, 2^31; (10^6)²/8,64×10^10=11.57407407; log₂(10^6)=19.93156857; 1012/1024; 6403 AND 2054 = 2050 = 0802 = {1,11}; log(2,16)−1=3, 2^3=8.
- **Cvičení (přepočteno):** 2A7₁₆=679=1010100111₂, 100101₂=45₈=25₁₆; 1101+1001=10110₂=22, 2A+3F=69₁₆=105; −37=FFFFFFDB/DB, −1=FF; 2^40, 30!; 115 740,7 dne, 2 657,5 s; 3056/3120; {2,12}=4100=00001004₁₆, 4613; h=5/32, h=20/1 048 576. Klávesové cesty k nim sedí (včetně `(-)` pro A a `tan` pro F).
- **Kroužky:** výřez s. 4 při 2× zvětšení – kroužky přesně na MENU, 3, x²(DEC), x□(HEX), tan(F), 9, =; žádný kroužek na klávese, která v kroku není.
- **Rozsah:** 18 případů na 18 stránkách, 18 unikátních screen xref, 22 stran v plánovaném rozsahu.

## Souhrn pro opravu

Povinné: B1 (tagy s. 4–7), M1 (Displej s. 20–21), M2 (`Math` místo `Calculate`), M3 (duplicitní 2^40 na s. 14). Doporučené: minory 1–3 kvůli další revizi a minory 4–5 kvůli čitelnosti.
