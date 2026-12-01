# Review A, round 2 (as-is): šest studijních taháků po opravách

Recenzent A, pohled „tak, jak to je“. Hodnotím hotové PDF v `work/out/` (`01-1a-cisla.pdf` … `06-3b-stromy.pdf`), ne plán. Čísla stran jsou strany PDF. Citace jsem ověřil v textu PDF a na vlastních renderech.

**Důležité pro další recenzi:** PNG v `work/render/` **neodpovídají** současným PDF. `work/render/3a-03.png` a `05-3a-logika-03.png` ještě ukazují „séčky“, box `0 0 → ¬x2` a „x2 ∨ ¬x2 = 1“, ačkoli v PDF už je `1 0 → x1 ∧ ¬x2`, `x2 ∧ ¬x2 = 0` a „sčítačky“. `work/render/1a-*.png` má 6 stran, PDF má 5. Kdokoli bude hodnotit z těchto renderů, uvidí starou verzi. Před dalším kolem je vygenerovat znovu.

## Skóre

| Kritérium | Známka | Stručné odůvodnění |
|---|---:|---|
| Srozumitelnost | 4 | Výklad má linku a každý blok končí příkladem s čísly; nejhustší zůstává REAL v 1a (tři odstavce výpočtů za sebou). |
| Přesnost | 3 | Většina aritmetiky sedí (ověřeno: převody, doplněk, Big-O důkaz, tabulka časů, adresy, UDNF/UKNF, QM). Zůstává jedna špatná ukázka bitového AND v 2a a jedno zaokrouhlení, které je ve skutečnosti ztruncování. |
| Hustota | 3 | 1a 1746 slov (strop 1400, +25 %), 3b 1633 (+17 %), 3a 1499 (+7 %), 2a 1470. 1a při opravách ještě narostla z 1682 na 1746. |
| Čeština | 4 | „séčky“ i „s n = 2³¹ uzlů“ jsou opravené; zůstávají „zatočí modulem“ a „projít prvních i uzlů“. Diakritika a sazba v pořádku. |
| Vizuály | 4 | Obr. 1 v 3a teď učí správný minterm, 1b-1 má správnou anotaci, 3b-3 má doplněné „…“ děti. Slabina: jediné dítě v BST je pořád nakreslené svisle. |
| Zkoušková použitelnost | 4 | Kvízy obsahují výpočty (kruhová fronta, adresa v matici, split, výška). 1b ale pořád netestuje pseudokód, který sám slibuje. |
| Layout | 4 | Žádný surový markdown, žádný osiřelý nadpis, žádná strana nad 50 % prázdná (maximum 42 %, 2a s. 5). Odpovědi ale zůstávají na stejné straně jako otázky ve čtyřech ze šesti taháků. |
| Celkově | 4 | Sada je použitelná; blokuje ji jediná špatná bitová řádka v 2a. Zbytek jsou dvě staré vážné vady, které se nepodařilo dopravit do nuly, a kosmetika. |

## Ověření 18 bodů ze zadání

