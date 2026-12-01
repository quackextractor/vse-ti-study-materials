# Recenze B, kolo 3: implementace šesti studijních taháků TI

Datum: 29. 11. 2026. Revidovaný build: PDF 18:35:03, obsah 18:34:31,
obrázky beze změny od 18:16. Plan: `docs/superpowers/plans/2026-11-29-ti-study-guides.md` (rev. 3).
Ověřeno: `check_guides.py` exit 0 (hard gates passed), `verify_numbers.py` 47/47 exit 0.

## Skóre

| Oblast | Skóre | Poznámka |
|---|---|---|
| Pokrytí zdrojů | 4 | všech 18 zdrojů zastoupeno, 3b má dva obecné přesahy |
| Věcná správnost | 5 | 47/47 přepočtů, všechny sporné body doloženy zdrojem |
| Rozpočet | 4 | vše v +5 %, 1a na 1774 slovech (4,4 % nad cílem) |
| Věrnost obrázků | 4 | 15/15 na místě, čtyři drobné čitelnostní vady |
| QA a gate | 4 | gate zelené, checker už otevírá expedované soubory |
| Čeština | 4 | plynulá, ojedinělé kostrbatosti a jedna chyba ve skloňování |
| Celkem | 4 | |

## Verdikt

Oba blokery z r2 jsou uzavřené věcně správně, všech šest majorů je opravených
(čtyři z nich s drobným zbytkem). Nové blokery ani majory nejsou. Doporučuji
expedici s tím, že čtyři níže uvedené minority je vhodné dodělat při nejbližší
edici; žádná z nich nemění výklad ani nevede ke ztrátě bodů u zkoušky.

## Nové nálezy (0 blokerů, 0 majorů, 4 minority)

1. **Minor, `work/out/02-1b-algoritmy.pdf`, strana 1, badge.** Text „4 stran“
   je nesprávné skloňování; číslovka 2-4 vyžaduje „4 strany“. Ostatní badge
   („5 stran“, „6 stran“) jsou správně. Oprava: v generátoru badge skloňovat
   podle počtu (2-4 strany, 5+ stran).
2. **Minor, `work/out/01-1a-cisla.pdf`, drobný tisk na straně 1.** Plan §7
   (řádek 143) žádá v drobném tisku poznámku, že slide u součinu tiskne
   0,8539739, kdežto tahák počítá 0,8539730. Poznámka byla při opravě m2
   smazána celá. Oprava: vrátit jednu větu „slide tiskne 0,8539739, počítáme
   0,8539730“ do patičky nebo do Chytáku k násobení.
3. **Minor, `work/out/README.md`.** Slovníky v tabulce jsou o jednu revizi
   staré (1a 1 751 vs. 1774, 1b 1 200 vs. 1238, 2a 1 468 vs. 1481,
   2b 1 410 vs. 1407, 3a 1 497 vs. 1505, 3b 1 652 vs. 1639). Souhrn
   30 stran / ~49 min je správně. Oprava: přepsat tabulku z výstupu
   `check_guides.py`.
4. **Minor, architektura dle plánu §4.** Plán mluví o 2-4 jádrových blocích,
   taháky mají 5-7 sekcí H2 (1a 5, 2b 7, 3a 7). Odstavce drží limit 150 slov,
   takže smysl je splněn; jde o odchylku od literálního znění kontraktu.
   Oprava: buď doplnit plán, nebo v příští edici sloučit sekce (2b: Statické
   a dynamické + Operace; 3a: Zákony + UDNF).

## Uzavření nálezů z r2

| ID | Stav | Důkaz v buildu |
|---|---|---|
| B1 2a průnik bitových množin | uzavřeno | 2a s. 3: `M ∩ {1, 2, 11} = 11000 00010 01100 AND 01100 00000 01000 = 01000 00000 01000`, maska i výsledek správně |
| B2 1a první jednička v mantise | uzavřeno | 1a s. 3 výklad i model předmětu, popisek Obr. 3, Chyták i odpověď 4 shodně: neukládá se 0, čárka ani první 1; přesnost z 23 bitů. Zdroj VYUKA s. 34-36 ověřen, rozpor je reálný |
| M1 1b český název | uzavřeno | 1b s. 2 „Selection sort (třídění přímým výběrem)“, i v Co musíš umět |
| M2 Za 60 sekund v odrážkách | uzavřeno | všech šest: 4-5 odrážek, žádná próza |
| M3 badge | uzavřeno | minuty, strany, must-know, „místo N stran“; zbývá skloňování (nález 1) |
| M4 3b vymyšlené uses | uzavřeno s reziduem | databázové uses podle plánu, ale „organizační struktura, rodokmen“ ve zdrojích není |
| M5 1a kvíz 8 položek | uzavřeno | 6 položek |
| M6 2a faktor naplnění a terminologie | uzavřeno s reziduem | 0,75 pryč, první výskyt „hešovací“; na s. 4 a v Chytáku zůstává „hashovací“ |
| A-B1 průnik bitových množin | uzavřeno | totéž jako B1 |
| A-M1 3b Obr. 2 svislé hrany | uzavřeno | uzly 10 a 12 mají vodorovný posun a křivé hrany, levý/pravý syn čitelný |
| A-M2 1b kvíz bez pseudokódu | uzavřeno | otázka 6 chce pseudokód `obsahuje_7` a počet porovnání, odpověď ho dává |
| A-M3 1a 1746 slov | uzavřeno dle plánu | 1774 < 1785 (1700 + 5 %); limit 1400 je z dovednosti, ne z plánu |
| A-m1 dělení 0,2760736 | uzavřeno | dvakrát správně |
| A-m5 zastaralé rendery | uzavřeno | render 18:35:46, šest sad po šesti stranách |
| A-m7 desetinná čárka v badge | uzavřeno | „9,5“, „6,5“, „7,8“, „8,0“, „8,9“ (gate 9,62 vs. 9,5 zůstává) |
| A-m8 šest ze sedmi výstupů | uzavřeno | 5 výstupů v každém taháku |
| A-m13 styl Chytáků | uzavřeno | oranžové boxy i v 3a a 3b |

## Co zůstává otevřené z r2 (minority, nebrání expedici)

3a-3 má název uvnitř obrázku; v 1b-2 je popisek „n0 = 1“ schovaný pod legendou;
3b-1 je malý (62 x 90 mm); 3b-3 nemá popisky „před“/„po“; 3b s. 5 je z 55 %
prázdná; 2a-1 je na další straně než odkaz; „zatočí modulem“ (2a s. 4);
„pro char s s = 1“ (`work/content/2b.md:43`); „Klíče v uzlu jsou vzestupně“;
tahák 2a uvádí u bitových množin XOR, tělo AND NOT; odpovědi jsou u otázek
na stejné straně v 1a, 1b, 2b a 3a; Chyták v 1a leží uvnitř Za 60 sekund;
v `work/out/` zůstávají duplicitní `1a.pdf`…`3b.pdf`, `test.pdf` a zbytky
ve `work/figures/` a `work/content/`.

## Závěr

Obsah je věcně v pořádku a zdroje jsou doložené; rozpočet i gate drží.
Jediné, co bych před expedicí opravil, je skloňování v badge 1b (nález 1)
a vrácení poznámky o zaokrouhlení slidu (nález 2), obojí na minuty práce.

VERDICT: ship
