# Review plánu: obtížnost, nové typy a psaná odpověď (kolo 3)

- Plán: `docs/superpowers/plans/2026-11-29-quiz-difficulty-writing.md` (rev. 3)
- Přílohy: `...-quiz-new-questions.md`, `...-quiz-difficulty-table.md`
- Repo: `C:\Users\Soul\Documents\GitHub\vse-problemy-kviz` (jen čtení)
- Metoda: strojová kontrola banky (100) i nových otázek (32), hash, počty, duplicity, `c`/`d`/témata; ruční čtení §4–§15 a obou příloh.

**Skóre: 42/50. Verdikt: REVISE.** Data a kontrakty jsou v pořádku, ale jedna nová otázka má věcně špatnou správnou odpověď a obtížnosti nových otázek neodpovídají taxonomii §4. Samotné N17 stačí na REVISE.

## Stav připomínek r2

| Item | Stav | Důkaz |
|---|---|---|
| B9 (N23 duplicita) | uzavřeno | N23 je nově vzorec rizika; 0 duplicit textu v 132 |
| B10 (AI easy) | jen formálně | N32 má `d=1`, ale je to aplikace/posouzení, ne jednokrokové vybavení; viz B11 |
| M3 (fallback) | uzavřeno | §5.6 `testDifficulty` používá `(q.d ?? 1)`, starý progres zobrazí Lehká |
| M7/M18 (perzistence) | design uzavřen | §6.2 a §7.1 ukládají `result`; chybí test – viz M23 |
| M19 (typy) | uzavřeno | 17/7/8 a matice 3+2+2 / 6+0+3 / 8+5+3 strojově sedí |
| M20 (`needed`) | uzavřeno | §5.4 zachovává `needed(total, pass)`, volá se `test.length` |
| M21 (témata) | uzavřeno | §7.2 filtruje jen podle obtížnosti, nikdy podle `skip` |
| M11 (matice §11) | neuzavřeno | §15 tvrdí result/`needed`/duplicity v §11; §11 je nemá |
| M16 (zdroje) | částečně | příloha má jen mapování téma→blok, ne zdroj u každé položky; §8 tvrdí „source“ |

## Blocker B12: N17 učí špatný význam zkratky CIDNI

N17 („Co znamená písmeno I ve zkratce CIDNI?“, write, `d=1`) označuje za správné **„Immediate (okamžitý)“**. Banka na indexu 11 (`app/questions.json`) vykládá CIDNI jako **Complex, Ill-Defined, Non-Immediate but Important**; index 13 totéž potvrzuje. Písmena I tedy znamenají **Ill-Defined** a **Important**; „Immediate“ je pouze uvnitř negace „Non-Immediate“. Otázka tím označí za chybnou pravdivou možnost „Important (důležitý)“ a vysvětlení „I zde znamená Immediate“ je nepravdivé. Student, který látku umí, odpoví špatně.

**Oprava:** ptát se na jednoznačné písmeno (např. „Co znamená N v CIDNI?“ → Non-Immediate), nebo na „Important“; nikdy nenechat správnou odpověď „Immediate“. Po opravě znovu ověřit `d` a vazbu na Q11/Q13.

## Blocker B11: obtížnosti nových otázek jsou nadsazené, 52/51/29 neplatí

Většina „hard“ položek je opačná definice téhož faktu, který má stará banka jako `d=1`:

| Nová | `d` | Stará stejná znalost | `d` |
|---|---|---|---|
| N13 (how map, write) | 3 | Q68 (index 68) | 1 |
| N19 (MECE, write) | 3 | Q17 (index 17) | 1 |
| N20 (3 příčiny, multi) | 3 | Q86 (index 86) | 1 |
| N11 (brainstorming, multi) | 3 | Q63 (index 63) | 1 |
| N14 (SMART A, choice) | 2 | Q2/Q4 (indexy 2,4) | 1 |
| N09/N27/N29 (definice, write) | 2 | Q17/Q53/Q82 | 1 |
| N31/N30 (téměř duplicitní) | 3 | Q0/Q84 | 2 |

Konzervativní překlasifikování jen N13, N19, N20, N11 dává nové **9/11/12** a celkem **54/53/25**; hard pool je 25, ne 29. Tím padá §4 (řádky 71–72), §14, Task 8/9 i poznámka o hard poolu v README. N32 je 5 možností se 3 správnými a posuzuje chování – na `d=1` to není; pokud dostane `d=2`, je AI easy věcně 0 a B10 se vrací.

**Oprava:** kalibrovat podle rationale ve staré tabulce, přidat do nové přílohy sloupec „rationale“ (stará tabulka ho má), počty přepočítat nebo doplnit skutečně těžké položky. Nepřeznačovat rekognici na hard jen kvůli dosažení 29.

## Major M22: Task 1 nemůže skončit zeleně

§10 Task 1 říká přepsat `scripts/check.mjs` „for 132“ a mít Green. Banka má ale 100 až do Task 9 a Task 8 asertuje 45/42/13. Suite bude červená v Taskách 1–8, což odporuje §10 („expected all pass“ po každém tasku).

**Oprava:** Task 1 ponechá expected 100 a jen ztypizuje fixtures; Task 8 nastaví 100/45/42/13; Task 9 bumpne na 132/52/51/29. Nebo přesunout obsah před strukturální přepis.

## Major M23: §11 neobsahuje to, co §15 slibuje; metadata test je vakuový

§15 (řádek 304) tvrdí, že matice pokrývá perzistenci `result`, `needed`, duplicity a AI easy. §11 (řádky 255–270) nemá ani `result`, ani `needed`, ani test duplicit; má jen per-topic easy/hard, retake, `testDifficulty` a export. Metadata test „layout.js/README neobsahují ‚100 otázek‘“ projde bez úprav, protože skutečné stringy jsou „ze 100“ a „out of 100“.

**Oprava:** doplnit explicitní body – `cleanProgress` s platným/chybějícím/poškozeným `result`, reload po přepnutí `lenientWrite`, `needed(test.length, pass)`, jedinečnost textu v 132 – a assertovat přítomnost „132“ / nepřítomnost „100“ v layoutu i README.

## Minor

- N09 nemá varianty „5 x proč“, N23 „pravděpodobnost x dopad“, N03 mezernaté pomlčky; normalizér zachová `×`, `*`, `-`, `–`, ale kurátorské seznamy pokryjí jen přesné tvary.
- Nápověda v nastavení „hned po výběru“ u multi/write neplatí; odhalení je až po odeslání (§5.5).
- `ok` v review po odeslání má používat `result.lenient`, ne živé `s.lenientWrite`; §7.1 zamrzuje jen points/need/pass.
- §4 říká „exact per-topic counts are in the appendix“, ale ani jedna příloha je netabuluje.
- M16: doplnit zdroj u každé položky, nebo v §8 zúžit tvrzení na mapování po tématech.

## Skóre

Data 10/10, kontrakty 9/10, obsah a obtížnost 5/10, testy 6/10, proveditelnost 7/10, dokumentace 5/10 → **42/50**.

**Verdikt: REVISE.** Blockery B11 a B12, majory M22 a M23; po jejich opravě lze znovu hodnotit, zda 52/51/29 a hard pool 29 vůbec platí.
