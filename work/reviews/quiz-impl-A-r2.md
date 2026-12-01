# Review A (as-is) – kviz, kolo 2

Datum: 2026-11-29
Repozitář: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Rozsah: `app/page.js`, `app/quiz.mjs`, `app/settings.js`, `app/history.js`, `app/questions.json`, `scripts/check.mjs`, `README.md`, `app/layout.js`

## Verdict: revise (jeden major, oprava na jeden řádek až deset řádků)

**Skóre: 45 / 50**

`npm test` prošlo (exit 0, 132 otázek, 52/55/25, 117/7/8).
`npm run build` prošlo napoprvé bez `SecurityFatalError` (Next 16.4.3 vypíše jen advisory o známé zranitelnosti, routes `/` a `/_not-found` statické).

**Blockery: žádné.**

## Ověřené opravy z kola 1

| Oprava | Kde | Výsledek |
|---|---|---|
| Badge obtížnosti vždy s názvem | `app/page.js:292` | `DIFF_LABEL[q.d \|\| 1]` – „Lehká/Střední/Těžká“ se renderuje vždy, nezávisle na `showTopic` i na filtru (M1 B). |
| Psaná odpověď je `input` | `app/page.js:299-309` | `type="text"`, `autoComplete="off"`, `spellCheck={false}`, `disabled={done}`, `aria-label` (text je „Odpověď na otázku N“, ne plánovaný „Psaná odpověď“ – funkčně v pořádku). |
| Hint u multi | `app/page.js:296` | „Vyber všechny správné odpovědi.“ se zobrazí jen u `type === 'multi'`. |
| Debounce 300 ms + flush | `app/page.js:96-113` | Efekt zapisuje `latest.current` po 300 ms, cleanup timer ruší, `beforeunload` zapisuje okamžitě. Ref se aktualizuje v efektu, takže flush nikdy nezapíše starší test než ten aktuální. |
| Backfill starého dokončeného testu | `app/page.js:76-91` | `done && !result` spočítá `points/need/pass/lenient` a `setResult`; zápis zpět zajistí efekt na `:96` (v deps je `result`, takže se po backfillu přepíše i localStorage). Ověřeno na starém tvaru progressu (bez `type`/`d`/`result`): `cleanProgress` ho přijme, `score` vrátí správný počet. |
| Validátory progressu | `app/quiz.mjs:196-238` | `validTestItem` + `validAnswer` (unique indexy, integer, rozsah) – multi `[0,0]` i `["0"]` už progress shodí, ne jen `isAnswered`. |
| `isAnswered` multi strict | `app/quiz.mjs:110-115` | `[0,0]`, `[5]`, `["0"]` → `false`; testy `scripts/check.mjs:127-130`. |
| Strop historie 200 | `app/page.js:152`, `app/quiz.mjs:189,193` | Zápis i `cleanHistory` řežou na 200; `int(h.n,1,200)` sedí s max. počtem otázek. |
| Lenient interpunkce | `app/quiz.mjs:100-101` | `-`, `–`, `—`, `/`, `*`, `×` → mezera; testy `scripts/check.mjs:138-139` (`elevator-pitch` = `Elevator Pitch`, `P×D` = `P × D`). Všechny psané odpovědi v bance, které tyto znaky obsahují (`Hero – Treasure – Dragon`, `reframing`, `P*D`…), teď normalizují na společný tvar. |
| Zámek volby po instant reveal | `app/page.js:324` | `disabled={done \|\| (shown && type === 'choice')}` – po odhalení už nejde přepnout na zelenou možnost, exploit z M3 je zavřený. Multi/write se neodhalují (`app/quiz.mjs:137-140`). |
| Zmrazený lenient/pass po submitu | `app/page.js:129-134`, `:148` | `points/need/ok/lenient` z `result`, karta (`:282`) i hlavička (`:231`) používají zmrazené hodnoty; přepnutí „Benevolentní psaní“ ani posuvníku po odevzdání nemění skóre, `need` ani barvy. |
| Import odmítne cizí JSON | `app/page.js:210-212` | `junk` i `{foo:1}` skončí v `catch` s chybou; `cleanData('junk')` už jen jako fallback (test `scripts/check.mjs:119`). |
| Clamp count/pass | `app/quiz.mjs:170-171` | `count` musí být v `COUNTS` (jinak 20), `pass` 10–100 zaokrouhlený na 5; select ani slider se nerozejdou se stavem. |
| Pořadí `legend` | `app/page.js:287-288` | `legend` je první dítě `fieldset`, meta řádek je až za ním. |
| Klíč historie | `app/history.js:35` | klíč `h.d-index` – duplicitní timestamp z importu už nevyrobí duplicitní klíč (`cleanHistory` duplicity pořád pouští, ale to teď nevadí). |

