# Review A, round 3 (as delivered): šest studijních taháků

Recenzent A, pohled „tak, jak to je“. Hodnotím hotová PDF v `work/out/`, ne plán. Strany jsou strany PDF. Ověřeno: textová vrstva všech 30 stran, rendery `work/render/*.png` (18:35:46, novější než PDF z 18:35:03, počty stran sedí), `check_guides.py` 6× `ok`, `verify_numbers.py` 47/47. Přepočítal jsem ~25 čísel a tři obrázky.

## Skóre

| Kritérium | Známka | Odůvodnění |
|---|---:|---|
| Srozumitelnost | 4 | Každý blok má příklad s čísly; nejhustší zůstává 1a s. 3 (tři výpočty za sebou) a spor o první bit mantisy. |
| Přesnost | 5 | Nenašel jsem chybu: bitset, doplněk, REAL, Big-O důkaz, tabulka časů, adresy, UDNF/UKNF, QM, split i výšky sedí. |
| Hustota | 3 | 1a 1774 slov (strop 1400), s. 1–3 zaplněné na 94–97 %; 3b má naopak stranu na 48 %. |
| Čeština | 4 | Plynulá, vykání drží; zůstávají tři gramatické chyby a míchání „hešovací/hashovací“. |
| Vizuály | 4 | Všech 15 obrázků nese pointu; tři mají vady v detailech (viz m3). |
| Zkoušková použitelnost | 4 | Kvízy nutí počítat (kruhová fronta, matice, split, výška), ale odpovědi jsou na očích. |
| Layout | 3 | Osiřelý nadpis v 2a, prázdná strana v 3b, odpovědi pod otázkami v pěti tahačkách. |
| Celkově | 4 | Obsah je hotový a správný; brzdí ho jen sazba posledních dvou stran. |

## Co je z druhé revize opraveno

| Bod | Stav | Doklad |
|---|---|---|
| B1 průnik bitsetu (2a) | opraveno | 2a s. 3: `11000 00010 01100 AND 01100 00000 01000 = 01000 00000 01000`, tedy {1, 11} |
| B2 REAL a první jednička (1a) | opraveno | 1a s. 3 nese oba výklady (VYUKA s. 34 vs POST s. 12) a trojici „0, čárka, první 1“; s. 4 chyták i kvíz Q4 totéž |
| 1b český název třídění | opraveno | 1b s. 1 „zapsat třídění přímým výběrem“, s. 2 nadpis „Selection sort (třídění přímým výběrem)“ |
| 1b kvíz na pseudokód | opraveno | 1b s. 4 Q6 + odpověď (cyklus, `return True/False`, n porovnání) |
| „Za 60 sekund“ jako odrážky | opraveno | všech šest: 4–5 odrážek s tučným začátkem |
| badge: minuty / strany / must-know | opraveno | 1a: „9,5 min čtení | 5 stran | 5 bodů must-know“ |
| 1a kvíz 8 → 6 otázek | opraveno | 1a s. 5 má 6 otázek, odpovědi přečíslované |
| 0,75 load factor (2a) | opraveno | 2a s. 3: „Poměr n / kapacita je faktor naplnění; když překročí rozumnou mez…“ |
| zaokrouhlení 0,2760736 (1a) | opraveno | 1a s. 3, osmá číslice 9 se promítla |
| slide-noise „0,8539739“ (1a) | odstraněno | 1a s. 3 končí u „0,8539730·10^2“ |
| chytáky jako oranžové boxy | opraveno | 3a s. 4 i 3b s. 4–5 mají stejné boxy jako zbytek sady |
| „dokonalý“ → „dokonale vyvážený“ | opraveno | 3b s. 1, 4, 5, 6 |
| „esenciální“ s glosou | opraveno | 3a s. 3: „esenciální (nutný) implikant“ |
| `check_guides.py` otevírá `01-…` | opraveno | skript měří právě dodávané soubory |
| zastaralé rendery | opraveno | PNG z 18:35:46 odpovídají PDF |
| duplicity `1a.pdf` … `3b.pdf`, `_crop*` | neopraveno | v `work/out/` a `work/figures/` zůstávají (mimo PDF, studenta neovlivní) |

## Vážné vady

### 1. Odpovědi jsou na stejné straně jako kvíz v pěti ze šesti taháků

**Kde:** `01-1a-cisla.pdf` s. 5, `02-1b-algoritmy.pdf` s. 4, `03-2a-datove-struktury.pdf` s. 5, `04-2b-pole.pdf` s. 5, `05-3a-logika.pdf` s. 5.
**Co:** pořadí je Rychlokvíz → Tahák → Odpovědi a všechno se vejde na jeden list; odpovědi začínají 3–5 cm pod poslední otázkou a jsou vidět celé. Retrieval, který je jediný důvod, proč tam kvíz je, tím padá. 3b to má správně (kvíz s. 5, odpovědi s. 6).
**Oprava:** v pěti souborech přesunout blok „Odpovědi“ (se „Zdroje“) na novou stranu, stejně jako v 3b. Limit je 8 stran, vejde se to; mezitím ubude i 25–30 % prázdna na konci s. 5.

