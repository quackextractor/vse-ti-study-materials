# Implementační review B (proti plánu) – kolo 2

Datum: 2026-11-29
Revizor: B (against plan), plán revision 4 + appendix A/B
Rozsah: `app/quiz.mjs`, `app/page.js`, `app/settings.js`, `app/questions.json`, `scripts/check.mjs`, `app/layout.js`, `app/history.js`, `README.md`

## Verdikt: REVISE

Skóre: **40 / 50**

Čtyři z osmi majorů z kola 1 jsou uzavřené, dva částečně a dva zůstávají otevřené (validátory a testovací matice). Aplikace funguje, obsah je správný a obě brány projdou; zbývající vady jsou kontraktní (co se přijme z importu/ručně upravených dat) a chybějící regresní asserty, ne rozbité chování.

## Ověřené brány

- `npm test`: OK – 132 otázek; `{1:52, 2:55, 3:25}`, `{choice:117, multi:7, write:8}`; témata sedí s §2 + přírůstky (Frame 24, Kognitivní 16, Analýza 13, Explore 13, Sebepoznání 12, Problémy 11, Komunikace 11, Decide 11, Prezentace 11, Práce 6, AI 4).
- `npm run build`: 1. běh `SecurityFatalError` (exit 1), 2. běh stejně (exit 1), 3. běh prošel (exit 0) – `Compiled successfully`, routes `/` a `/_not-found` statické. Next.js 16.4.3. **Doporučení na upgrade Next.js se musí předat uživateli** (`next upgrade --agent=security`).
- Legacy hash prvních 100 `{t,q,o,e}` (sort_keys, ensure_ascii=False, separátory `,`/`:`): `4a2c7e84f806aa8b545401cfdaa3b2c6b6707e83fba2ce219657df22c99e3163` – přesně dle §11. Ověřeno ručně; v testech chybí (viz major 2).
- Banka: 7 multi (vše 5 možností, vždy 3 `ok`), 8 write, všechny choice mají 4 možnosti; každé téma má easy i hard.

## Stav majorů z kola 1

| # | Téma | Stav | Důkaz |
|---|---|---|---|
| 1 | Vždy viditelný obtížnostní badge | uzavřeno | `app/page.js:292` renderuje `DIFF_LABEL[q.d \|\| 1]` bez podmínky; `app/page.js:15` mapa 1/2/3 → Lehká/Střední/Těžká |
| 2 | Psaná odpověď jako `input` | uzavřeno s minor | `app/page.js:299-309` má `input type="text"`, `autoComplete="off"`, `spellCheck={false}`, `disabled={done}`, placeholder; `aria-label` se liší (minor 1) |
| 3 | Hint u multi | uzavřeno | `app/page.js:296` „Vyber všechny správné odpovědi.“ |
| 4 | 300 ms debounce progressu | uzavřeno s minor | `app/page.js:96-105` 300 ms `setTimeout`, `app/page.js:107-113` flush na `beforeunload`; okamžitý zápis při submit chybí (minor 2) |
| 5 | Starý dokončený progress bez `result` | uzavřeno | `app/page.js:81-91` dopočítá `points/need/pass/lenient` a `setResult`; efekt `:96-105` výsledek zapíše |
| 6 | Přísné validátory dle §6.2 | **otevřeno** | viz major 1 |
| 7 | `isAnswered` u multi validuje prvky | uzavřeno | `app/quiz.mjs:110-115` integer, rozsah, unique; ověřeno `[0,0]`, `[5]`, `["0"]` → false |
| 8 | Testovací matice §11 | **otevřeno (částečně)** | viz major 2 |

## Blockers

Žádné. End-to-end chování (test, review, historie, retake, progress, import/export) funguje.

## Majors

1. **Validátory jsou stále měkčí než §6.2** – `app/quiz.mjs:196-217`.

   - `app/quiz.mjs:201` `q.opts.length < 2` propustí choice se 2, 3 i 5 možnostmi. Ověřeno: `cleanProgress({test:[{q:'a',opts:[{text:'x',ok:true},{text:'y',ok:false}]}],answers:{}})` vrátí objekt, stejně 5 možností. §6.2 chce přesně 4.
   - `app/quiz.mjs:204` `ok >= 2 && ok < q.opts.length` propustí multi s 5 možnostmi a 4 `ok` (ověřeno) i 6 možnostmi. §6.2 chce 4–5 možností a 2–3 `ok`.
   - `scripts/check.mjs:110-111` navíc fixture se 2 možnostmi očekává přijetí, takže test tento nesprávný kontrakt zakonzervuje.
   - Chybí: `write` s duplicitními variantami po lenient normalizaci (§3.3), `o.ok` musí být boolean (teď projde i `"yes"`), `q.d` 1..3 u položek testu.

   Fix: v `validTestItem` větvit přesně: choice `q.opts.length === 4 && ok === 1`; multi `q.opts.length >= 4 && q.opts.length <= 5 && ok >= 2 && ok <= 3`; `q.opts.every(o => typeof o?.text === 'string' && typeof o?.ok === 'boolean')`; u write odmítnout `new Set(q.a.map(a => normalizeAnswer(a, true))).size !== q.a.length`; `d` validovat jako `int(q.d, 1, 3)`. Fixture na `scripts/check.mjs:110-111` přepsat na 4 možnosti a přidat případy 3/5 možností choice, 4 `ok` multi, 6 možností multi.

