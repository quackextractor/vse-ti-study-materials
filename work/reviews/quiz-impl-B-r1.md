# Implementační review B (proti plánu) – kolo 1

Datum: 2026-11-29
Revizor: B (against plan), plán revision 4 + appendix A/B
Rozsah: `app/quiz.mjs`, `app/page.js`, `app/settings.js`, `app/questions.json`, `scripts/check.mjs`, `app/layout.js`, `README.md`

## Verdikt: REVISE

Skóre: **34 / 50**

Data a obsah jsou bezchybné a všechny brány procházejí, ale UI a validační kontrakty se v několika bodech rozcházejí s plánem a testovací matice §11 není pokrytá.

## Ověřené brány

- `npm test`: OK – 132 questions; topic counts sedí s §2 (Frame 24, Kognitivní 16, Analýza 13, Explore 13, Sebepoznání 12, Problémy 11, Komunikace 11, Decide 11, Prezentace 11, Práce 6, AI 4); `{1:52, 2:55, 3:25}`, `{choice:117, multi:7, write:8}`.
- `npm run build`: první běh spadl na `SecurityFatalError` (Next.js security vulnerability), retry prošel – routes `/` a `/_not-found` statické. **Nutné předat uživateli doporučení na upgrade Next.js** (`next upgrade --agent=security`).
- SHA-256 prvních 100 `{t,q,o,e}` (sort_keys, ensure_ascii=False, separators `,`/`:`): `4a2c7e84f806aa8b545401cfdaa3b2c6b6707e83fba2ce219657df22c99e3163` – přesně dle §11, legacy banka nezměněná.
- Všech 32 nových otázek (`bank[100..131]`) je JSON-identických s appendixem B (0 diffů, včetně pořadí klíčů). Rozložení 45/42/13 (staré) a 7/13/12 (nové), každé téma má ≥1 easy a ≥1 hard, všech 100 řádků difficulty table odpovídá `d` v bance.
- `newTest` 200 losování bez duplicit; multi má 2–3 `ok`, write nemá `opts`; `q.c` se po losování nečte.

## Blockers

Žádné. Aplikace se chová end-to-end (test, review, historie, retake, progress, import/export) a nic nespadne.

## Majors

1. **Chybí obtížnostní badge dle §7.1** – `app/page.js:258` renderuje `D{q.d || 1}` a jen když `s.difficulty === 0`; plán vyžaduje vždy `Lehká/Střední/Těžká` nezávisle na `showTopic`. Při zvolené obtížnosti se badge nezobrazí vůbec. Fix: mapovat 1/2/3 na české názvy a badge vykreslit bez podmínky.
2. **Psaná odpověď není `input`, ale `textarea`** – `app/page.js:264-272`. Plán §7.1 předepisuje `<input type="text" autoComplete="off" spellCheck={false} disabled={done} aria-label="Psaná odpověď" placeholder="Napište odpověď">`. Chybí `aria-label`, `autoComplete`, `spellCheck`; `textarea` navíc mění chování Enteru. Fix: použít přesně předepsaný `input` (nebo plán amendovat).
3. **Chybí hint u multi** – `app/page.js:274-294`; text „Vyber všechny správné odpovědi.“ (§7.1) v celém repu není (grep 0). Fix: doplnit nad/pod seznam checkboxů.
4. **Progress se neukládá debounced** – `app/page.js:84-86` ukládá při každé změně `answers`, tedy při každém stisku klávesy. §7.1 vyžaduje 300 ms debounce pro zápisy a okamžitý zápis při submit/unmount; `setTimeout` je v `page.js` jen u exportu (`:173`). Fix: 300 ms debounce s flush při submit a cleanup při unmount.
5. **Starý dokončený test bez `result` se nedopočítá a nezapíše** – `app/page.js:74-80` načte `result: null`, `done: true`; efekt `:85` uloží znovu `result: null`, takže `points/need/ok` (`:102-104`) se počítají živě z aktuálního `s.lenientWrite`. §6.2 vyžaduje jednorázový výpočet při načtení a zápis zpět; jinak přepnutí tolerantního vyhodnocení přepíše zobrazené skóre starého testu. Fix: při `done && !result` spočítat a `setResult` + persistovat.
6. **Validátory jsou měkčí než §6.2** – `app/quiz.mjs:189-204`. Ověřeno:
   - choice se 2 `opts` projde (`validTestItem` jen `length >= 2`), plán chce přesně 4;
   - multi se 2 `opts` a 5 `ok` projde, plán chce 4–5 `opts` a 2–3 `ok`;
   - multi odpověď s duplicitou `[0,0]` projde (`validAnswer` neřeší unique), plán chce reject;
   - neznámý `type` se přes `TYPE()` ticho převede na choice a projde, plán chce reject;
   - `write` s `a: [5, 'ok']` projde (`some` místo `every`), plán chce string array.
   Fix: zpřísnit `validTestItem`/`validAnswer` přesně dle §6.2 a doplnit testy každého malformed případu.