| # | Bod | Stav | Doklad |
|---:|---|---|---|
| 1 | 3a-3 ukazuje řádek 10 a UDNF `x1 ∧ ¬x2` | **opraveno** | 3a s. 3: boxy „1 0“ → „x1 ∧ ¬x2“ → „x1 ∧ ¬x2“; tabulka nad tím má minterm jen u řádku 1 0 |
| 2 | 3b tabulka jako skutečná tabulka | **opraveno** | 3b s. 3: hlavička `operace / vyvážený strom / degenerovaný strom` + řádky hledání, vložení, minimum; žádný `|` v textu |
| 3 | 3b hloubky listů | **opraveno** | 3b s. 1 „list 1 v hloubce 3 a listy 7 a 12 v hloubce 2; výška je 3“; popisek Obr. 1 stejně; obrázek tomu odpovídá |
| 4 | 1a seskupení od zprava, `3A16 = 1110102` | **opraveno** | 1a s. 2: „od nejnižšího bitu (zprava)“, `3A₁₆ = 0011 1010₂ = 111010₂` |
| 5 | 1a REAL: 23 bitů včetně jedničky, žádná implicitní, 28→23 zahodí 5 | **opraveno** | 1a s. 3 „Ukládá se celých 23 bitů mantisy včetně této jedničky“; „posledních pět bitů se zahodí“; Obr. 3 popisek totéž; tahák „23 bitů ≈ 7–8 číslic“ |
| 6 | 1b-1 anotace u n = 20 | **opraveno** | 1b s. 2: „2^20 ≈ 1,0·10⁶“ u konce osy, `2^n` plná vs `n²` čárkovaná |
| 7 | 3a UKNF zdůvodnění `x2 ∧ ¬x2 = 0` | **opraveno** | 3a s. 3: „(distributivita a x2 ∧ ¬x2 = 0)“ |
| 8 | 3a „sčítačky“ | **opraveno** | 3a s. 3: „ALU kombinuje sčítačky, posuvy a logické operace“ |
| 9 | 2a hash sloupec `—` u začátku | **opraveno** | 2a s. 3 tabulka: `přístup k i-tému prvku —`, `vložení na začátek —`, `mazání na začátku —`; hned na začátku s. 4 věta „Hashovací tabulka nemá »začátek«“ |
| 10 | 3b min/max v pravém řetězu | **opraveno** | 3b s. 3: „minimum kořen 5, tedy O(1); maximum je na konci, O(n)“, tabulka `minimum … O(n) v nejhorším případě` |
| 11 | 3b split vnitřního 4-uzlu | **opraveno** | 3b s. 4: „U vnitřního 4-uzlu se dělí i jeho čtyři potomci: dva zůstanou vlevo, dva jdou s novým pravým bratrem.“ |
| 12 | 2a bitové řetězce | **částečně — viz B1** | 2a s. 3: `P = 11111 11111 11111`, `M = 11000 00010 01100`; průnik je napsaný špatně |
| 13 | 1b obsahuje `3^n` | **opraveno** | 1b s. 1 „exponenciály 2n, 3n ne“; tahák „2n, 3n, n!, nn“ |
| 14 | 1a příklad dělení | **opraveno** | 1a s. 3: „Při dělení se mantisy dělí a exponenty odečítají: …“ (hodnota správně, zaokrouhlení viz m1) |
| 15 | 3b použití stromů | **opraveno** | 3b s. 4: ID zákazníka, vyhledání transakce, rozsah dat, účtová hierarchie, kategorie produktů, nejkratší cesta |
| 16 | žádné Unicode superscripts | **opraveno** | sken všech šesti PDF: 0 výskytů ⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ |
| 17 | badge minuty = slova/200 + 0,25·obrázky | **opraveno** | 1a 9,5 (8,73+0,75), 1b 6,5 (6,01+0,5), 2a 7,8, 2b 7,8, 3a 8,0, 3b 8,9 — všechny sedí |
| 18 | layout: markdown, osiřelý nadpis, prázdná strana, odpovědi | **částečně** | žádný `|`, `**`, `#` ani „- “ v těle; žádná strana nekončí nadpisem; max. prázdno 42 % (2a s. 5); odpovědi na stejné straně jako otázky v 1a, 1b, 2b, 3a |

## Blokující vada

### B1. 2a: průnik množin má špatný bitový řetězec

**Severity:** blocker
**PDF:** `03-2a-datove-struktury.pdf`, s. 3 (sekce Množina, bitset a hashovací tabulka)
**Citace:** „Příklad: P = {0, …, 14} a M = {0, 1, 8, 11, 12}. Zapsáno po pěti bitech (indexy 0–4, 5–9, 10–14): P = 11111 11111 11111, M = 11000 00010 01100; průnik M ∩ {1, 2, 11} = 01100 00000 01000.“