## Major

### M1 – Import pořád tiše smaže data, když cizí JSON obsahuje jediný známý klíč
`app/page.js:210` kontroluje jen `['settings','seen','wrong','history'].some((k) => k in raw)`. Soubor jiné aplikace se `"settings"` (nebo `"history"`) projde, `cleanData` z něj udělá defaulty a `app/page.js:214-218` přepíše nastavení, seen, wrong i historii; `app/page.js:218` pak ohlásí „Data byla importována.“ Ověřeno: `{"settings":{"foo":1}}` → prázdná data + hláška o úspěchu. Původní M2 (`junk`, `{foo:1}`) je opravený, zůstává jen tahle užší, ale pořád reálná varianta.

Fix (jeden blok): validovat tvar, ne přítomnost klíče, např.
`const okShape = raw && typeof raw === 'object' && raw.settings && typeof raw.settings === 'object' && Array.isArray(raw.seen) && Array.isArray(raw.wrong) && Array.isArray(raw.history);` a při neúspěchu throw do stejného `catch`. Ideálně doplnit `app: 'reseni-problemu-kviz'` do exportu (`app/page.js:197`) a při importu ho vyžadovat (starý export bez markeru pustit jen při splnění `okShape`). Test do `scripts/check.mjs` jako čistá funkce `validateImport(raw)`.

## Minor

