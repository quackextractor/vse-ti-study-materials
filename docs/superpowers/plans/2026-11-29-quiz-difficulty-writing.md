# Quiz: tři obtížnosti, nové typy a psaná odpověď

Status: implemented (2026-11-29); final reviews A 46/50 SHIP, B 45/50 SHIP with reservation; reservation (difficulty counts) fixed and closed.
Repo: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Plan: `C:\Projects\VŠE\TI\docs\superpowers\plans\2026-11-29-quiz-difficulty-writing.md`
Date: 2026-11-29

## 1. Goal

Extend the existing quiz with:

1. Three difficulty levels (easy / medium / hard), filterable and visible in the UI.
2. 32 new, harder and more varied questions, including multi-select and written answers.
3. A written-answer type with tolerant matching controlled by a boolean `lenientWrite` setting, plus a per-question strict override.
4. Full backward compatibility with existing `rp1-*` data, imports and the current 100-question bank.

Non-goals: accounts, server storage, new topics, fuzzy/edit-distance matching, changing the pass-mark model, redesigning the visual language.

## 2. Current state (facts)

- `app/questions.json`: 100 questions, `{t,q,o:[correct,d1,d2,d3],e}`; first option correct, shuffled at draw.
- `app/quiz.mjs`: `DEFAULTS`, `COUNTS`, `shuffle`, `pool`, `newTest`, `addSeen`, `updateWrong`, `review`, `score`, `needed`, `passed`, `cleanSettings`, `cleanHistory`, `cleanProgress`, `cleanData`.
- `app/page.js`: state `s/seen/wrong/history/test/answers/done/open`; keys `rp1-settings`, `rp1-seen`, `rp1-wrong`, `rp1-history`, `rp1-progress`; starts on mount when no valid progress; saves on change.
- `app/settings.js`: Test / Průběh / Vzhled / Statistiky / Data.
- `app/history.js`: `{d,p,n,pass,items:[{q,a,c,ok}]}`; `a`,`c` strings.
- `scripts/check.mjs`: plain `assert`, `npm test`.
- Next 16.4.3, React 19.3.1, Bootstrap 5.3.8.
- Exact topic strings and counts: `FrED – Frame` 21, `Kognitivní zkreslení a práce s informacemi` 12, `Analýza problému` 10, `FrED – Explore` 10, `Sebepoznání a osobní rozvoj` 9, `Problémy a jejich typologie` 8, `Komunikace a týmová spolupráce` 8, `FrED – Decide a rizika` 8, `Prezentace a rétorika` 8, `Práce s neúspěchem` 4, `AI nástroje` 2.

## 3. Data model

### 3.1 Choice (default, backward compatible)

```json
{ "t": "Téma", "q": "Otázka?", "o": ["správná", "špatná", "špatná", "špatná"], "e": "Vysvětlení", "d": 1 }
```

`type` omitted or `"choice"`; `d` required, integer 1..3. Existing `t,q,o,e` unchanged.

### 3.2 Multi-select

```json
{ "type": "multi", "t": "Téma", "q": "Vyber všechny...", "o": ["A","B","C","D","E"], "c": [0,2,4], "e": "...", "d": 2 }
```

`o` 4–5 options; `c` 2–3 unique in-range indexes. Exact set match; no partial credit. `c` is source-only after draw; grading uses `opts[].ok`.

### 3.3 Written answer

```json
{ "type": "write", "t": "Téma", "q": "Jak se jmenuje...?", "a": ["SMART", "metoda SMART"], "e": "...", "d": 1 }
```

`a` non-empty, strings only, no duplicate normalized variants; `a[0]` canonical. Optional `lenient:false` strict override. No `o`.

### 3.4 Compatibility

- Missing `type` = choice; missing `d` = 1 in code, but the bank contains `d` explicitly.
- Old `rp1-*` JSON loads unchanged; new settings fall back to defaults.
- Old history `{a,c}` strings render as before.
- Old exports validate and import.

## 4. Difficulty

- `DEFAULTS.difficulty = "all"`; allowed `"all" | 1 | 2 | 3`. Positive integers only; strings are invalid.
- `pool()` filters `s.difficulty === "all" || (q.d ?? 1) === s.difficulty`.
- Taxonomy:
  - **1**: one-step recall, acronym, definition, count, direct recognition.
  - **2**: apply one concept to a short scenario, or one simple calculation.
  - **3**: combine two concepts, diagnose, compare, multi-step calculation, or choose among near-identical cases.
