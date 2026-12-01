# Review A (as-is) – kviz, kolo 3

Datum: 2026-11-29
Repozitář: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Rozsah: `app/page.js`, `app/quiz.mjs`, `app/settings.js`, `app/history.js`, `app/questions.json`, `scripts/check.mjs`, `README.md`, `app/layout.js`
Metoda: čtení kódu, `npm test`, `npm run build` (retry 1×), probe proti `app/quiz.mjs` a simulace importní brány; do repa jsem nic nezapisoval.

## Verdikt: SHIP (po closure checku)

**Skóre: 44 / 50 → 46 / 50 po uzavření obou majorů**

`npm test` prošlo (exit 0): 132 otázek, 52/55/25, 117/7/8.
`npm run build` napoprvé spadl na `SecurityFatalError`, retry prošel; routes `/` a `/_not-found` statické. Advisory Next 16.4.3 o známé zranitelnosti trvá, upgrade je samostatné rozhodnutí, ne blocker tohoto kola.

**Blockery: žádné.**

## Major

### M1 – Počty u rádií obtížnosti jsou po výběru obtížnosti nulové (regrese z kola 2)
`app/page.js:236` zavede `diffBank` a `app/page.js:259-264` z něj počítá i `counts` pro rádií. Témata filtrovaná obtížností jsou v pořádku (`:257`, všech 11 témat existuje v každé obtížnosti), ale počty u voleb obtížnosti filtrované být nesmí.

Naměřeno (labels ze `app/settings.js:60-63`):
- `difficulty: 3` → „Všechny (25), Lehká (0), Střední (0), Těžká (25)“
- `difficulty: 1` → „Všechny (52), Lehká (52), Střední (0), Těžká (0)“
- skutečnost je vždy 132 / 52 / 55 / 25.

Kliknutí na „Střední (0)“ přitom vybere 55 otázek; po přepnutí se label změní na „Střední (55)“, takže číslo je závislé na aktuální volbě a u ostatních voleb lže. Je to v přímém rozporu i s hintem `app/settings.js:66` („Těžká sada má 25 otázek“), který může stát vedle „Těžká (0)“. Před kolem 2 přitom `counts` vycházely z celé banky a byly správné; filtrování se přeneslo z témat i na rádií.

**Fix:** `counts` počítat z `bank`, jen `topics` z `diffBank`:
`counts={{ all: bank.length, 1: bank.filter((q) => (q.d || 1) === 1).length, 2: bank.filter((q) => q.d === 2).length, 3: bank.filter((q) => q.d === 3).length }}`.

### M2 – Import pořád přijme cizí JSON se čtyřmi klíči a tiše přepíše všechna data
Demonstrovaný případ z kola 2 (`{"settings":{"foo":1}}`, `junk`, `{foo:1}`) je uzavřený: bez markeru i bez všech čtyř klíčů skončí v `catch`. Zůstává ale fallback `app/page.js:220`, který kontroluje jen přítomnost (`keys.every((k) => k in raw)`), ne tvar. Ověřeno:

- `{"settings":null,"seen":null,"wrong":null,"history":null}` → `full === true`, `cleanData` vrátí defaulty, `app/page.js:225-228` přepíše nastavení, seen, wrong i historii a `:229` ohlásí „Data byla importována.“
- totéž pro `{"settings":{},"seen":[],"wrong":[],"history":[]}` a pro hodnoty špatných typů (`settings:"x"`, `seen:"y"`, …).
- `{"app":"reseni-problemu-kviz"}` bez dat projde také a ohlásí úspěch, i když se neaplikuje nic.

Spouštěč je užší než v kole 2 (soubor musí mít všechny čtyři klíče, tedy v praxi export z aplikace se stejným schématem), ale následek je pořád tichá ztráta dat. R2 doporučení „validovat tvar, ne přítomnost klíče“ zůstalo na fallback cestě nenaplněné.

**Fix (dva řádky):** pro nemarkerovanou cestu vyžadovat
`raw.settings && typeof raw.settings === 'object' && !Array.isArray(raw.settings) && ['seen','wrong','history'].every((k) => Array.isArray(raw[k]))`,
a stejnou kontrolu ideally i pro markerovanou (poškozený vlastní export). Doplnit test `validateImport(raw)` do `scripts/check.mjs`, jak žádalo kolo 2.

## Menší, ale reálné