1. **Procento v hlavičce po odevzdání skočí na efektivní práh.** `app/page.js:134` počítá `passPercent = Math.round((result.need / total) * 100)`, zatímco před odevzdáním tiskne `s.pass`. Pro `count: 25`, `pass: 70` je `need = 18`, takže hlavička před submitem říká „70 % (18 b.)“ a po submit 72 %, historie a nastavení zůstanou na 70 %. Oprava: uložit do `r` v `app/page.js:148` i `passPct: s.pass` a v `:134` tisknout `result.passPct`, nebo procento počítat vždy stejně (`Math.round((needed(total, s.pass) / total) * 100)`).
2. **Badge u obnoveného starého testu lže.** `app/page.js:135` správně pozná chybějící `d` a hlavička řekne „smíšená obtížnost“, ale `app/page.js:292` u každé takové otázky vykreslí `DIFF_LABEL[undefined || 1]` = „Lehká“. Starý progress (banka bez `d`) je reálná cesta – uživatel po nasazení obnoví rozpracovaný test. Oprava: `{q.d ? DIFF_LABEL[q.d] : 'Obtížnost neznámá'}` nebo badge při chybějícím `d` nevykreslovat.
3. **Strop 200 testů může přetéct kvótu a pak tiše přestane fungovat ukládání všeho.** `app/page.js:151-152` tvrdí „well under the localStorage quota“, ale jeden test na 100 otázek má ~21,5 kB (změřeno na `review()` celé banky, průměrná položka 214 B), 200 takových = ~4,1 MB; se `seen`/`wrong`/`settings` a `progress` se dostanete na limit ~5 MB. `store` (`app/page.js:25-30`) polyká `QuotaExceededError`, takže přestane ukládat i progress, seen a wrong, bez jakéhokoli signálu. Test na 20 otázek je v pohodě (0,83 MB / 200). Oprava: strop podle velikosti (`while (JSON.stringify(h).length > LIMIT) h.shift()`), nebo u starších položek zahazovat `items`, nebo při chybě `store` aspoň jednou `console.warn`/zmenšit historii.
4. **`cleanProgress` neomezuje `result.points`/`result.need`.** `app/quiz.mjs:229-236` ověří jen integer a boolean, takže `{points:99, need:-5}` u dvouotázkového testu projde (ověřeno) a UI vypíše „99 / 2 bodů (4950 %), potřeba 0 %“. Běžný provoz to nevyrobí, jen ručně upravený localStorage nebo budoucí formát. Oprava: `int(result.points, 0, raw.test.length) && int(result.need, 0, raw.test.length)` (a zahodit `result`, ne celý progress).
5. **Hint u okamžité vazby nemluví o zámku.** `app/settings.js:119` – po opravě M3 je první klik u výběrové otázky konečný; kdo se překlikne, už to neopraví a otázka jde do `wrong`. Doplnit do hintu „…a volba už se nedá změnit“ (jedna věta), jinak je chování proti očekávání.
6. **Počty témat ignorují filtr obtížnosti.** `app/page.js:13` počítá `TOPICS` z celé banky a `app/settings.js:98,107` je tiskne i při zvolené obtížnosti (např. „Těžká“ + téma s 0 otázkami). Zůstává z kola 1 (B minor 8/11), není to regrese, ale je to poslední viditelná nekonzistence v nastavení. Oprava: předat `TOPICS` filtrované `s.difficulty`.
7. **Testy pořád nepokrývají vrstvu `page.js`.** `scripts/check.mjs` ověřuje jen `quiz.mjs`; zmrazený výsledek, zámek volby, debounce a validace importu jsou otestované jen nepřímo. Doporučení: vytáhnout čisté helpery (`resolveScoring(s, done, result)`, `validateImport(raw)`, `canEditAnswer(q, done, instant, picked)`), volat je z `page.js` a assertovat v `check.mjs` – jinak se M1 výše i zámek dají zase rozbít bez červeného testu.

## Poznámky

- **Kompatibilita dat ověřena:** prvních 100 otázek je obsahově bit-identických s `HEAD` (0 diffů na `{t,q,o,e}`; jediná změna je přidané `d`, 100/100), nová banka má 132 otázek a `type` chybí jen u starých (100), takže starý progress projde jako choice. Stará historie (`c` je string, `ok` boolean) projde `item()` beze ztráty detailů. Stará nastavení bez `difficulty`/`lenientWrite` dostanou defaulty. Starý dokončený progress bez `result` se dopočítá (viz tabulka) – to je přesně migrace, kterou nasazení potřebuje, protože předchozí verze `result` do progressu vůbec neukládala.
- `cleanSettings` mapuje neznámý `count` na 20, ne na nejbližší hodnotu z `COUNTS` (R1 A minor 1 chtěl nearest). Chování je konzistentní se selectem, jen se při importu `count: 7` změní na 20 – vědomá volba, test `scripts/check.mjs:100`.
- `normalizeAnswer` pořád rozlišuje desetinnou čárku a tečku (`2,5 != 2.5`), přestože hint říká „interpunkci ignoruje“. Dnes to nic neovlivní – žádná psaná odpověď v bance desetinné číslo nemá (ověřeno regexem nad `a`). Pokud přibude, je potřeba `,`/`.` u čísel sjednotit.
- Advisory Next.js 16.4.3 o známé zranitelnosti trvá; upgrade (`next upgrade --agent=security`) je samostatné rozhodnutí, ne blocker tohoto kola.
- Build i test proběhly bez `SecurityFatalError`; retry nebyl potřeba.
