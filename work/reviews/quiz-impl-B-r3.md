# Implementační review B (proti plánu) – kolo 3 (finální)

Datum: 2026-11-29
Revizor: B (against plan), plán revision 4 + appendix A/B
Rozsah: `app/quiz.mjs`, `app/page.js`, `app/settings.js`, `app/questions.json`, `scripts/check.mjs`, `app/layout.js`, `app/history.js`, `README.md`

## Verdikt: SHIP s výhradou

Skóre: **45 / 50**

Žádný blocker. Oba majory z kola 2 jsou uzavřené a žádný kontrakt plánu se nerozbil. Zůstává jedna uživatelsky viditelná vada v počtech u přepínače obtížnosti (major UI, jednořádková oprava) a několik drobností, z nichž většina je spíš dluh v testech nebo jiná reprezentace stejného kontraktu.

## Ověřené brány

- `npm test`: OK, exit 0 – 132 otázek; `{1:52, 2:55, 3:25}`, `{choice:117, multi:7, write:8}`; témata přesně dle §2 + přírůstků (Frame 24, Kognitivní 16, Analýza 13, Explore 13, Sebepoznání 12, Problémy 11, Komunikace 11, Decide 11, Prezentace 11, Práce 6, AI 4).
- `npm run build`: 1. běh `SecurityFatalError` (exit 1), ihned opakovaný běh prošel (`Compiled successfully`, routes `/` a `/_not-found` statické). Next.js 16.4.3. **Doporučení na upgrade se musí předat uživateli** (`next upgrade --agent=security`).
- Legacy hash prvních 100 `{t,q,o,e}`: `4a2c7e84f806aa8b545401cfdaa3b2c6b6707e83fba2ce219657df22c99e3163` – sedí s §11 i s konstantou `scripts/check.mjs:10`.
- 100řádková difficulty table (`2026-11-29-quiz-difficulty-table.md`) porovnána index po indexu s bankou: 100 řádků, 0 neshod. Staré rozložení 45/42/13 sedí (`scripts/check.mjs:9,38-41`).
- Nové typy dle §4: 17 choice / 7 multi / 8 write; easy 3+2+2, medium 6+2+5, hard 8+3+1; všech 7 multi má 3 `ok`.
- Write varianty v bance jsou deduplikované po lenient normalizaci. Rozdíl proti appendixu je jen tam, kde šlo o stejný řetězec po normalizaci: N17 má v bance jednu variantu, ale `Hero-Treasure-Dragon`, `Hero–Treasure–Dragon` i `hero treasure dragon` projdou díky nahrazení pomlčky mezerou; u N13 byla `how-map` nahrazena `how mapa`. Přijímaný význam se nezměnil – akceptovatelné.

## Stav majorů z kola 2

| # | Téma | Stav |
|---|---|---|
| 1 | Přísné validátory dle §6.2 | **uzavřeno** |
| 2 | Testovací matice §11 | **uzavřeno** (zbytky jen v minorech) |

### Major 1 – uzavřen, ověřeno spuštěním

`app/quiz.mjs:199-226`, `scripts/check.mjs:143-145`:

- choice: 2, 3 i 5 možností odmítnuto, přesně 4 přijaty; choice se 2 `ok` odmítnuta.
- multi: 4 možnosti / 3 `ok` přijato, 5 možností / 2 `ok` přijato, 5 možností / 4 `ok` odmítnuto, 6 možností odmítnuto.
- `ok: "yes"` odmítnuto (`typeof o.ok === 'boolean'`), `d: 0` odmítnuto, chybějící `d` normalizováno na 1 (`app/quiz.mjs:229`).
- write: `["SMART","smart"]` odmítnuto, `["SMART","smart method"]` přijato.
- `q.d` u položek testu validován jako 1..3 (`app/quiz.mjs:200`).
- Fixture s 2 možnostmi už v testech není, naopak je assert na odmítnutí (`scripts/check.mjs:143`).

### Major 2 – uzavřen, všech 8 bodů je v testech

- `LEGACY_HASH` + kontrola: `scripts/check.mjs:10,45`; sloupec 100 `d`: `:9,38-41`.
- `review` přesné stringy, pořadí dle `opts`, separator `', '`: `:115-119`.
- `updateWrong` add/remove, lenient true/false: `:122-124`.
- `pool` 55/132: `:112-113,125-126`.
- multi duplicate/out-of-range: `:169-170`; choice string index: `:171`.
- metadata 132 a zákaz „ze 100“/„out of 100“: `:188-193`.
- frozen `result` round-trip: `:148-149,176-177`.
- 200 draws, coverage 7×20, duplicate text, `needed`, `passed`: `:50-82`.

## Blockers

Žádné.

## Majors