**Proč je to špatně:** `M ∩ {1, 2, 11}` je `{1, 11}`, protože dvojka v M není. Řetězec `01100` ale znamená bity 1 a 2, tedy `{1, 2}` — je to řetězec samotné masky `{1, 2, 11}`, ne průniku. Student, který si to přepočítá (a přesně to má udělat), dostane jiný výsledek než tahák, a to hned v jediném konkrétním příkladu bitového AND. Zároveň tím příklad pořád neukazuje samotnou operaci, jen dva zápisy.

**Přesná oprava:** nahradit větu za
„… M = 11000 00010 01100. Průnik s množinou {1, 2, 11} (řetězec 01100 00000 01000) je {1, 11}: 11000 00010 01100 AND 01100 00000 01000 = 01000 00000 01000.“
Tím je vidět operand, operace i výsledek a řetězce sedí na definici o dva řádky výš.

## Vážné vady

### M1. 3b: jediné dítě je pořád nakreslené svisle, z obrázku nelze ověřit BST
**Severity:** major (nesplněný bod 14 z prvního kola)
**PDF:** `06-3b-stromy.pdf`, s. 3, Obr. 2
**Citace:** hrany 7 → 10 a 14 → 12 jsou svislé/obloukové bez vodorovné složky; popisek „10 je pravé dítě 7 a 12 levé dítě 14“ to musí říkat za obrázek.

**Proč je to špatně:** U BST je levé/pravé dítě definiční vlastnost a student má na obrázku poznat, že 10 > 7 patří vpravo a 12 < 14 vlevo. Svislá hrana to neukáže, takže obrázek neumí potvrdit, že jde o BST; informaci nese jen popisek.

**Přesná oprava:** v `work/scripts/make_figures.py` u uzlů 7 a 14 přidat neviditelného sourozence (`style=invis`) nebo posunout dítě o pevnou vodorovnou vzdálenost doprava/doleva, aby hrana měla viditelný sklon. Levý syn vždy doleva, pravý doprava.

### M2. 1b: kvíz pořád netestuje pseudokód, který tahák slibuje
**Severity:** major (nesplněný bod 16 z prvního kola)
**PDF:** `02-1b-algoritmy.pdf`, s. 1 a 4
**Citace:** „Co musíš umět: napsat algoritmus pseudokódem s jasným vstupem a výstupem“; „Formalizace se v předmětu boduje“; kvíz 1–5 = selection sort, důkaz O(n²), O vs Θ, 2⁵⁰, rychlejší procesor.

**Proč je to špatně:** Dovednost, kterou tahák sám označí za bodovanou, si student nikde nevyzkouší. Na zkoušce ho potká zápis cyklu, ne pátý přepočet 2⁵⁰.

**Přesná oprava:** přidat 6. otázku „Napiš pseudokód lineárního hledání s návratovou hodnotou a urči počet porovnání v nejhorším případě“ a odpověď na s. 4 (stačí 4 řádky kódu + „n porovnání, O(n)“).

### M3. Rozpočet slov: 1a a 3b jsou nad stropem a 1a při opravách narostla
**Severity:** major
**PDF:** `01-1a-cisla.pdf` s. 1 (1746 slov), `06-3b-stromy.pdf` s. 1 (1633 slov), `05-3a-logika.pdf` s. 1 (1499 slov)
**Citace:** badge „1746 slov“ / „1633 slov“ / „1499 slov“; strop je 1400.

**Proč je to špatně:** 1a je 25 % nad stropem a proti prvnímu kolu (1682) ještě vyrostla, protože opravy přidaly text, ale nic se nevyhodilo. Čtecí doba 9,5 minuty je na „tahák na 15 minut“ v pořádku, ale hustota textu na stránce je na hranici: s. 1–3 jsou zaplněné na 92 %.

