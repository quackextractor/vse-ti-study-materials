# Recenze plánu: Kalkulačka ve cvičeních (kolo 1)

**Verdikt: REVISE**
**Skóre: 25/50**

Ověřováno proti: fotografii `C:\Users\Soul\Downloads\fx-991EX_F.png` (759×1420), manuálu `C:\Users\Soul\Downloads\fx-570_991EX_EN.pdf` (46 s., zejm. tisk. s. 23–24), `work/manual-fx991.txt`, šesti guide PDF v `work/out` (35 s. celkem) a markdownům `work/content` (74× `##`, 3× `###`).

Metoda: překreslení souřadnic z §3.2 na fotku, přepočet všech čísel v Pythonu, kontrola API reportlab/PyMuPDF/pypdf, test textové vrstvy a patek existujících PDF, porovnání klávesových cest s manuálem.

## Blokery (must fix)

**B1. Plán neobsahuje ani jednu konkrétní sekvenci kláves.**
§4.1 popisuje rodiny, §6 definuje `Step(keys, screen, why)`, ale nikde není skutečné pořadí stisků. Task 1 (§10) testuje jen `len(EXAMPLES)==8`, existenci klíčů a `screen <= 34` znaků. Špatná sekvence, např. `HEX` před `=` při převodu, projde.
Oprava: přidat do §3.6 tabulku „sekvence“ pro každý podpříklad: mode, klávesy v pořadí, displej po každém kroku, finální displej. Ověřit proti manuálu (tisk. s. 24: `DEC 15×37 =` → `555`, pak `HEX` → `0000022B`; `11₂+1₂` → dva řádky po 16 znacích; `OPTN 3` pro and). Task 1 musí porovnávat první displej sekvence s očekávaným stringem, ne jen strukturu.

**B2. Odpověď 1c je chybná.**
§4.1, řádek 131: „1c `tan`“. Podle §3.3 a manuálu (tisk. s. 23) je B = `°'"`, `tan` je F. Plán tak odporuje vlastním faktům.
Oprava: odpověď `°'"` (dms), doplnit test mapování A–F = `[−, °'", x⁻¹, sin, cos, tan]` a otázku formulovat na label klávesy, ne na písmeno.

**B3. Datový model neumí zapsat potřebné sekvence.**
§6 `KEYS` nemá `(`, `)` ani čárku; Task 1 omezuje krok na 1–5 kláves. `log(a,b)` potřebuje `log, 2, SHIFT, ), 1, ×10^x, 6, )` = 8 kláves; `Not` potřebuje `)` (manuál: `OPTN 2 Not 1010 ) =`). Model to neumožní.
Oprava: přidat `lparen`, `rparen`, `comma` (nebo chord `("SHIFT", ")")`), povolit 1–8 kláves na krok a testovat, že `log`, faktoriál a `Not` mají uzavírací klávesu.

**B4. Přesná hodnota a hodnota na displeji jsou slitá do jednoho stringu.**
§3.4 dává přesná celá čísla: `3^40 = 12 157 665 459 056 928 801`; fx-991EX zobrazí `1.215766546×10^19`. Totéž `2^50`, `2^40`, `25!`, `50!`. §6 má jediné `Example.result`, §7.3 kreslí jediný výsledek. Mock screen a klíč odpovědí potřebují různé stringy.
Oprava: `Example.exact` a `Example.display`; `Step.screen` vždy display; testovat oba; v odpovědích uvádět „přesně … / na displeji …“.

**B5. 32bitový rozsah a volba módu nejsou rozhodnuté.**
§3.3 správně říká 32bit signed, ale §3.4/rodina 8 používají `2^31`; v Base-N to je `−2147483648` (manuál: −2147483648..2147483647). `2^50` a `3^40` v Base-N nejdou vůbec, protože exponenty nejsou podporované. §6 má `mode`, ale žádný task ho nenastavuje ani netestuje.
Oprava: F1–F3 a F7 = Base-N; F4–F6 a F8 = Calculate; přidat krok 0 `MENU 3` / `MENU 1`; test, že žádný Base-N příklad nepřekročí 2147483647.

