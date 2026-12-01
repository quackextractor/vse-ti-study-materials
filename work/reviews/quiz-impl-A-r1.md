# Review A (as-is) – kviz, kolo 1

Datum: 2026-11-29
Repozitář: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Rozsah: `app/quiz.mjs`, `app/page.js`, `app/settings.js`, `app/questions.json`, `scripts/check.mjs`, `app/layout.js`, `README.md` (+ `app/history.js`, `app/modal.js` kvůli souvislostem)

## Verdict: revise
**Skóre: 40/50**

`npm test` prošlo (132 otázek, 52/55/25, choice/multi/write = 117/7/8, všechny aserce OK).
`npm run build` prošlo bez `SecurityFatalError` (Next 16.4.3 pouze vypisuje advisory hlášku o známé zranitelnosti verze; build dokončen).

**Blockery: žádné.**

Co je ověřené a v pořádku: bodování multi (přesně všechny správné, žádná navíc), psané odpovědi v lenient/strict režimu, `2.0 != 20`, prázdná psaná odpověď = neodpovězeno, obnovení Starého progressu i starých dat (stará banka 100 otázek bez `d`/`type`, všechny texty se v nové bance našly), míchání možností, unikátní texty otázek (132) i možností v rámci otázky, React klíče u otázek/možností, kontrolované inputy bez warningů, žádné XSS (vše Render textem, jediné `dangerouslySetInnerHTML` je statická konstanta v `app/layout.js:18`), počty obtížností v nastavení odpovídají filtru (52/55/25).

## Major

### M1 – Po odevzdání se karty řídí živým nastavením, skóre je zmrazené
`app/page.js:102-104` zmrazí `points`/`need`/`ok` z `result`, ale `app/page.js:248-249` počítá `right` z živého `s.lenientWrite`. Když uživatel po odevzdání přepne „Benevolentní psaní“, karta a text „Správně./Špatně.“ (`app/page.js:300`) se přebarví, ale skóre, `need` i historie zůstanou původní. Stejná nekonzistence u prahu: `app/page.js:198` tiskne živé `s.pass`, zatímco alert (`app/page.js:238`) používá zmrazené `result.need`; `result` v `app/page.js:119` procento prahu vůbec neukládá.
Dopad: uživatel vidí zelenou kartu u otázky, která se do skóre nepočítá, a v hlavičce jiné procento než v alertu.
Fix: v renderu použít zmrazenou hodnotu, např. `const lenient = done && result ? result.lenient : s.lenientWrite;` a dosadit do `right`; do `r` v `app/page.js:119` přidat `passPct: s.pass` a v `app/page.js:198` při `done && result` tisknout `result.passPct` (nebo `need`). Případně zakázat změnu `lenientWrite`/`pass` během zobrazeného výsledku.

### M2 – Import platného, ale cizího JSONu tiše smaže všechna data a ohlásí úspěch
`app/page.js:175-189` volá `cleanData(JSON.parse(...))`, což pro jakýkoli objekt bez známých klíčů vrátí defaulty (`app/quiz.mjs:227-230`). Následně `saveSettings/saveSeen/saveWrong/saveHistory` uloží prázdné hodnoty a `app/page.js:185` zobrazí „Data byla importována.“ Ověřeno: `cleanData('junk')` i `cleanData({foo:1})` vrací prázdné defaults (test na `scripts/check.mjs:116` to potvrzuje).
Dopad: jedno omylem vybrané JSON/export jiné aplikace = tichá ztráta nastavení, historie, seen i wrong.
Fix: před `cleanData` validovat tvar, např. `const raw = JSON.parse(...); if (!raw || typeof raw !== 'object' || !('settings' in raw || 'seen' in raw || 'wrong' in raw || 'history' in raw)) throw new Error('not an export');` a v `catch` zobrazit chybu. Ideálně doplnit test do `scripts/check.mjs`.

### M3 – Okamžitá zpětná vazba odhalí správnou možnost, ale odpověď jde přepsat a počítá se ta opravená
`app/page.js:287` vypíná input jen při `done`; `app/page.js:288` mění odpověď kdykoli. S `instant=true` se po prvním kliknutí ukáže zelená správná možnost (`app/quiz.mjs:131-134`), uživatel na ni přepne a při submit se počítá jako správná (`app/page.js:102`, `app/page.js:119-124`), takže test jde „doklikat“ na 100 % a otázka vypadne z `wrong`.
Fix: po odhalení výběrovou otázku zamknout, např. `const locked = done || (s.instant && type === 'choice' && isAnswered(q, picked));` a `disabled={locked}` v `app/page.js:287`; alternativně bodovat první uloženou odpověď. (Chování může být zamýšlené jako učení, ale pak je skóre i historie zavádějící a hint v `app/settings.js:119` to neříká.)