7. **`isAnswered` u multi nevaliduje prvky** – `app/quiz.mjs:109` stačí `Array.isArray && length > 0`; ověřeno `[99]`, `["0"]`, `[0,0]` → `true`. §5.2 chce integer, v rozsahu a unique. Dopad: „Zodpovězeno“ a gating `canSubmit` (`app/page.js:101,105,112`) pustí nesmyslnou odpověď k vyhodnocení. Fix: `every` integer v rozsahu + `new Set(...).size === length`.
8. **Testovací matice §11 není pokrytá** – `scripts/check.mjs:1-129`:
   - chybí `LEGACY_HASH` konstanta a kontrola prvních 100 (klíčová acceptance podmínka);
   - chybí assert starých 45/42/13 a diff proti difficulty table;
   - chybí „každé téma ≥1 easy a ≥1 hard“;
   - chybí metadata testy (`layout.js`/`README.md` = 132, žádný „ze 100“);
   - chybí `isCorrect` multi exact/subset/superset/duplicate/out-of-range a write každá varianta (jen agregátní `score`);
   - chybí `"1,0"` vs `"10"` a `"SMART"`/`"smart"`;
   - chybí `review` stringy/`a`/`c`/unanswered/pořadí multi;
   - chybí `updateWrong` add/remove pro všechny typy (jen prázdný případ);
   - chybí `pool` pro `difficulty: 2` a `all`;
   - chybí round-trip `result` přes JSON a test „po submit změna `lenientWrite` nemění `points`“.
   Fix: doplnit asserts; u legacy hashe použít kanonizaci dle §11.

## Minors

1. `shouldReveal` má jiné pořadí parametrů než kontrakt §5.5 – `app/quiz.mjs:131` je `(q, done, instant, answer)`, plán `(q, answer, done, instant)`; volání v `app/page.js:248` i test `scripts/check.mjs:122-123` odpovídají implementaci. Sladit s plánem nebo plán amendovat.
2. `DEFAULTS.difficulty` je `0`, `testDifficulty` vrací `0` pro mix (`app/quiz.mjs:7,136-139`), `cleanSettings` validuje integer 0..3 (`:169`); plán §4/§5.6 chce `"all" | 1 | 2 | 3`. Funkčně konzistentní, ale je to jiný kontrakt – rozhodnout a sjednotit (vč. rádií `app/settings.js:59-64`, která používají čísla místo stringů).
3. `review` spojuje více odpovědí `'; '` a v pořadí klikání, plán §5.4 chce `', '` a pořadí dle `opts` – `app/quiz.mjs:76-79`. Ověřeno: `a: "a; d"`.
4. `isCorrect` pro choice přijme i stringový index – `app/quiz.mjs:127`, ověřeno `"0"` → `true`; §5.3 chce integer.
5. `normalizeAnswer` stringifikuje non-string (`app/quiz.mjs:89`, `normalizeAnswer(5) === "5"`), plán chce `""`; a `"1,0"` se normalizuje na `"1,0"`, ne na `"1.0"` dle kroku 5 §5.1 (`:101-102`). Dopad na grading minimální (guard je string), ale kontrakt nesedí.
6. `retakeTest` ignoruje `h.n` a bere `questions.length` (`app/quiz.mjs:141-144`), takže nikdy nevrátí `null` při „nedostatku“ otázek; §5.7 chce `newTest(..., h.n)` a `null` při nedostatku. UI fallback `app/page.js:142-146` takřka nemůže nastat.
7. `right` se počítá jen když `shown` (`app/page.js:249`), plán §7.1 chce `right = isCorrect(...)` pro všechny typy.
8. `topics` v `Settings` se počítají z celé banky, ne z banky filtrované obtížností (`app/page.js:13,212`); §7.2 chce témata viditelná i s 0 po filtru obtížnosti, ale počty mají respektovat obtížnost.
9. Texty v `app/settings.js:121` se liší od §7.2: label „Benevolentní psaní“ místo „Tolerantní vyhodnocení psaných odpovědí“, hint jiný. Funkce OK, jen copy.
10. `README.md:3-4` sice uvádí 132, 52/55/25 a typy, ale chybí dokumentace velikosti hard poolu (25) a stropu `COUNTS` (100) dle §7.4; poznámka o 25 je jen v `app/settings.js:66`.
11. `app/settings.js:53-67` nezobrazuje počty témat filtrované obtížností (viz minor 8) a `counts.all` je vždy 132 i při zvolené obtížnosti.
12. Appendix B má u N23 sedm variant, §8 povoluje 2–5; implementace věrně kopíruje appendix. Jde o rozpor v plánu, ne vadu implementace – sjednotit dokumentaci.

## Co je v pořádku

- 132 otázek, 52/55/25, 117/7/8, přesné rozložení témat dle §8, každé téma easy+hard.
- Prvních 100 otázek bit-identických (hash), `d` dle tabulky, 32 nových otázek 1:1 s appendixem B.
- `newTest` (write bez `opts`, multi 2–3 `ok`, shuffle textů), `updateWrong`, `score`, `needed`/`passed`, `pool` dle obtížnosti, frozen `result` po submitu a jeho persistování, header obtížnost z `testDifficulty`, retake přes `retakeTest`, import přes `cleanData`.
- `app/history.js` beze změny zvládá stringy nových typů (`a`/`c`), retake i mazání.
- `app/layout.js:6` má „ze 132“; grep nenašel žádné „ze 100“ / „out of 100“.

## Poznámka k bráně

Build prošel až na druhý pokus kvůli `SecurityFatalError`; doporučení na upgrade Next.js je součástí výstupu a má se předat uživateli.