### 2. 3b: strana na 48 % a šestá strana, kterou jde zrušit

**Kde:** `06-3b-stromy.pdf` s. 5 (obsah končí v 48 % výšky) a s. 6 (64 %).
**Co:** s. 5 nese jen konec chytáků a kvíz, s. 6 tahák a odpovědi. Mezi s. 4 (94 %) a s. 5 je skok do prázdna, sada tak plýtvá celou stranou a chytáky jsou navíc rozseknuté mezi s. 4 a 5.
**Oprava:** přesunout „Tahák“ na s. 5 hned za kvíz a „Odpovědi“ + „Zdroje“ na s. 6; pokud se tím s. 5 přeteče, zkrátit „Kde se stromy používají“ o třetí odrážku (~25 slov). Cíl: 5 stran, žádná pod 70 %.

## Menší vady

1. **2a s. 3: osiřelý nadpis.** Poslední řádek strany je „Rozhodovací tabulka“, tabulka začíná až na s. 4 a pod nadpisem zůstává 22 % prázdna. Oprava: `page-break-before` na tuto sekci (nebo keep-with-next v generátoru).
2. **3a s. 3: tabulkapříkladu má rozbité sloupce.** První sloupec (x1) je široký 171 pt, sloupec x2 jen 81 pt, takže maxterm je namačkaný na 78 pt. Oprava: nastavit všem pěti sloupcům stejnou šířku (~95 pt).
3. **Detaily obrázků (tři):** `04-2b-pole.pdf` s. 2 – šipka „realokace“ visí do prázdna pod panely a popisek nemá kotevní bod (protáhnout k pravému panelu); `02-1b-algoritmy.pdf` s. 3 – popisek „n0 = 1“ je přilepený k hornímu okraji a částí přes legendu (posunout nad značku nebo vypustit, popisek už to říká); `03-2a-datove-struktury.pdf` s. 3 – hroty šipek front/rear vjíždějí do kruhů a přeškrtávají `0` a `7` (ukončit na obvodu).
4. **Čeština a terminologie.** `06-3b-stromy.pdf` s. 4: „platíš složitější implementací“ → „platíš složitější implementaci“; tamtéž „Klíče v uzlu jsou vzestupně“ → „vzestupně seřazené“. `05-3a-logika.pdf` s. 3: „dvěma mintermům … vypadne proměnná“ → „ze dvou mintermů … vypadne proměnná“. `03-2a-datove-struktury.pdf`: „hešovací“ v těle, ale „Hashovací tabulka“ 2× na s. 4 a „hash tabulka“ v taháku na s. 5; s. 4 „zatočí modulem“ → „počítají modulo“; s. 5 odpověď 1 „projít i uzlů“ čte se jako spojka „i“, správně „projít všech `i` uzlů“.
5. **1a je stále nejhustší list sady.** 1774 slov (strop 1400), s. 2 na 97 %, s. 3 na 96 %. Oprava: vypustit vsuvku o `0,1 + 0,2` v Pythonu (~24 slov) a příklad `12345678 + 0,87654321` (~20), čímž se s. 3 uvolní tři řádky; zbytek nad stropem je obhajitelný cílem plánu 1700.

## Co funguje

- **2a bitset je teď učební:** operand AND maska = výsledek, a výsledek odpovídá větě o dva řádky výš. Přesně to, co minule chybělo.
- **1a spor o mantisu je vyřešený poctivě:** student dostane obě verze i instrukci, co napsat, místo aby jedna strana byla „chyták“.
- **1b kvíz Q6 a odpověď** zavírají poslední dovednost, kterou tahák sliboval a netestoval.
- **Čísla, která jsem přepočítal, sedí:** `7254₈=3756`, `3A₁₆=111010₂`, `16126₈`, `−5` ve třech kódech, `1234,571`, `0,8539730·10^2`, `0,2760736·10^-1`, `2^50=1 125 899 906 842 624`, `35,7 mil. let`, tabulka 1 µs, `c=4, n0=1`, adresy 1024/1028, `[5,3,8,1]` = 6 porovnání, `(2−6+8)%8=4`, matice 528, UDNF/UKNF pro `x1 ∧ ¬x2`, QM `¬x1∨¬x2`, split 6, výška 3 u 15 uzlů, `2^31 → 31`.
- **Sada drží jednotný vzhled:** badge, oranžové chytáky, tabulky se stejnou hlavičkou, zdroje v patičce.

## Verdikt

Obsah je hotový: jediná věcná vada z druhého kola (bitset) je opravená a nic nového jsem nenašel. Co zbývá, je sazba posledních stran – odpovědi pod otázkami a prázdná strana v 3b – plus pět drobností. Je to práce na hodinu, bez zásahu do textu.

VERDICT: revise