- Final counts: old bank **45 / 42 / 13**; new **7 / 13 / 12**; total **52 / 55 / 25** (132).
- The hard pool is 25; a 20-question hard test leaves 5 fresh for the next one. This is documented in README, not hidden. Do not force 15 old hard questions: only 13 are defensible.
- New types: 17 choice / 7 multi / 8 write. By difficulty: easy 3 choice + 2 multi + 2 write; medium 6 choice + 2 multi + 5 write; hard 8 choice + 3 multi + 1 write. No format is hard-only; multi and write both appear at more than one difficulty.
- Every topic has at least one hard question; every topic has at least one easy question. Exact per-topic counts are in the appendix; AI easy is N32 (d=1).
- `COUNTS` stays `[5,10,15,20,25,30,40,50,75,100]`; bank 132 > max, so a 100-question test still exists and is documented.

## 5. Pure functions (exact contracts)

All functions live in `app/quiz.mjs`, are exported, and are unit-tested through `scripts/check.mjs` with fixtures. `q` in grading functions is always a **drawn** question (`opts` for choice/multi, `a` for write).

```js
export function normalizeAnswer(value, lenient = true) -> string
export function isAnswered(q, answer) -> boolean
export function isCorrect(q, answer, lenient = true) -> boolean
export function score(test, answers, lenient = true) -> number
export function review(test, answers, lenient = true) -> {q,a,c,ok}[]
export function updateWrong(wrong, test, answers, lenient = true) -> string[]
export function shouldReveal(q, answer, done, instant) -> boolean
export function testDifficulty(test) -> "all" | 1 | 2 | 3
export function retakeTest(bank, historyItem) -> drawn test
```

### 5.1 `normalizeAnswer`

- Non-string input returns `""`.
- **Strict** (`lenient === false`): `String(value).trim()` only. Internal spaces, case, diacritics and punctuation are significant.
- **Lenient**:
  1. trim and collapse internal whitespace;
  2. protect a `.` or `,` **between two digits** with `\u0001` (so `2.0`/`2,0` stay distinct from `20`/`10`);
  3. `NFD`, strip combining marks, lowercase;
  4. remove `.,;:!?„“"'’()[]{}`;
  5. restore protected separators as `.`;
  6. collapse whitespace again.
- So `"  Pět Proč. "` and `"pet proc"` match; `"2.0"` does **not** match `"20"`; `"1,0"` does not match `"10"`; `"SMART."` matches `"smart"`.

### 5.2 `isAnswered`

- choice: integer `0 <= answer < q.opts.length`.
- multi: array, length > 0, every entry an integer in range, unique.
- write: string with at least one non-whitespace character.
- Anything else: false. `null`/`undefined`/`[]`/`"   "` are unanswered.

### 5.3 `isCorrect`

- `effectiveLenient = lenient && q.lenient !== false`.
- write: `normalizeAnswer(answer, effectiveLenient)` equals a normalized `q.a` item; empty answer false.
- multi: unique sorted indexes equal the set of `opts` indexes with `ok === true`; no partial credit; duplicates/out-of-range false.
- choice: integer index and `q.opts[answer]?.ok === true`.
- unknown type: false.

### 5.4 Grading and review

- `score`: count `isCorrect` over `test`; answers object may omit keys.
- `review`: one item per question with strings:
  - `q`: question text;
  - `a`: user answer (`null` if unanswered; choice/multi option text(s) joined `", "`; write raw trimmed string);
  - `c`: canonical correct answer (choice correct option text; multi all correct texts joined `", "`; write `q.a[0]`);
  - `ok`: boolean from `isCorrect`.
- Answer order for multi is display order of `opts`, not the user's click order.
- `updateWrong`: remove correctly answered question texts from `wrong`, append wrong ones once; preserve existing order.
- `needed(total, pass)`: keep the existing numeric signature, `Math.ceil(total * pass / 100)`; `passed` unchanged. Callers pass `test.length`; do not change `passed()`.

### 5.5 `shouldReveal`

`done || (instant && q.type !== "multi" && q.type !== "write" && isAnswered(q, answer))`.

Choice reveals immediately; multi and write reveal only after submit. Multi has no "check" button; the user can toggle freely until submit.

### 5.6 `testDifficulty`