1. **Obnovený starý test tvrdí „obtížnost 1“ a u všech otázek „Lehká“.** `app/quiz.mjs:229` doplní chybějící `d` jako 1 ještě před validací; `app/page.js:304` pak vykreslí `DIFF_LABEL[1]` a `app/page.js:139-140` vypíše „obtížnost 1“ i pro test, který byl smíšený. Skutečná obtížnost je přitom známá z banky podle textu otázky (prvních 100 je bit-identických, ověřeno testem), takže těžká otázka se po upgradu zobrazí jako „Lehká“. Jen display, skóre to neovlivní; minor 2 z kola 2 tím není úplně uzavřený.
2. **Testy pořád nekryjí `page.js`.** `scripts/check.mjs:31-34` importuje jen `quiz.mjs`; importní brána, zmrazený výsledek a zámek volby nemají přímý assert. Právě proto M2 přežil. Doporučení z kola 2 (čisté helpery `validateImport`, `resolveScoring`, `canEditAnswer`) zůstává.

## Co je ověřené a v pořádku

| Oblast | Zjištění |
|---|---|
| Export/import | Export nese `app: 'reseni-problemu-kviz'` (`app/page.js:205`); vlastní export se vrátí beze změny (25/70, seen 1), starý export bez markeru projde, aplikují se jen přítomné klíče. |
| Procento po submitu | `app/page.js:138` počítá z `need`, takže 25 otázek / 70 % → 18 b. → 72 % před i po submitu; 5/70 → 4 b. → 80 %. Žádný skok, shoda s `result.need`. |
| Zmrazený výsledek | `app/page.js:133-137` bere `points/need/pass/lenient` z `result`; změna `pass` na 95 po submitu nezmění `passed(14, 20, 95)`, karta ani hlavička se nepřepnou. |
| Progress | `cleanProgress` odmítne `{points:99, need:-5}` a zahodí jen `result` (progress zůstane); legacy test bez `d` projde s doplněným `d:1`; dokončený progress bez `result` se dopočítá a efekt ho zapíše. |
| Historie | Strop 200 drží na zápisu (`app/page.js:160`) i v `cleanHistory` (`app/quiz.mjs:192-196`); 250 položek → 200. |
| Tři typy | `newTest`/`score`/`review`/`isAnswered` ověřeny na choice, multi i write (write bez `opts`, multi 3 `ok`, review `a`/`c` shodné); choice po okamžitém odhalení zamčená (`app/page.js:336`), multi/write se odhalují až po submitu (`app/quiz.mjs:139-142`). |
| Nastavení | `cleanSettings` clampuje count/pass, `topics` filtrovaná obtížností, hint u okamžité vazby už zmiňuje zámek. |

## Poznámky

- Quota minor z kola 2 (`app/page.js:25-30`, `:159-160`) zůstává: `store` polyká `QuotaExceededError` a při ~4 MB historií přestane tiše ukládat. Neznovu jsem to neměřil, v běžném provozu (20 otázek) je to hluboko pod limitem; neblokuje.
- `README.md` i `app/layout.js` sedí na 132 a nezmiňují „ze 100“.
- Build po retry čistý; jediné varování je security advisory Next.js.

## Closure check (2026-11-29)

Oba majory jsou uzavřené, regresi jsem nenašel.

- **M1 zavřen:** `app/page.js:255-260` počítá `counts` z celé `bank` (132/52/55/25, ověřeno probem proti `app/questions.json`), `topics` zůstávají filtrovaná přes `diffBank` (`app/page.js:253`). Labely u rádií teď sedí na skutečné počty při každé zvolené obtížnosti.
- **M2 zavřen:** `cleanImport` (`app/quiz.mjs:254-270`) vyžaduje objekt, aspoň jeden známý klíč, správné tvary (`settings` objekt mimo pole; `seen`/`wrong`/`history` pole) a u nemarkerovaného souboru všechny čtyři klíče. `app/page.js:218-224` aplikuje jen vrácené klíče. Probem ověřeno: `null`, částečný nemarkerovaný soubor, marker-only, všechna pole `null`, špatný typ i marker se špatným `seen` jsou odmítnuty; marker se samotným `settings` projde s `keys=['settings']`, marker se všemi čtyřmi klíči projde. Testy v `scripts/check.mjs:36-43`.
- **Gates:** `npm test` exit 0 (132 otázek, 52/55/25, 117/7/8). `npm run build` napoprvé opět `SecurityFatalError`, retry prošel; routes `/` a `/_not-found` statické. Security advisory Next.js trvá, je to samostatné rozhodnutí, ne blocker.
- **Regrese:** žádná v import/export, počtech, obnově progressu, zmrazeném skóre ani u tří typů otázek; změny se týkají jen importní brány a počtů. Zbývající minory (legacy `d:1` display, `page.js` bez přímých testů, tichá quota) zůstávají neblokující.