2. **Testovací matice §11 pořád není úplná** – `scripts/check.mjs:1-152`.

   Uzavřeno: multi exact/subset/superset/pořadí (`:131-135`), `"1,0"` vs `"10"` (`:136`), `SMART.` (`:137`), dash/slash/× (`:138-139`), frozen `result` round-trip (`:140-141`), per-topic easy+hard (`:143-148`), 200 draws, coverage 7×20, duplicate text, `needed`, `passed`.

   Chybí (každý bod je explicitně v §11):

   - `LEGACY_HASH` a kontrola prvních 100 – v celém repu není (grep 0). Fix: přidat konstantu a kanonizaci dle §11, assert po každé změně banky.
   - Staré rozložení 45/42/13 a diff proti 100řádkové difficulty table – `scripts/check.mjs:25` kontroluje jen total 52/55/25. Fix: načíst `2026-11-29-quiz-difficulty-table.md` (nebo vložit pole 100 `d`) a porovnat index po indexu.
   - Metadata: žádný assert na `app/layout.js`/`README.md` = 132 a na zákaz „ze 100“/„out of 100“. Fix: `readFileSync` + regex asserty.
   - `review` přesné stringy, `a/c`, unanswered `null`, pořadí multi dle `opts` – `scripts/check.mjs:104-107` jen agreguje `ok/a!==null/c`. Fix: fixture se 4 možnostmi, odpověď `[2,0]`, očekávat `a: "A, C"` a `c: "A, C"`.
   - `updateWrong` add/remove pro všechny typy a respektování lenient – `scripts/check.mjs:91-92` testuje jen all-correct → `[]`. Fix: mixed test, jedna špatná choice, jedna špatná write (strict vs lenient), jedna správná multi; assert add i remove.
   - `pool` pro `difficulty: 2` a nezměněný `all` – `scripts/check.mjs:95-96` má jen 3 a 1. Fix: `pool(..., {difficulty:2}, []).length === 55` a `pool(..., DEFAULTS, []).length === 132`.
   - `isCorrect` multi duplicate/out-of-range – `:131-135` je nemá. Fix: `[0,0]` false, `[0,5]` false (u fixture s 2 `ok`).
   - „po submit změna `lenientWrite` nemění `points`“ – chybí unit i smoke test. Fix: čistá funkce/helper, který vrací `result` přednostně, nebo node test nad uloženým `{test,answers,done,result}` a změněným nastavením.

## Minors