Return the common `d` when every question has the same `(q.d ?? 1)`, else `"all"`. Used by the header so changing settings mid-test cannot relabel it. Old saved progress has no `d`; the fallback keeps it at `1` instead of `undefined`.

### 5.7 `retakeTest`

`retakeTest(bank, h)` filters `bank` by `h.items.map(i => i.q)`, keeps bank order, then calls `newTest` with `h.n` and an empty seen list only if enough questions exist; otherwise returns `null`. Page falls back to a fresh test and shows a notice. Works for all types.

## 6. Drawing and validation

### 6.1 `newTest`

```js
const type = q.type ?? "choice";
if (type === "write") return { ...q };
const opts = q.o.map((text, i) => ({ text, ok: type === "multi" ? q.c.includes(i) : i === 0 }));
return { ...q, opts: shuffle(opts) };
```

- Unseen-first and topping up stay unchanged.
- A write question keeps `a`, has no `opts`.
- A multi question has 2–3 `ok`.
- `q.c` is never read after this point.

### 6.2 `cleanProgress`

Missing `type` = choice. For every test item:

- choice: `opts` array of 4 objects, exactly one `ok`, text strings.
- multi: `opts` 4–5 objects, 2–3 `ok`, valid `c` not required.
- write: `a` non-empty string array, no `opts` required.
- `answers` values: choice integer in range; multi unique integer array in range; write string; omitted otherwise.
- `result` optional in old data: if present, `{points, need, pass, lenient}` with integers/booleans; if absent (old progress), the page computes it once from the saved test/answers/settings on load and writes it back. Reject a malformed `result`. At submit the page must persist `result` next to `test/answers/done`; otherwise reopening the tab rescores with the current `lenientWrite`.
- Reject on malformed structure, unknown type, duplicate/out-of-range indexes, or an answer whose type does not match.

`cleanSettings` adds `difficulty` (default `"all"`) and `lenientWrite` (default `true`); invalid values fall back. `cleanHistory`/`cleanData` unchanged except accepting any `a,c` strings.

## 7. UI

### 7.1 `app/page.js`

- `answered` uses `isAnswered`; `canSubmit = answered === total || s.partial`; `missing` uses the first `!isAnswered`; guard `missing >= 0` before `getElementById`.
- Render:
  - choice: radios as now;
  - multi: checkboxes with hint "Vyber všechny správné odpovědi."; toggle in sorted array; no disabling until `done`;
  - write: `<input type="text" autoComplete="off" spellCheck={false} disabled={done} aria-label="Psaná odpověď" placeholder="Napište odpověď">`.
- `shown = shouldReveal(...)`; `right = isCorrect(q, picked, s.lenientWrite)` for all types.
- Submit: compute `points` once, store frozen `result = {points, need, pass, lenient}` in progress and state; history uses that snapshot. Do not rescore after submit when settings change.
- Persist `{test, answers, done, result}` in `rp1-progress`; on load, `cleanProgress` must return the saved `result` so reload does not recompute with a changed `lenientWrite`.
- Result/review text uses `review()` strings; unanswered shows "—".
- `retake` calls `retakeTest`; import uses `cleanData`; export unchanged.
- Header difficulty from `testDifficulty(test)`, not `s.difficulty`.
- Question card shows a small `Lehká/Střední/Těžká` badge **always**, independent of `showTopic`; topic remains controlled by `showTopic`.
- Progress save is debounced 300 ms for writes; save on submit/unmount immediately.
- No `q.opts` access in JSX for write; use `q.type` branches.

### 7.2 `app/settings.js`

- New `Obtížnost` fieldset in Test: `Všechny`, `Lehká`, `Střední`, `Těžká` with counts. Radio values are strings; the setter stores `Number(value)` for 1/2/3 and `"all"` for all, so `pool()` compares numbers.
- Props: `counts={{all,1,2,3}}`, computed in `page.js` from the whole bank so the four radios stay usable when a filter is active; `topics` must be computed from the bank filtered **only by difficulty**, never by `skip`, so an unchecked topic stays visible and can be re-enabled with a 0/„vynecháno“ count. Document that counts ignore `pool="wrong"`.
- New switch in Průběh: "Tolerantní vyhodnocení psaných odpovědí", hint "Ignoruje velikost písmen, diakritiku a přebytečné mezery." Default on.
- The setting controls tolerance only; written questions cannot be disabled (documented).

### 7.3 `app/history.js`