**Přesná oprava:** v 1a vypustit větu „Slide v tomto místě vytiskl 0,8539739…“ (~25 slov), zkrátit odstavec o sčítání mantis (~40) a připomínku Pythonu `0,1 + 0,2` (~25), zkrátit chyták „−128 je jediné číslo bez kladného protějšku“ na jednořádkový (~15). V 3b zkrátit odstavce o hledání v 2-3-4 stromu a vypustit jednu položku z „Kde se stromy používají“ (~40). Cíl: 1a ≤ 1450, 3b ≤ 1450.

## Menší vady

| # | Kde | Citace / jev | Proč a jak opravit |
|---:|---|---|---|
| m1 | 1a s. 3 | „… = 0,276073593605935·10⁻¹, po uložení na 7 číslic 0,2760735·10⁻¹“ | Osmá číslice je 9, takže správné zaokrouhlení je `0,2760736`, ne `0,2760735`. Text o pár řádků výš chválí správné zaokrouhlení u násobení, tady ho sám porušuje. Nahradit `0,2760735` → `0,2760736`, nebo napsat „ztruncujeme na 0,2760735“. |
| m2 | 1a s. 3 | „Slide v tomto místě vytiskl 0,8539739; správné zaokrouhlení sedmé číslice je 0, takže používej 0,8539730.“ | Archivalní šum, student slide nevidí. Vypustit (zároveň šetří slova do M3). |
| m3 | 3b s. 4, Obr. 3 | levý panel = 4-uzel před splitem, pravý = po splitu, ale žádný není označen „před“ / „po“ | Student musí pořadí panelů uhodnout z popisku. Dopsat nad panely `před` a `po` (nebo „split“ mezi ně), jinak obrázek neříká, který stav je který. |
| m4 | 1a, 1b, 2b, 3a – poslední strana | kvíz, Tahák a Odpovědi na jedné straně | Odpovědi jsou sice pod Tahákem, ale na dohled. 2a a 3b to mají správně (otázky na jedné, odpovědi na další straně). Sjednotit stejně jako 2a. |
| m5 | `work/render/*.png` | `3a-03.png` ukazuje „séčky“ a `¬x2`; `1a-*.png` má 6 stran | Rendery jsou ze staršího buildu než PDF (18:18:40). Přegenerovat, jinak každá další recenze (i lidská) uvidí neopravenou verzi. |
| m6 | 2a s. 3, 4 a 5 | „Indexy se zatočí modulem“; „seznam musí projít prvních i uzlů“ | „pomocí modula“ / „projít prvních i uzlů“ → „projít i uzly“. Zbytek bodu 28/29 z prvního kola. |
| m7 | všechny, badge | „9.5 min čtení“, „6.5 min“, „8.0 min“ | Česká desetinná čárka: „9,5 min“, „6,5 min“, „8,0 min“. V textu je čárka správně, jen badge používá tečku. |
| m8 | 3a s. 1, 3b s. 1 | „Co musíš umět“ má 6, resp. 7 bodů | Strop je 5. V 3a sloučit „Postavit UDNF a UKNF…“ s „Zminimalizovat DNF…“; v 3b sloučit „Projít strom…“ s „Vložit do BST…“. |
| m9 | 2a s. 5 vs s. 3 | tahák „bitset: operace bitovým AND/OR/XOR“ vs tělo „rozdíl AND NOT a doplněk NOT“ | Tělo XOR pro bitset nikdy nezavede. Sjednotit: rozdíl `AND NOT`, symetrický rozdíl `XOR`. |
| m10 | 2b s. 2, Obr. 2 | šedá šipka „realokace: nové pole, kopie referencí“ visí do prázdna pod levým panelem | Šipka nevede k pravému panelu, vypadá jako zbloudilá anotace. Protáhnout od levého pole k pravému, nebo popisek dát pod oba panely bez šipky. |
| m11 | 2a s. 3, Obr. 2 | šipka „front“ protíná buňku s `0`, znak vypadá přeškrtnutý | Ukončit šipku na okraji kruhu, ne uvnitř. |
| m12 | 1b s. 2, Obr. 1 | popisek `O(1)` leží na ose x; legenda i přímé popisky zároveň | Posunout `O(1)` nad osu, legendu vypustit (přímé popisky stačí), `n²` nechat čárkovaně. |
| m13 | 3a s. 4, 3b s. 5 vs ostatní | Chytáky jsou holé odstavce, v 1a/1b/2a/2b oranžové boxy | Sjednotit styl napříč sadou, jinak 3a/3b vypadají jako jiný dokument. |
| m14 | 2a s. 1–2 | s. 1 končí 17 % nad okrajem, Obr. 1 začíná až na s. 2 | Sekce „Pole a spojový seznam“ doběhne na s. 1 a její obrázek je přes list. Zmenšit obrázek o ~30 pt nebo zkrátit první dva odstavce, aby se vešel pod sekci (bod 10 z prvního kola, dnes už jen kosmetika). |
| m15 | 3b s. 4 | „Klíče v uzlu jsou vzestupně“ | „jsou vzestupně seřazené“. |
| m16 | 3b s. 5 | strana končí na 59 %, 34 % prázdna | Není to už 58 % jako v kole 1, ale kvíz + Chytáky by se vešly i s prvním odstavcem „Vyvážené stromy“; zvážit přesun. |