1. **Počty u přepínače obtížnosti jsou po výběru filtru nesprávné** – `app/page.js:236,259-264`, `app/settings.js:59-64`.

   `diffBank` je už filtrovaná podle `s.difficulty`, a z ní se počítají všechna čtyři čísla. Po volbě „Těžká“ se zobrazí `Všechny (25)`, `Lehká (0)`, `Střední (0)`, `Těžká (25)`; po volbě „Lehká“ zase `Všechny (52)`, `Lehká (52)`, `Střední (0)`, `Těžká (0)`. Čísla jsou fakticky špatná (v bance je 132/52/55/25) a „Všechny“ ztrácí význam. Je to regrese proti stavu z kola 2, kde počty byly správné, i proti smyslu §7.2 („s počty“). Root cause je ale formulace plánu („from the bank filtered by `s.difficulty`“), která je vnitřně rozporná, takže to není porušení doslovného kontraktu a neblokuje to nasazení.

   Fix: počítat každou obtížnost z banky filtrované jen `skip` (případně vůbec), ne z `diffBank`; `all` = počet po `skip`. Zároveň tím zmizí i dnešní ignorování `skip` a `pool="wrong"` (to má být dle §7.2 zdokumentované).

## Důležité minors

1. **`shouldReveal` má jiné pořadí parametrů, než předepisuje §5** – `app/quiz.mjs:139` je `(q, done, instant, answer)`, plán `(q, answer, done, instant)`. Volá se konzistentně (`app/page.js:293`) a testy jdou s implementací, jde o drift exportovaného API. Fix: přerovnat, nebo plán amendovat.
2. **Reprezentace „všechny obtížnosti“ je `0`, plán chce `"all"`** – `app/quiz.mjs:7,178`, `testDifficulty` vrací `0` (`:146`). Funkčně konzistentní (`pool`, `cleanSettings`, UI), ale §4/§5.6 mluví o `"all"`. Navíc header vypisuje „obtížnost 1“ místo „Lehká“ (`app/page.js:140`), zatímco badge na kartě používá české labelly; starý progress bez `d` tak neukáže „Lehká“ doslova (§15/M3).
3. **Chráněná čárka se vrací jako `,`, ne `.`** – `app/quiz.mjs:105`. `"1,0"` se nerovná `"1.0"`; §5.1 krok 5 chce `.`. Žádná write otázka v bance desetinné číslo nemá, dopad nulový, ale kontrakt se liší (totéž jako minor 9 v kole 2).
4. **Retake při nedostatku otázek jen zalarmuje, nezaloží nový test** – `app/page.js:180-182`. §5.7 chce „falls back to a fresh test and shows a notice“; dnešní chování (alert a zůstat v historii) je rozumnější, ale je to jiný kontrakt.
5. **Zbytky testovací matice** – chybí whitelist `TOPICS` (překlep v tématu by testem prošel; všech 11 témat jsem ověřil ručně), round-trip importu s multi/write (testuje se jen `cleanData('junk')`), `updateWrong` pro multi, `retakeTest` se smíšenými typy, assert na přesně 8 opakování v coverage a 200 drawů per obtížnost. Malformed `result` se neodmítá celý, ale zahazuje (`app/quiz.mjs:239-250`) – pro done test se dopočítá znovu, což je bezpečné, ale §6.2 říká „reject“.
6. **Drobné přijímání navíc** – `cleanProgress` nechá v `answers` klíče mimo rozsah testu (`app/quiz.mjs:237`); nezodpovězená otázka se v UI/historii zobrazuje jako „Nezodpovězeno.“/„nezodpovězeno“ (`app/page.js:349`, `app/history.js:52`), §7.1 chce „—“; vynechané téma ukazuje plný počet místo 0/„vynecháno“ (`app/settings.js:107`).

## Co je v pořádku

- 132 otázek, 52/55/25, 117/7/8, přesné rozložení témat, každé téma easy+hard.
- Prvních 100 otázek bit-identických (hash výše), difficulty table 1:1, nové otázky 1:1 s appendixem B až na normalizačně ekvivalentní varianty.
- `newTest` (write bez `opts`, multi `ok` = `c`, shuffle textů), `addSeen`, `score`, `needed`/`passed`, `pool` dle obtížnosti.
- Frozen `result`: submit zapisuje `{test,answers,done,result}` okamžitě (`app/page.js:156-158`), unmount flushuje (`:115-117`), reload používá uložený `result` (`:133-137`) a starý done progress bez `result` se jednou dopočítá a zapíše (`:81-91`).
- Starý progress bez `d` se normalizuje na 1 (`app/quiz.mjs:229`), header jde přes `testDifficulty` (`app/page.js:139`).
- `review` řadí multi dle `opts` a spojuje `', '`; `updateWrong` respektuje `lenient`; historie i retake fungují pro všechny typy.
- Write input má `input type="text"`, `disabled={done}`, placeholder, `autoComplete="off"`, `spellCheck={false}`; multi hint a badge obtížnosti jsou vždy.
- `cleanSettings`/`cleanProgress` odmítají neznámý typ, špatné indexy i duplicity; import jde přes `cleanData`.
- README dokumentuje 132, typy, obtížnosti, hard pool 25, strop 100 otázek i to, že psané otázky nelze vypnout.

## Poznámka k bráně

Build potřeboval dva běhy: první skončil `SecurityFatalError` (Next.js security vulnerability), druhý prošel. Doporučení na upgrade Next.js (`next upgrade --agent=security`) je součástí výstupu a musí se předat uživateli.