- No schema change; `review` strings.
- Multi answer `"A, C"`, write raw text, unanswered `null`.
- Optional type label; not required.

### 7.4 Metadata

- `app/layout.js:6` description changes from "100" to "132".
- `README.md:3` and any "100 otázek" text change to 132; document types, difficulty, hard-pool size, lenient setting, and count cap.

## 8. Content

- 32 new questions: `docs/superpowers/plans/2026-11-29-quiz-new-questions.md` contains full JSON, topic, type, `d`, explanation and source.
- 100-row difficulty table: `docs/superpowers/plans/2026-11-29-quiz-difficulty-table.md` with `index | d | rationale`.
- Distribution: Frame 3, Kognitivní 4, Analýza 3, Explore 3, Sebepoznání 3, Problémy 3, Komunikace 3, Decide 3, Prezentace 3, Práce 2, AI 2 = 32.
- Exact topic strings only; unknown topic fails `check.mjs`.
- Czech style: "Napište odpověď" (formal), "Lehká/Střední/Těžká", "Všechny obtížnosti".
- Every new question has a one-sentence `e` that does not contradict an existing explanation.
- Multi: 5 options, 2–3 correct, plausible distractors; no "všechny" or "žádná".
- Write: short unambiguous answer (acronym, name, number) with 2–5 curated variants; no variant that normalizes to another answer.

## 9. Files to change

| File | Change |
| --- | --- |
| `app/quiz.mjs` | new types, draw, normalization, grading, validators, defaults, helpers |
| `app/questions.json` | add `d` to 100; append 32 |
| `app/page.js` | render, answered, reveal, frozen result, header, retake, debounce |
| `app/settings.js` | difficulty fieldset, lenient switch, counts props |
| `app/history.js` | strings for new types (small) |
| `scripts/check.mjs` | type-aware structural checks, unit fixtures, legacy hash |
| `app/layout.js` | description 132 |
| `README.md` | types, difficulty, lenient, hard-pool note, 132 |
| `app/globals.css` | only checkbox/input spacing if needed |

## 10. Tasks (TDD, green between tasks)

Each task: write the failing assertion first, implement, run `npm test`, expected all pass, then next.

1. **Structural checks**: rewrite `scripts/check.mjs` bank assertions to be bank-size and type aware (100 now, 132 after Task 9); add `TOPICS` set; keep old behavior tests on fixtures. Green at 100.
2. **Normalization**: `normalizeAnswer` + table tests (lenient/strict, decimals, diacritics, punctuation, empty). Green.
3. **`isCorrect`**: choice/multi/write, duplicates, out-of-range, empty, strict override. Green.
4. **`newTest`**: 200 draws per type; write no `opts`; multi 2–3 `ok`; shuffle maps texts. Green.
5. **Grading**: `score/review/updateWrong` with index 0, multi `[0,2]`, write variants, unanswered, strict. Green.
6. **Helpers**: `isAnswered`, `shouldReveal`, `testDifficulty`, `retakeTest`. Green.
7. **Validators**: `cleanSettings`/`cleanProgress` old and mixed, answer types, import round trip. Green.
8. **Bank `d`**: apply the 100-row table; count report equals 45/42/13. Green.
9. **New content**: append 32; count report equals 52/55/25; unique text/options across all 132 (old+new); multi/write valid; every topic has ≥1 easy and ≥1 hard. Green.
10. **Page renderers**: choice/multi/write, answered/submit/focus, instant rules, frozen result, header. Green + manual node check.
11. **Settings/history/metadata**: difficulty radios, counts, lenient switch, layout/README. Green.
12. **Full gates**: `npm test`, `npm run build`, 200 draws per difficulty, export/import, no console errors. Green.

## 11. Tests (minimum matrix)