**B6. `EXAMPLES` = 8 neodpovídá 18 podpříkladům.**
§4.1: F1 má 4 převody, F2 2, F3 2 (32bit + low byte), F4 3, F5 2, F6 2, F8 2 = 18. §6 tvrdí přesně 8 a Task 1 to assertuje; každý `Example` má 3–6 kroků, takže F1 se 4 převody se do jednoho nevejde.
Oprava: `Example.parts: tuple[Part, ...]`, každý `Part` má vlastní kroky a displej; nebo `EXAMPLES` = 18 a `FAMILIES` = 8 jen pro layout. Upravit Task 1 i TOC.

**B7. Link pass v §8.1 je kruhový a míchá 0/1-based stránky.**
§8.1: „open with PyMuPDF; for each TOC entry from `doc.get_toc()` … Add `doc.set_toc` entries“. `get_toc()` čte outline, který vzniká až `set_toc`; reportlab `doc` metodu `get_toc` nemá. Task 3 navíc řadí linky před outline. `LINK_GOTO` má `page` 0-based, reportlab TOC čísla 1-based.
Oprava: použít nativní reportlab kotvy: `canv.bookmarkPage(key)`, `notify('TOCEntry', (level, text, page, key))`, TOC pak sám vytvoří `<a href="#key">`; outline dodat `canv.addOutlineEntry` nebo `set_toc` až nakonec. Pokud zůstane PyMuPDF, cílovou stránku převést `pageNum-1`.

**B8. „Byte-identical“ a stamp na každé stránce si odporují.**
§5, řádek 158: „theory PDFs are inputs and stay byte-identical“. §4.2/§8.2 stampují `PDF s. N` na každou merged stránku; pypdf merge i stamp mění obsah stránek. Byte-identical mohou zůstat jen soubory na disku, ne merged stránky.
Oprava: přeformulovat na „zdrojové soubory na disku se nemění; merged stránky nesou stamp, jejich textová vrstva se liší“; testovat hash šesti vstupů před/po a text stránky bez oblasti stampu.

**B9. Souřadnice v §3.2 nejsou středy kláves a přepočet na 1600 px není definován.**
Podle překreslení: MENU/SHIFT/ALPHA/ON na y=527 leží na tištěných popiscích nad klávesami (klávesy y≈555–610); `0`, `.`, `×10^x`, `Ans`, `=` na y=1267 leží nad spodní řadou (klávesy y≈1285–1355). §7.1 přitom kreslí „line to the key centre“ a Task 2 cropuje 92×72 kolem bodu; crop kolem `0` (1231–1303) zachytí hlavně popisek `Rnd`, ne klávesu. Scale 759→1600 není nikde přepočítán.
Oprava: definovat souřadnice jako středy keycapů v nativním 759×1420, překalibrovat a přidat kontrolu, že bod leží uvnitř keycapu (vzorkovat rohy boxu 60×50); geometrii škálovat `s = 1600/759`, nebo upscale vypustit (759 px při 82 mm je 235 dpi).

## Vážné (majors)

**M1. Binární displej je 32 bitů ve dvou řádcích, ne jeden řádek 34 znaků.**
§7.3 má jediný výsledkový řádek. Manuál (tisk. s. 24) ukazuje `0000 0000 0000 0000 / 0000 0000 0000 0100`. Týká se F1, F2, F7. Oprava: dvouřádkové výsledkové pole 16+16; OCT 11 znaků s nulami, HEX 8 znaků, DEC bez paddingu.

**M2. „Low byte ED“ v rodině 3 nemá krok.**
`FFFFFFED` → `ED` vyžaduje `and FF`; §3.4 tvrdí `ED`, ale sekvence není. Oprava: přidat `OPTN 3 (and) FF =` po `HEX`, nebo tvrzení přesunout do „matematicky“ a na displeji nechat `FFFFFFED`.

