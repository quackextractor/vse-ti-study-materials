# Review: quiz difficulty, nové typy a psaná odpověď (round 2)

Plan: `C:\Projects\VŠE\TI\docs\superpowers\plans\2026-11-29-quiz-difficulty-writing.md`
Appendices: `...-quiz-difficulty-table.md`, `...-quiz-new-questions.md`
Repo: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Ověřeno i strojově: 100 řádků tabulky proti bance, hash, 32 JSON otázek, počty témat.

**Skóre: 40 / 50**
**Verdikt: REVISE** — všech 8 blockerů z r1 je uzavřeno, ale dva nové obsahové blokery shodí `npm test` a splnění §4/§11/§14.

## Uzavření r1

| Item | Stav | Poznámka |
|---|---|---|
| B1 | closed | §6.1 má přesný `newTest` contract a testy všech typů. |
| B2 | closed | §6.2 validuje choice/multi/write i typy odpovědí. |
| B3 | closed | grading přes `isCorrect`, žádné `q.opts` pro write. |
| B4 | closed | přesné podpisy `score/review/updateWrong` v §5.4. |
| B5 | closed | drawn `q`, `effectiveLenient`, strict pravidlo, 2x2 testy. |
| B6 | closed | `isAnswered`, `shouldReveal`, guard `missing >= 0`. |
| B7 | closed | Task 1 přepisuje strukturální testy; `LEGACY_HASH` jsem ověřil. |
| B8 | closed | 100řádková tabulka sedí na banku 1:1; 32 otázek je specifikováno. |
| M1 | closed | 45/42/13 přesně, hard pool 29, dokumentováno. |
| M2 | closed | multi/write jsou v 1, 2 i 3. |
| M3 | partial | §5.6 nepoužívá `(q.d ?? 1)`; starý `rp1-progress` nemá `d`, header vrátí `undefined`. |
| M4 | closed | `counts={{all,1,2,3}}` a pravidlo pro `wrong` je definované. |
| M5 | closed | ochrana desetinné čárky/tečky a false-accept testy. |
| M6 | closed | exact set, `c` jen source, review v display order. |
| M7 | partial | snapshot v §7.1, ale nepersistuje se (viz M18). |
| M8 | closed | `disabled`, `spellCheck`, `autoComplete`, `aria-label`. |
| M9 | closed | `retakeTest` a round-trip import/export. |
| M10 | closed | debounce 300 ms + okamžité uložení při submit/unmount. |
| M11 | partial | matrix neobsahuje result persistence, `needed`, duplicitní text, AI easy. |
| M12 | closed | 12 malých TDD tasků. |
| M13 | closed | `DEFAULTS`, layout/README, cap 100 dokumentováno. |
| M14 | closed | přesné topic stringy + `TOPICS` assertion. |
| M15 | closed | setting řídí jen toleranci, write nelze vypnout. |
| M16 | partial | chybí source mapping; N03 přijímá češtinu proti zadání „anglické názvy“. |
| M17 | closed | badge vždy, nezávisle na `showTopic`. |

## Nové blokery

### B9. N23 duplikuje text banky (index 74)
Appendix N23 „Jak se vypočítá rizikové skóre?“ je přesně `app/questions.json[74]` (d=2). Rozbije `scripts/check.mjs:8` (unique text), text-keyed `newTest`/`seen`/`wrong`/`history`, a obě kopie mohou být v jednom testu (React `key={q.q}`).
**Fix:** N23 přeformulovat, např. „Který vzorec určuje rizikové skóre rizika?“, a v Task 9 assertovat unikátnost textů přes starých 100 + 32.

### B10. Téma „AI nástroje“ nemá žádnou lehkou otázku
§4 (řádek 74), §11 (řádek 255) a §14 vyžadují alespoň jednu easy otázku v každém tématu. Tabulka řádky 0 a 1 jsou d=2, N31 je d=3, N32 je d=2 → AI easy = 0. Assert „every topic ≥1 easy“ neprojde.
**Fix:** N32 překlasifikovat na d=1 (rozpoznání vhodných použití) a přepsat všechny počty na new 7/9/16, total 52/51/29; nebo přidat easy AI otázku a vyvážit jinde. Přidat per-topic easy/hard assert.

## Nové majory

### M18. Zmrazený výsledek se po reloadu ztratí
§7.1 ukládá `result` do progressu, ale §6.2 vrací jen `{test, answers, done}` (`quiz.mjs:118`) a `page.js:76` ukládá jen tyto tři klíče. Po reloadu se skóre přepočítá aktuálním `lenientWrite` — přesně chyba M7.
**Fix:** persistovat `{test, answers, done, result}`; `cleanProgress` validovat a vracet `result` (`points` int 0..n, `need` int, `pass` int 1..100, `lenient` bool); page používá `result.points/need`, `ok` dopočítá; starý done progress bez `result` fallbackuje na `score` (stará banka nemá write).

### M19. §4 rozporuje appendix v počtu typů
§4 (řádek 73) říká 1 multi + 1 write easy, 2+2 medium, 1+1 hard = 4 multi / 4 write. Appendix (řádek 3 i JSON) má 7 multi / 8 write (multi N01,N06,N11,N16,N20,N25,N32; write N03,N04,N09,N13,N19,N23,N27,N29). §11 „per-type counts“ je proto nejednoznačné.
**Fix:** nahradit větu v §4 přesnou tabulkou nebo ji smazat; uvést 17/7/8 a rozpad po d; assertovat.

### M20. `needed(test, pass)` mění signaturu a rozbije volající
§5.4 (řádek 131) definuje `needed(test, pass)` s `test.length`; `quiz.mjs:67` má `needed(total, pass)`, `page.js:94` a `passed()` volají číslo. Doslovná implementace vrátí `NaN`.
**Fix:** ponechat `needed(total, pass)` a volat `needed(test.length, pass)`, nebo explicitně změnit i `passed()` a oba call sites včetně testů.

### M21. Topics filtrované přes `skip` nelze znovu zapnout
§7.2 (řádek 196) počítá counts i `topics` z banky filtrované přes `skip`; `settings.js:82` renderuje jen `topics`. Odškrtnuté téma z nabídky zmizí, takže ho uživatel nemůže vrátit; „Zrušit vše“ ho navíc neviditelně vyhodí ze `skip`.
**Fix:** seznam témat počítat jen z banky filtrované obtížností (a případně poolem), nikdy přes `skip`; counts mohou `skip` respektovat; vynechané téma zůstává viditelné s 0/„vynecháno“.

## Poznámky k partial
- M3: doplnit do §5.6 `const d = test[0]?.d ?? 1` a `(q.d ?? 1) === d`, jinak starý progres bez `d` zobrazí prázdný badge.
- M16: appendix nemá sloupec „source“; N03 má českou variantu „hrdina – poklad – drak“ proti zadání English; N23 varianta „P × D“ nenormalizuje „P x D“ (× se neodstraňuje). Doplnit source a varianty.

VERDICT: revise
