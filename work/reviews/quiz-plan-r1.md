# Review: quiz difficulty, new types and written answers (round 1)

Plan: `C:\Projects\VŠE\TI\docs\superpowers\plans\2026-11-29-quiz-difficulty-writing.md`
Repo: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz`
Reviewer budget: 15 minutes, adversarial pass.

**Score: 27 / 50**
**Verdict: REVISE.** The plan has the right shape and a good compatibility instinct, but it is still a design note rather than an implementation plan. Several omissions are not "nice to have": drawing a written question crashes the app, saved mixed tests are silently discarded, and the test suite cannot go green as described.

---

## Blockers

### B1. `newTest` cannot draw the two new types (crash and wrong grading)

Plan §3.2/§3.3 define `opts` and `a`, but §8's `app/quiz.mjs` row omits `newTest`, and §9 has no task for it.

`app/quiz.mjs:39` unconditionally does:

```js
.map((q) => ({ ...q, opts: shuffle(q.o.map((text, i) => ({ text, ok: i === 0 }))) }))
```

- A `write` question has no `o`; `q.o.map` throws `TypeError: Cannot read properties of undefined (reading 'map')` on the first draw. `start()` is on the mount path (`app/page.js:51`), so the app can crash on load.
- A `multi` question gets exactly one `ok` at index 0; `c` is ignored, so only the first option is ever correct.

**Fix:** add an explicit contract to §5 or a new §3.5 and a task in §9:

```js
const type = q.type ?? 'choice';
if (type === 'write') return { ...q };
const opts = q.o.map((text, i) => ({ text, ok: type === 'multi' ? q.c.includes(i) : i === 0 }));
return { ...q, opts: shuffle(opts) };
```

Test with a fixture bank containing all three types and 200 draws: write has no `opts`; multi has 2-3 `ok` and the `ok` texts equal the source `c` texts before shuffling; choice has exactly one `ok`. Add `newTest` to the §8 row.

### B2. `cleanProgress` discards every saved multi/write test

`app/quiz.mjs:110-119` requires every question to have an `opts` array with exactly one `ok`:

```js
q.opts.filter((o) => o?.ok).length === 1
```

- Multi has 2-3 correct options, so it fails.
- Write has no `opts`, so it fails.
- On reload `app/page.js:66` gets `null` and silently starts a new test; the user loses the unfinished test.

Plan §10 says `cleanProgress` accepts mixed progress, but §5/§9 never define the rule.

**Fix:** specify and test a per-type validator: missing `type` means `choice`; choice accepts `opts` with exactly one `ok`; multi accepts `opts` with 2-3 `ok`; write accepts a non-empty `a` array and no `opts`; `answers` values must be integers in range for choice, arrays of unique in-range integers for multi, strings for write, `undefined` otherwise. Test old choice-only progress, mixed progress, and a JSON round-trip.

### B3. A written question crashes the page before the user can answer

Plan §6.1 describes render branches, but never says to change `score`, `right` or `review`.

- `app/page.js:93` calls `score(test, answers)`.
- `app/quiz.mjs:64` does `q.opts[answers[i]]`; for a write question `q.opts` is `undefined`, so render throws immediately.
- `app/page.js:214` `q.opts[picked]?.ok` also throws for write; the optional chain is on the result, not on `q.opts`.
- `app/page.js:224` `q.opts.map(...)` throws for write.
- `app/page.js:109` calls `review`; `app/quiz.mjs:59` does `q.opts.find(...)`, which throws for write.

**Fix:** every grading access must branch on `q.type` and use `isCorrect`; no `q.opts` access for write. Add a pure view helper (`questionView(q, answer, done, instant, lenient)`) or at least fixtures that call `score`/`review` with a write question so this is caught without a browser.

### B4. `score`, `review` and `updateWrong` have no exact contract and remain index-based

Plan §5 only says they take an optional `lenient` argument. There are no signatures, no return shapes, and no list of call sites.

Current code:

- `app/quiz.mjs:49-53` `updateWrong` uses `q.opts[answers[i]]?.ok`.
- `app/quiz.mjs:56-61` `review` uses `q.opts[answers[i]]` and `q.opts.find(...)`.
- `app/quiz.mjs:63-65` `score` uses `q.opts[answers[i]]?.ok`.

For a multi answer array and a write answer string this is `undefined` at best and a `TypeError` at worst. Page call sites are `app/page.js:93`, `:109`, `:110`.

**Fix:** pin the exact signatures and delegate all three to `isCorrect`:

```js
export function score(test, answers, lenient = true) { ... }
export function review(test, answers, lenient = true) { ... }
export function updateWrong(wrong, test, answers, lenient = true) { ... }
```

Add tests with choice index `0` (falsy), multi `[0, 2]`, write `"SMART"`, unanswered, and strict/lenient.

### B5. `isCorrect` / `normalizeAnswer` contract is ambiguous, and strict mode contradicts itself

Plan §5:

- `isCorrect(q, answer, lenient = true)` does not say whether `q` is the **source** question (`o`, `c`, `a`) or the **drawn** question (`opts` with `ok`). Choice says "selected option must have `ok`" (drawn), multi says "set of `ok` indexes" (drawn), write uses `a` (both). If the §10 tests build source fixtures, multi will fail after the shuffle.
- Strict mode says "exact string after trim; no case or diacritic folding", but the earlier bullet says "Trim, collapse internal whitespace, and remove a trailing period/comma in both modes". Those are different rules.
- `q.lenient === false` is not in the signature even though §5 says it overrides the global setting.
- The §10 test only distinguishes `"SMART"` from `"smart"`; it never tests the per-question override.

**Fix:** state that `q` is a drawn question (`opts` with `ok` for choice/multi, `a` for write; missing `type` means choice). Define accepted answer types explicitly: integer index for choice, array of unique integers for multi, string for write; anything else returns `false`. Define `effectiveLenient = lenient && q.lenient !== false`. Write a normalization table and test the 2x2 matrix: global lenient on/off x per-question override on/off. Decide one strict rule and test it (recommended: strict trims outer whitespace only; internal whitespace, case, diacritics and punctuation are significant).

### B6. Answered/submit/instant state is under-specified and crashes on empty multi or whitespace write

Plan §6.1 says `answered` counts only valid answers, but the existing code stays:

- `app/page.js:92` `answered = Object.keys(answers).length`
- `app/page.js:96` `canSubmit = answered === total || s.partial`
- `app/page.js:101` `test.findIndex((_, i) => answers[i] === undefined)`

A multi toggled to `[]`, or a write containing `"   "`, has a key and is counted as answered. `canSubmit` can therefore be true while the question is invalid. On submit, `missing` is `-1`, `document.getElementById('q-1')` is `null`, and `card.scrollIntoView(...)` throws.

Instant feedback is also wrong:

- `app/page.js:213` `shown = done || (s.instant && picked !== undefined)`.
- For multi, `picked` becomes `[]` after a toggle-off, or `[0]` after the first checkbox: `shown` becomes true and `disabled={shown}` prevents selecting the rest.
- For write, `shown` becomes true after the first keystroke; `right` is computed as false and the card turns red.
- `app/page.js:214` `right = q.opts[picked]?.ok` is not usable for either type.

Plan §6.1 says "multi reveal after an answer is selected" and "write after submit", but "an answer" for multi is undefined and no state rule is given.

**Fix:** export `isAnswered(q, answer)` and use it for `answered`, `canSubmit`, `missing` and focus. Guard `missing >= 0`. Define:

```js
shown = done || (s.instant && q.type !== 'write' && q.type !== 'multi' && isAnswered(q, picked))
```

or add an explicit "Zkontrolovat" button for multi. Disable inputs only when `done` (or when a choice is revealed); never disable a write before submit. Use `right = isCorrect(q, picked, s.lenientWrite)`. Test choice index 0, empty multi, whitespace write, and toggle-off multi.

### B7. The `npm test` gate cannot go green as written

Plan §9 Task 1 says "Run `npm test`; expected fail until bank updated". That leaves the suite red across several tasks and contradicts per-behavior red/green.

Concrete assertions that must change:

- `scripts/check.mjs:7` `bank.length === 100`.
- `scripts/check.mjs:11` every question has exactly 4 options.
- `scripts/check.mjs:22` exactly one `ok` per draw.
- `scripts/check.mjs:40` five tests cover 100 questions; with 132 this no longer covers the bank, and a seventh test will have seen repeats.
- `scripts/check.mjs:54-58` random `newTest(bank, 2)` and then `t[0].opts.findIndex`; after the feature lands, `t[0]` can be a write question and crash or produce nonsense.
- `scripts/check.mjs:63` assumes a choice question.
- `scripts/check.mjs:71` logs "100 questions".

Plan §10 also requires a hash of `{t,q,o,e}` "before/after", but gives no baseline, so the test cannot be written.

**Fix:** make a Task 0/1 that rewrites the structural assertions to 132 and type-aware checks, and moves logic tests onto deterministic fixtures. Keep the suite green between tasks. Add a checked-in `LEGACY_HASH` constant (e.g. SHA-256 of canonical JSON of the first 100 `{t,q,o,e}`) and compare against it. Update the coverage test to use 7 tests and assert the expected fresh/repeat split.

### B8. The two core deliverables are unspecified: 100 difficulty labels and 32 questions

Plan §4 says the 100 existing questions get "a curated `d` ... reviewed manually"; §9 Task 2 says "add `d` to all 100". The implementer must invent 100 labels. Plan §7 gives 8 example answers, not 32 questions. This is the main source of fact, Czech and topic risk, and two implementers will produce different banks.

**Fix:** add an appendix (or a separate checked-in `docs/superpowers/plans/2026-11-29-quiz-difficulty-table.md`) with `index | short question | d | one-line rationale` for all 100, and a `new-questions.md` with full JSON for all 32: topic (exact string), type, `d`, prompt, options/correct indexes or accepted answers, explanation, and the source question/lesson. Require the count report to match the agreed final counts. Without this, "three meaningful difficulties" is not reviewable.

---

## Majors

### M1. 45/40/15 is arithmetically fine but 15 hard in the old bank is not defensible; 31 hard is thin

Arithmetic: 45+6 = 51 easy, 40+10 = 50 medium, 15+16 = 31 hard. That part is consistent.

The old-bank target is the problem. Under the plan's own taxonomy, "one simple calculation" is level 2, so Q71 and Q75 (weighted criteria, risk score) are not hard. The real level-3 candidates in the current bank are roughly Q28, Q30, Q38, Q39, Q62, Q69 (and maybe Q14/Q15), about 8-10 questions. Forcing 15 hard means mislabelling medium questions, which undermines the filter.

Hard practice depth: a 20-question hard test has 20 fresh questions, the second test has 11 fresh + 9 repeats, and after two tests all 31 are seen. "132 total" is enough for all-level practice, not for sustained hard practice. Either lower the hard target honestly (e.g. old 45/42/13, new 6/10/16 = 51/52/29), add ~12 more new hard questions, or accept and document that hard practice is a two-test pool. Add an exact-count assertion, not "at least 25".

Relevant plan sections: §4, §7, §13.

### M2. New types exist only in the hard filter

§4's taxonomy puts "multi-select, written recall with variants" at level 3, and §7 puts all 4 multi and all 4 write into the 16 hard. Consequence: a user who selects "Lehká" or "Střední" never sees a multi-select or written question, which undercuts the goal "harder and more varied questions" and hides the feature.

**Fix:** assign difficulty by cognitive demand, not response format. Put at least one multi and one write in easy, two each in medium, and the rest in hard. Alternatively add a type filter and state that all multi/write are hard by design.

### M3. Header difficulty is not tied to the test

§6.1 says the header shows the active difficulty. If it reads `s.difficulty`, changing the setting mid-test or after a reload labels a hard test as easy/medium. `retake` also mixes question difficulties.

**Fix:** derive from the drawn test (`testDifficulty(test)` returns the common `d` only when all questions share it, otherwise `all`) or store `difficulty` in the saved progress and use that. Test reload and retake.

### M4. Settings counts have no interface

§6.2 says "live counts" and "topic counts reflect the difficulty filter", but `app/page.js:186` passes static `TOPICS` and `poolSize`, and `Settings` has no `difficultyCounts` prop. The implementer has to guess the prop shape and whether `skip` / `pool='wrong'` apply.

**Fix:** define exact props, e.g. `counts={{ all, 1, 2, 3 }}` and `topics` computed from the same filtered bank; state whether counts ignore `pool='wrong'`; add a test with `skip` and each difficulty.

### M5. Lenient matching has real false accepts

The punctuation list removes `.` and `,` globally, so `"2.0"` and `"20"` normalize equal, and `"1,0"` and `"10"` normalize equal. That matters for numeric answers such as risk score 20 or slide count 10. The §11 risk note mentions "5" vs "5 proc", but that pair is not equal under the proposed rules, so the stated risk is not the actual risk.

**Fix:** specify normalization as an ordered table; protect a decimal separator between digits (or do not strip `.`/`,` between digits); add false-accept tests (`"2.0"` vs `"20"`, `"1,0"` vs `"10"`, `"SMART."` vs `"SMART"`). Keep accepted lists curated.

### M6. Multi-select model still has ambiguities

Beyond B1: exact-set semantics with duplicate indexes, out-of-range indexes, empty array as unanswered, review order and join, and the fact that `q.c` refers to original indexes after the shuffle. §3.2 says `opts` carries `ok`, but never says "do not use `q.c` after drawing".

**Fix:** define that `isCorrect` uses `opts`, review uses `opts` in display order, duplicates are rejected or deduplicated, empty array means unanswered, and `c` is source-only. Add subset/superset/duplicate/out-of-range tests and an exact review assertion such as `a === "A, C"`, `c === "A, C, E"`.

### M7. Score is not frozen at submit

`app/page.js:93` recomputes `points` with the current `s.lenientWrite`. A user can submit, open settings and turn leniency off; the displayed score and pass status change while the saved history keeps the old `p`/`pass`.

**Fix:** snapshot `points`, `need`, `pass` and `lenientWrite` at submit (and restore them with progress), or disable rescoring after submission. Add a manual UI test.

### M8. Write input lifecycle is unspecified

§6.1 does not say `disabled={done}`. After submit the user can edit a written answer, changing the displayed score while history is frozen. The plan also specifies a placeholder but no label.

**Fix:** `disabled={done}`, `spellCheck={false}`, `autoComplete="off"`, and an `aria-label` or visible label. Decide whether the stored answer is raw or trimmed before review. Add a manual test.

### M9. Retake, import/export and progress restore have no tests

§10 does not test `retake`, even though acceptance says it works for all types. `app/page.js:118-125` filters by question text and calls `newTest`; a write retake crashes until B1 is fixed. There is also no full export -> `cleanData` -> re-import round-trip test with the new fields.

**Fix:** extract `retakeTest(bank, h)` into `app/quiz.mjs`, test it with mixed types, missing bank questions and a saved history item; add a round-trip test.

### M10. Progress is written on every keystroke

`app/page.js:75-77` stores the whole test on every `answers` change. A written answer writes localStorage per character, with synchronous JSON of the test object. On a low-end phone this can jank.

**Fix:** debounce (e.g. 300 ms) or save on blur/submit; document the trade-off against the "keep unfinished test" guarantee.

### M11. Section 10 coverage is incomplete and some gates are unenforceable

Missing tests (beyond the blockers):

- `newTest` shape and multi option-shuffle mapping; write has no `opts`.
- `isAnswered` / `canSubmit` / focus; choice index 0; empty multi; whitespace write.
- instant reveal: write and multi do not reveal before submit; choice does.
- empty pool and `count > pool` (hard 31 vs count 50/100).
- per-question `lenient: false` in both global modes.
- duplicate/out-of-range multi indexes; `c` uniqueness and range in the bank.
- numeric false accepts.
- `cleanProgress` answer types, not just test shape.
- export/import round trip; retake; `testDifficulty`.
- `q.d` must be an integer, not just `1..3`; unknown `type` and unknown `t` must fail.
- `a` non-empty, string-only, no duplicate normalized variants.
- `app/layout.js:6` and `README.md:3` still say 100.
- `app/quiz.mjs` no longer assumes `q.o`/first-option-correct for all types.

§10 says "every topic has all three difficulties where feasible", which conflicts with §4 "every topic must have at least one hard question"; "where feasible" makes the assertion optional. Replace it with explicit assertions (recommended: every topic has at least one hard question; global 51/50/31 or the final agreed counts; every topic has at least one easy question).

§12's "manual node checks for 200 draws per difficulty" should be automated in `scripts/check.mjs`; "schema report" has no command. Add the exact command and expected output.

### M12. Task granularity violates TDD

§9 Task 1 bundles model helpers, validators and fixtures and expects red until the bank update; Task 2/3 are large content tasks; Task 4 bundles three renderers and state changes; there is no task for `newTest`, `cleanProgress`, `isAnswered`/`shouldReveal`, or the layout metadata. The writing-plans skill asks for one behavior per test cycle and a green suite at each boundary.

**Fix:** split into tasks: (0) rewrite structural checks; (1) normalization + tests; (2) `isCorrect` per type + tests; (3) `newTest` + tests; (4) grading/review/updateWrong + tests; (5) validators + old/new data tests; (6) bank `d` table; (7) new content; (8) page renderers + answered/instant; (9) settings/history/header; (10) docs/metadata; (11) verification. Each step gets one test, one command, expected output, commit.

### M13. Naming and file list are inconsistent

- §4 uses `DEFAULT_SETTINGS.difficulty`, but the repo exports `DEFAULTS` (`app/quiz.mjs:1`). There is no explicit `DEFAULTS.difficulty` / `DEFAULTS.lenientWrite` addition.
- §8 omits `app/layout.js:6` ("20 náhodných otázek ze 100") and `README.md:3` ("100").
- `COUNTS` max is 100 (`app/quiz.mjs:14`) while the bank becomes 132; decide whether to add 125/132 or document the cap.

**Fix:** use `DEFAULTS`, list the exact new fields, add `layout.js` and `README.md` to §8, and state the count behavior.

### M14. Topic strings in the plan do not match the bank

§2 abbreviates "FrED – Decide", "Prezentace", "Sebepoznání", "Komunikace", "Kognitivní zkreslení". The actual strings are:

- `FrED – Decide a rizika`
- `Prezentace a rétorika`
- `Sebepoznání a osobní rozvoj`
- `Komunikace a týmová spolupráce`
- `Kognitivní zkreslení a práce s informacemi`

If the new questions copy the plan's abbreviations, they create new topics and break counts.

**Fix:** copy exact strings and add a `TOPICS` set assertion in `scripts/check.mjs` so an unknown topic fails.

### M15. "Controlled by a boolean setting" is ambiguous

Goal §1 says the written-answer type is "controlled by a boolean setting"; §6.2's switch only controls leniency. There is no way to disable written questions. A user who dislikes typing still gets them in hard tests.

**Fix:** state explicitly that the setting controls tolerance only and writes cannot be disabled, or add a type filter. Pick one; do not leave it to the implementer.

### M16. Content facts, Czech and sources need a gate

§7 examples need source alignment: "risk score 20" (4x5, consistent with Q74?), "10 slides" (Q92), "FrED 3 phases" (Q19), "5 Whys" (Q54), "Pecha Kucha 20x20" (Q97). The plan says "reuse wording where an existing explanation is the source" but gives no per-question source mapping.

Czech consistency: "Napiš odpověď" (informal) vs existing "Napište"/"Zodpovězeno"; "Lehká/Střední/Těžká" labels; "Všechny" as a difficulty label is ambiguous. Add a short style rule and a content review checklist: grammar, diacritics, one-sentence explanation, no contradiction with existing `e`, exact topic string.

### M17. Difficulty badge is coupled to `showTopic`

§4 says the badge appears only when `s.showTopic` is on. Hiding topics also hides difficulty, which is surprising and unrelated. Decide: always show difficulty, or give it its own toggle. Minor product issue, easy to fix.

---

## Direct answers to the seven review questions

1. **Does the plan deliver three difficulties, 32 questions, multi-select and written answers without breaking 100/rp1 data?**
   Not as written. The model and compatibility intent are there, but `newTest`, `cleanProgress` and all grading functions still assume choice-only. Drawing a write question crashes; a saved mixed test is discarded. The 32 questions and the 100 `d` assignments are not specified, so the content is delegated to the implementer.

2. **Are signatures, validation and UI state precise enough?**
   No. `normalizeAnswer`/`isCorrect` are the only signatures; `score`/`review`/`updateWrong` are unspecified; `cleanProgress` has no per-type rule; `newTest` is missing; `isAnswered`/`shown`/`right` are not defined. Hidden breakages: `score`/`review`/`updateWrong` callers, progress restore, retake, import/export, instant feedback, focus, empty pool, index 0.

3. **Is lenient matching well-defined and testable, including strict and per-question override?**
   Not yet. Strict mode contradicts itself; the per-question override is not in the signature or tests; punctuation stripping creates numeric false accepts. The one normalization test is too weak.

4. **Is multi-select unambiguous?**
   No. Option shuffling does not remap `c`, exact-set semantics for duplicates/out-of-range are unstated, empty array vs unanswered is unstated, review order/join is unstated, and instant feedback would lock the question after the first checkbox.

5. **Are counts/content distribution realistic? Is 45/40/15 defensible, and is 132 enough for hard practice?**
   45/40/15 plus 6/10/16 is arithmetically consistent (51/50/31). 45 easy is plausible for this recall-heavy bank, but 15 old hard is not defensible under the plan's own taxonomy; ~8-10 old questions are genuinely level 3. 132 total is enough for all-level practice; hard-only 31 is thin (a 20-question test repeats after two tests). Rebalance or add hard questions, and assert final counts.

6. **Test coverage: what is missing or wrong in section 10?**
   See M11. The biggest gaps are `newTest`, `isAnswered`/submit/instant, `cleanProgress` answer types, retake, import/export round trip, index 0, per-question strict, multi shuffle/review, numeric false accepts, and a real baseline for the hash. The "where feasible" topic clause weakens a hard requirement, and the 200-draw check is manual rather than a gate.

7. **Content risk and scope creep?**
   Topic strings are abbreviated and can create new topics; facts need source mapping; Czech style is unspecified; 32 questions are not written. Scope creep is limited (optional type label, difficulty badge coupling, `globals.css` optional), but the plan adds a new setting (`lenientWrite`) and new question types without an explicit type filter, so "controlled by a boolean" needs clarification.

---

## What is good (keep it)

- The compatibility rules in §3.4 and the explicit non-goals in §1 are the right instinct.
- Keeping history `{q,a,c,ok}` strings avoids a schema migration; multi as `"A, C"` and write raw is sensible.
- No partial credit for multi, exact set match, and curated accepted variants are the right calls.
- The risk list in §11 names the real categories (subjectivity, leniency, ambiguous distractors, imported data, quota, typos).
- The idea of a content hash for the old 100 is good; it just needs a baseline and an exact canonicalization rule.
- Settings hint for lenient matching and the "write reveals on submit" intent are good UX; they need the state rule from B6.

## Suggested minimum to reach ship (>=40)

1. Fix B1-B7 with exact code contracts and tests.
2. Add the 100-row `d` table and the 32-question content spec (B8).
3. Rebalance hard content and state final counts (M1), and distribute new types across difficulties (M2).
4. Add the M11 test matrix and split tasks per M12.
5. Resolve M5/M6 (normalization and multi semantics) with a table and tests.
6. Add the missing files/metadata (M13, M14) and clarify the setting (M15).

No plan or repo files were edited in this review.