## Co funguje

- **Obr. 1 v 3a je teď skutečný učební obrázek:** řádek 10 → minterm `x1 ∧ ¬x2` → totéž v UDNF, hned pod tabulkou se stejným výsledkem. Student vidí jeden mechanismus třikrát.
- **3b je obsahově nejlepší za poslední kolo:** tabulka operací je čitelná, min/max v řetězu je vysvětlený správně a split má doplněné „…“ děti, takže 4-uzel už nevypadá jako neplatný strom.
- **Aritmetika, kterou jsem přepočítal, sedí:** `3F9,0C₁₆ = 1017,046875`, `7254₁₀ = 16126₈`, `2⁵⁰ = 1 125 899 906 842 624`, tabulka časů pro n = 10⁶ (19,93 s / 11,57 dne / 31 700 let), `c = 4, n₀ = 2` u důkazu O(n²), adresy 1024/1028, `(2 − 6 + 8) % 8 = 4`, split 6 do BST, výška 3 u 15 uzlů.
- **Quiz 2a Q6 a 2b Q5 nutí počítat**, ne jen poznávat; 3b Q1–Q2 také.
- **Odpovědi v 2a a 3b jsou na samostatné straně** — vzor, který mají ostatní následovat.
- **Badge drží jednotný formát** a minuty odpovídají slovům i obrázkům ve všech šesti.

## Proč gate pořád nezachytí hlavní věci

`check_guides.py` projde i s B1. Kontroluje znaky, přetečení a badge, ale ne to, jestli je přepočítaný příklad správně. Návrh na doplnění: (a) u každého bitového řetězce v textu ověřit, že množinová operace v téže větě odpovídá řetězci, (b) odmítnout `work/render/*.png`, které jsou starší než PDF nebo mají jiný počet stran, (c) varovat, když je „Odpovědi“ na stejné straně jako „Rychlokvíz“, (d) varovat při počtu slov nad 1400 a při více než 5 bodech v „Co musíš umět“, (e) varovat u obrázku se dvěma panely, který nemá popisek „před“/„po“.

## Verdikt

**Revize, ale malá.** Z 18 bodů je 16 opraveno bezchybně a 2 částečně (bitset, odpovědi); mimo seznam zůstávají dvě vážné vady z prvního kola (chybějící otázka na pseudokód v 1b, svislé hrany dítěte v 3b). Obsahově je sada připravená: jediné, co reálně mate studenta, je bitový řetězec průniku v `03-2a-datove-struktury.pdf` s. 3 — oprava na jeden řádek. Po opravě B1 a M1–M3 (dohromady práce na hodinu, žádné přestavování) je to „ship“.