## Minor

1. **Hodnoty mimo rozsah ovládacích prvků se neclampují.** `app/quiz.mjs:164-165` povolí `count` 1–100 a `pass` 1–100, ale `app/settings.js:43-45` nabízí jen `COUNTS` a `app/settings.js:50-51` má range 10–100 step 5. Import s `count: 7` zobrazí select bez vybrané položky (stav ale zůstane 7 a „Nový test“ udělá 7 otázek), `pass: 5` se zobrazí jako 10, stav zůstane 5. Fix: v `cleanSettings` clampovat `count` na nejbližší hodnotu z `COUNTS` a `pass` na 10–100 po 5, nebo přidat dynamickou `<option>`/hodnotu.
2. **Starý obnovený test hlásí „obtížnost 1“, i když je smíšený.** `app/quiz.mjs:19` mapuje chybějící `d` na 1 a `app/quiz.mjs:136-139` z toho udělá jednoduchý závěr; stará banka `d` nemá (ověřeno: 0/100 otázek), takže `app/page.js:107` a badge na `app/page.js:258` lžou. Fix: ve `testDifficulty` vrátit 0, pokud některá otázka `d` nemá nebo není 1–3; badge řešit stejně.
3. **„Interpunkci ignoruje“ není úplně pravda.** `app/quiz.mjs:100` neodstraňuje `-`, `–`, `—`, `/`, `*`, `×` (ověřeno: `elevator-pitch` zůstane `elevator-pitch`, `P.D` se nerovná `P*D`), a desetinná čárka se nesjednotí s tečkou (`2,5 != 2.5`, `app/quiz.mjs:91-102`). Dnes to nevadí, protože žádná psaná otázka nemá desetinné číslo a varianty jsou vyjmenované, ale hint v `app/settings.js:121` slibuje víc. Fix: rozšířit znakovou třídu a po obnovení placeholderů sjednotit `,`/`.` u čísel; nebo hint zpřesnit.
4. **`<legend>` není prvním dítětem `<fieldset>`.** `app/page.js:253-262` má před legendou meta řádek s badge. HTML tím pádem legendu jako popis skupiny nebere. Fix: přesunout `<legend>` nad meta `<div>`.
5. **README slibuje export/import rozpracovaného testu, ale kód ho neexportuje.** `README.md:6-8` tvrdí, že jde exportovat/importovat i nedokončený test; `app/page.js:167-174` ukládá jen `settings/seen/wrong/history` a `app/page.js:180-185` progress neobnovuje. Fix: přidat `progress: cleanProgress(load(KEY.progress))` do exportu a validovat při importu, nebo README opravit.
6. **Klíč historie je časové razítko.** `app/history.js:35` používá `key={h.d}`; `cleanHistory` (`app/quiz.mjs:183`) duplicitní `d` neodmítne (ověřeno), takže import s dvěma stejnými timestampy vyrobí duplicitní React klíč a může přelévat `open` stav `<details>`. Fix: `key={`${h.d}-${i}`}` nebo stabilní id při zápisu.
7. **Chybějící testy na nové chování.** `scripts/check.mjs` netestuje: validaci importu (M2), zmrazený výsledek po přepnutí lenient (M1), clamp `count`/`pass`, sjednocení desetinné čárky. Fix: doplnit aserce; u M1 stačí pomocná funkce pro výpočet `right` s explicitním `lenient` parametrem.

## Poznámky
- `npm run build` končí úspěšně, ale Next 16.4.3 vypisuje advisory o známé zranitelnosti; upgrade je samostatné rozhodnutí, ne blocker tohoto změnu.
- Starý progress (`opts` s jedním `ok`) i stará historie se načtou (`app/quiz.mjs:189-225`), ověřeno i testem `scripts/check.mjs:106-110`.
- `retakeTest` (`app/quiz.mjs:141-144`) správně vrací null, když otázky v bance nejsou; `app/page.js:141-146` to hlásí.