- Bank: 132; per-type counts; every `d` integer 1..3; every topic known; every topic ≥1 hard and ≥1 easy; exact 45/42/13 old and 52/55/25 total (assert by diff against the table).
- Coverage: seven draws of 20 (140 slots) must include all 132 questions and 8 repeats, with no repeats inside a single draw.
- Legacy hash: SHA-256 of `JSON.stringify`-equivalent canonical JSON (`sort_keys`, `ensure_ascii=False`, separators `,` and `:`) of the first 100 `{t,q,o,e}` is `4a2c7e84f806aa8b545401cfdaa3b2c6b6707e83fba2ce219657df22c99e3163`; check it in as `LEGACY_HASH` and compare after edits.
- `normalizeAnswer`: 2x2 lenient/strict; `"Pět Proč."` vs `"pet proc"`; `"SMART"` vs `"smart"`; `"2.0"` vs `"20"`; `"1,0"` vs `"10"`; empty/null.
- `isCorrect`: choice 0, multi exact/subset/superset/duplicate/out-of-range, write each variant, wrong, strict override.
- `newTest`: 200 draws mixed fixture; type shape; multi `ok` count; write no `opts`.
- `score/review`: mixed test; strings; `a/c`; unanswered; multi order.
- `updateWrong`: add/remove all types; lenient respected.
- `pool`: counts per difficulty; `all` unchanged; old settings default.
- `cleanProgress`: old choice-only, mixed, each malformed case, JSON round trip.
- `retakeTest`: mixed types, missing questions, insufficient pool.
- `testDifficulty`: uniform hard, mixed, reload/retake.
- Export/import round trip with new fields.
- Metadata: no rendered string contains "ze 100" or "out of 100"; `app/layout.js` and `README.md` say 132.
- Scoring snapshot: after submit, toggling `lenientWrite` and reloading does not change `result.points`; `cleanProgress` round-trips `result`; a done progress without `result` is accepted once and gets one written back.
- `needed(total, pass)`: `needed(20, 70) === 14`, `needed(5, 70) === 4`, `passed(14, 20, 70)` true and `passed(13, 20, 70)` false.
- Duplicate text: the set of question texts over the first 100 + 32 has size 132; same for the full bank after import.

## 12. Risks

- Labels subjective: table + exact counts + taxonomy.
- Lenient false accepts: decimal protection and curated variants; no fuzzy matching.
- Multi ambiguity: manual review and exact-set tests.
- Hard pool is 25: documented; a future content pass can add more.
- Imported data: validators gate, old keys preserved.
- Write input per keystroke: debounce.

## 13. Review protocol

- Plan: 3 rounds with `opencode-go/deepseek-v4.1-flash`; each round gets plan, repo facts, previous findings; score /50; ship at >=40 with no blockers.
- Implementation: 3 rounds x 2 reviewers (A as-is, B against plan), 20–30 min, blockers/majors only; fixes between rounds.
- Gates after every round: `npm test`, `npm run build`, count report, legacy hash.

## 14. Acceptance

- 132 questions; 52/55/25; three filters with correct counts; every topic has easy+hard.
- Multi and write work end to end in test, review, history, retake, saved progress, import/export.
- Lenient default on; strict switch and per-question override work; decimals are not falsely accepted.
- Old settings, seen/wrong, history, progress and exports load.
- `npm test` and `npm run build` pass; first 100 `{t,q,o,e}` byte-identical.

## 15. Round-2 closure

| Item | Fix |
|---|---|
| B9 duplicate N23 | Question reworded to "Který vzorec určuje rizikové skóre?"; uniqueness asserted across 132 in Task 9. |
| B10 AI easy | N32 reclassified to d=1; counts 7/13/12, total 52/55/25; per-topic easy+hard asserted. |
| B11 reverse-definition difficulty | N11/N13/N19/N20 reclassified to d=2; counts 7/13/12, hard pool 25; AI easy is N32. |
| B12 CIDNI item | N17 now asks for N = Non-Immediate; explanation matches bank indices 11/13. |
| M22 Task 1 at 100 | Task 1 is size-aware and green at 100; Task 9 moves to 132. |
| M23 missing tests | §11 adds result persistence, `needed`, duplicate-text and exact metadata-string tests. |
| M3 old progress header | `testDifficulty` uses `(q.d ?? 1)`; old progress renders "Lehká". |
| M7/M18 frozen result | `cleanProgress` persists/returns `result`; page saves `{test,answers,done,result}` and never rescores after reload. |
| M11 test matrix | matrix now includes result persistence, `needed`, duplicate text, AI easy. |
| M16 source mapping | appendix has topic→course-block mapping; N03 is English-only; N23 accepts `P x D`/`PxD`. |
| M19 type counts | §4 exact: 17/7/8, split 3+2+2 easy, 6+0+3 medium, 8+5+3 hard; appendix matches. |
| M20 `needed` | kept `needed(total, pass)`; callers pass `test.length`. |
| M21 topics | `topics` filtered only by difficulty, never by `skip`; unchecked topics remain visible. |