**M3. Odpovědi v Part 2 nemají sekvence, přestože §4.1 slibuje „key sequence and result only“.**
Řádek 103 vs řádek 131: slib vs jen výsledky. Oprava: doplnit sekvence, nebo slib změnit na „výsledek a jednořádkový postup“.

**M4. 77 TOC entry s duplicitami rozbije text-search linky.**
`work/content`: 74× `##` + 3× `###`; „Za 60 sekund“ 6×, „Chytáky“ 6×, „Rychlokvíz“ 6×, „Tahák“ 6×. §8.2 hledá text a bere první hit, takže druhá a další instance odkážou na 1a.
Oprava: whitelist 5–6 sekcí na guide, nebo ukládat y-pozice/anchory z TOC buildu; testovat, že každý entry míří do správného guide.

**M5. §8.2 si odporuje u `## Odpovědi` / `## Zdroje`.**
„skip … if they would make the TOC noisy (keep them; they are useful)“. Oprava: rozhodnout; doporučuji skip obou (jsou to back matter) a zafixovat počet entry.

**M6. `toc_pages` je jednou počet TOC PDF, jindy front matter.**
§8.2 `offset = toc_pages`; Task 4 `merged == toc_pages + 35` a `first content == toc_pages + 1`. Pokud `toc_pages` nezahrnuje cover, je vše off-by-one.
Oprava: `front_pages = 1 + len(toc_pages)` a používat všude; assert `first_content == front_pages + 1`; stamp = fyzická stránka.

**M7. Dvě čísla stránek: guide „strana X / 6“ a merged „PDF s. N“.**
TOC ukazuje N, patička guide X/6. Čtenář uvidí dvě čísla. Oprava: starou patičku překrýt bílým boxem a psát `PDF s. N / 38`, nebo stamp umístit vedle a v legendě obojí vysvětlit; přidat vizuální gate.

**M8. Kolizní pravidlo badge je matematicky špatné.**
§7.1: r=26, radius 44, 45° → vzdálenost středů 33,7 px < 52 px průměr; trigger 40 px je také pod průměrem. Badge se překryjí. Oprava: radiální krok ≥ 56 px, nebo margin legendu se šipkami; nebadgeovat každou číslici.

**M9. Layout 82 mm foto + 82 mm screen nechá 120 mm prázdno a hrozí 2 stránky na rodinu.**
§4.1: foto 82 mm je 153 mm vysoké, screen 82 mm je 30 mm; zbytek sloupce prázdný, tabulka kroků pod tím. Při 18 podpříkladech to snadno přeteče 14–18 stránek.
Oprava: foto 55–60 mm, nebo tabulku kroků do pravého sloupce; testovat počet stránek až po layoutu.

**M10. Keycap strip „jeden řádek pro hlavičku tabulky“ neumí 3–6 různých kroků.**
§7.2. Oprava: strip na krok/sekvenci, nebo strip vypustit.

**M11. Mode tag v mocku neodpovídá zařízení.**
§7.3 má `Calculate`/`Base-N`; zařízení zobrazuje `[Dec]`, `[Bin]` atd. a v Calculate žádný mode tag (jen Math/Deg). Oprava: použít bracket tagy; pro Calculate status řádek nebo nic.

**M12. 22px tag při 82 mm je ≈ 7,1 pt, pod minimem 8 pt v §9.**
Oprava: ≥26 px nebo 24 pt.

**M13. Glyph scan v §9 minne ² ³ ¹.**
Scan U+2080–209C a U+2070–207F nezachytí U+00B2/B3/B9, které plán sám používá (`x²`). Oprava: skenovat konkrétní glyfy, nebo zakázat je regexem.

**M14. Testy netestují hlavní rizika.**
Task 3 jen počítá stránky a linky; žádný golden screen, žádný test cílové stránky linku, žádná validace sekvence. Oprava: golden stringy displejů a per-entry target page testy.

**M15. `TOC_PDF1` není definován; `check_calc_data.py` chybí v §5.**
Task 1 ho používá, §5 ho neuvádí. Oprava: definovat typ a doplnit soubor.