1. `app/page.js:305` – `aria-label={`Odpověď na otázku ${i + 1}`}` místo plánem předepsaného „Psaná odpověď“ (§7.1). Fix: dosadit literál, nebo plán amendovat.
2. `app/page.js:96-105`, `:138-156` – submit nezapisuje progress okamžitě, jen restartuje 300 ms timer; unmount se neflushuje (jen `beforeunload` na `:107-113`). §7.1 chce okamžitý zápis při submit/unmount. Fix: v `submit()` zapsat `{test, answers, done: true, result: r}` přímo a nastavit `latest.current`; přidat unmount efekt s prázdnými deps, který flushne `latest.current`.
3. `app/page.js:135` – `test.every((q) => q.d) ? testDifficulty(test) : 0` obchází fallback `(q.d ?? 1)`; starý progress bez `d` zobrazí „smíšená obtížnost“ místo „Lehká“ (§5.6, §15/M3). Fix: `const testD = testDifficulty(test);`.
4. `app/quiz.mjs:76-78` – `review` spojuje `'; '` a řadí multi podle klikání; §5.4/§7.3 chce `', '` a pořadí dle `opts`. Ověřeno: `{a:"C; A", c:"A; C"}`. Fix: indexy brát `q.opts.map((o,j)=>j).filter(j => picked.includes(j))`, join `', '`.
5. `app/quiz.mjs:147-150` – `retakeTest` ignoruje `h.n` a nikdy nevrátí `null` při nedostatku; §5.7 chce `newTest(questions, h.n)` a `null`, pokud `questions.length < h.n`. Ověřeno: 1 otázka + `n:20` → test délky 1.
6. `app/quiz.mjs:133` – choice `isCorrect` přijme stringový index (`"0"` → true). §5.3 chce integer. Fix: `Number.isInteger(answer) && ...`.
7. `app/quiz.mjs:88-90` – `normalizeAnswer(5) === "5"`, §5.1 chce `""` pro non-string. Fix: `if (typeof value !== 'string') return '';` (chování gradingu se nezmění, guard je už v `isCorrect`).
8. `app/quiz.mjs:127-132` – multi `isCorrect` duplicity tiše dedupuje; `isCorrect({opts:[{ok:true},{ok:false}]}, [0,0])` → true. §5.3 chce false. Fix: `if (picked.size !== answer.length) return false;`.
9. `app/quiz.mjs:103` – chráněná čárka se vrací jako `,`, plán krok 5 chce `.`; `"1,0"` se tak nerovná `"1.0"`. Dopad minimální, ale je to jiný kontrakt. Fix: rozhodnout a sjednotit (nebo plán amendovat).
10. `app/quiz.mjs:175` – `cleanSettings` používá `difficulty: 0` pro „všechny“, §4 chce `"all" | 1 | 2 | 3`. UI je konzistentní (`app/settings.js:59-64`, `pool` na `:32`), jde o jiný kontrakt. Fix: sjednotit reprezentaci, nebo §4 amendovat.
11. `app/page.js:13`, `:245-252` – `TOPICS` i `counts` se počítají z celé banky; §7.2 chce `counts` z banky filtrované obtížností (případně `skip`) a `topics` z banky filtrované jen obtížností. Nyní „Všechny (132)“ zůstává 132 i při zvolené obtížnosti a počty témat ignorují obtížnost.
12. `app/settings.js:121` – label „Benevolentní psaní“ a hint neodpovídají §7.2 („Tolerantní vyhodnocení psaných odpovědí“, hint „Ignoruje velikost písmen, diakritiku a přebytečné mezery.“). Funkce OK, jde o copy.
13. `app/page.js:141-145` – chybí guard `missing >= 0` před `getElementById` (plán §7.1); při `-1` by `card.scrollIntoView` spadl. Prakticky nedosažitelné (`canSubmit` false implikuje chybějící odpověď). Fix: obalit `if (missing >= 0) { ... }`; `querySelector('input, textarea')` může zůstat, textarea už neexistuje.
14. `app/page.js:282` – `right` se počítá jen když `shown`; §7.1 chce `right = isCorrect(...)` pro všechny typy (stylování pak řídit `shown`). Funkčně bez dopadu.
15. `README.md:3-5` – dokumentuje 132, obtížnosti i hard pool 25, ale chybí strop `COUNTS` 100 (100otázkový test) dle §7.4 a poznámka o tom, že psané otázky nelze vypnout.
16. `app/quiz.mjs:196-217` – kromě majoru 1: `validTestItem` nevaliduje `q.d` u položek a `validAnswer` neodmítá přebytečné klíče v `answers`; §6.2 mluví jen o hodnotách, ale je to další nedotažená přísnost.
17. Data: některé write varianty splývají po lenient normalizaci – např. `P × D`/`PxD`/`P x D`, `how map`/`how-map`/`howmap`, čtyři varianty u Chevallierovy trojice. §3.3 říká „no duplicate normalized variants“, ale zároveň §11 vyžaduje, aby `P×D` a `P × D` prošly; jde o rozpor plánu. Fix: rozhodnout (dedupovat varianty, nebo §3.3 zmírnit na „žádné dva varianty se neshodují ve strict režimu“) a přidat assert.

## Co je v pořádku

- 132 otázek, 52/55/25, 117/7/8, přesné rozložení témat, každé téma easy+hard.
- Prvních 100 otázek bit-identických (hash výše), nové otázky 1:1 s appendixem B.
- `newTest` (write bez `opts`, multi 3 `ok`, shuffle textů), `addSeen`, `score`, `needed`/`passed`, `pool` dle obtížnosti, frozen `result` v UI i po reloadu, header obtížnost, retake, import přes `cleanData` s kontrolou klíčů, historie 200.
- `isAnswered` u choice/multi/write je přísné; `shouldReveal` pouští multi/write až po submitu.
- `cleanHistory` bere stringy `a/c` nových typů; `app/history.js` funguje bez změny schématu.
- `app/layout.js:6` i `README.md` uvádějí 132; grep nenašel „ze 100“ ani „out of 100“.
- `npm test` zelené, build po retry projde.

## Poznámka k bráně

Build potřeboval tři běhy: první dva skončily `SecurityFatalError` (Next.js security vulnerability), třetí prošel. Doporučení na upgrade Next.js (`next upgrade --agent=security`) je součástí výstupu a musí se předat uživateli.