**M16. Pevná stránková tabulka §4.1 vs „some 2 pages“.**
Cvičení na s. 12–14 je tvrzení, které při rozdělení rodiny neplatí. Oprava: brát tabulku jako cíl, čísla odvozovat z buildu.

**M17. `m` v E3 je počet sloupců, ne řádků.**
§4.1 E3 „m = 5“; teorie 2b definuje `m` jako počet sloupců. Doplnit do zadání.

## Drobné (minors)

- Všechna čísla §3.4 a Part 2 jsou po přepočtu správně: `2^50=1125899906842624`, `3^40=12157665459056928801`, `50!=3.04140932×10^64`, `2^40=1099511627776`, `25!=15511210043330985984000000`, `2^31=2147483648`, `11.574` dní, `19.93` s, `1157.4` dní, `2050=0x802`, `132=0x84`, `3756`, `553/16B`, `FFFFFFED`, `759/1011110111`, `110100/34`, `2040`, `2104`.
- `hex 0802` a `0x0084` jsou zkrácené; zařízení ukáže `00000802` a `00000084`.
- §7.1 upscale 759→1600 px zbytečně bluří; 235 dpi stačí.
- §3.1 označuje stock render za „photo of the student's“; LCD ukazuje `=Mean(D1:D40)`.
- Task 2 `stddev > 10` projde i téměř prázdný obrázek s jedním badge.
- §9 determinismus není testován.
- Task 3 odkazuje na checker, který vzniká až v Task 5.
- Appendix „error messages“ nemá zdroj; hrozí vymyšlené texty.
- §9 „no English UI labels“ vs vlastní tagy `Dec/Hex`; potřeba výjimky.
- Fixpoint max 3 v §8.2 je zbytečný, ale neškodí.
- TOC „každý řádek ≥4 tečky“ funguje, protože reportlab kreslí ` . ` jako text.

## Odpovědi na 6 kontrolních bodů

1. **Sekvence:** žádná v plánu není. Uvedené obrazy by neodpovídaly: binární výsledky jsou 32bitové dvouřádkové, `−19` se musí zadat v DEC před přepnutím na HEX, `2^50/3^40/2^31` patří do Calculate, `log(a,b)` potřebuje čárku a `)`, `OPTN 3` (and) funguje, faktoriál `SHIFT+x⁻¹` funguje, mocniny v Calculate fungují.
2. **Čísla:** §3.4 i Part 2 jsou až na `1c` správně; chyba je `tan` místo `°'"` a slití exact/display.
3. **TOC/linky:** proveditelné reportlab + PyMuPDF + pypdf, ale plán má kruhové `get_toc/set_toc`, chybějící 0/1-based převod a křehký text-search u duplicit. Nativní reportlab kotvy jsou jednodušší a spolehlivější.
4. **Implementovatelnost:** soubory a tasky jsou jasné, ale model 8 vs 18, nevyužitý `mode`, neúplné `KEYS` a strukturální testy dělají plán neproveditelným bez přepisu datového modelu.
5. **Rozsah:** 8 rodin + 3 cvičení + overlaye + tečkovaný TOC + merge sedí; chybí sekvence a display stringy; scope creep je 77entry TOC a volitelný index.
6. **Byte-identical:** platí jen pro zdrojové soubory na disku; merged stránky se stampem ne. TOC čísla a stampy si sednou jen tehdy, když front matter počítá cover a stamp použije stejné fyzické číslo.

## Skóre

| Oblast | Body |
|---|---|
| Soulad se zadáním a rozsah | 4/5 |
| Číselná správnost | 7/10 |
| Sekvence a obrazy displeje | 2/12 |
| TOC, linky, merge | 5/10 |
| Implementovatelnost a datový model | 5/8 |
| Testy a akceptační brány | 2/5 |
| **Celkem** | **25/50** |

**Verdikt: REVISE.** Plán je dobrá kostra, ale bez konkrétních sekvencí, s chybnou odpovědí 1c, neúplným datovým modelem a kruhovým TOC link passem nemůže projít akceptačními branami.
