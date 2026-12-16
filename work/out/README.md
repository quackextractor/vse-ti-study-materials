# Studijní taháky TI

Šest PDF pro tři dny přípravy, vždy dvě témata na den. Každý tahák je zkrácená
verze přednáškových slidů a článku: místo desítek stran textu má 5–7 stran,
jeden pracovní příklad na každý pojem a rychlokvíz s odpověďmi.

| Den | Soubor | Téma | Stran | Slov | Čtení |
|---|---|---|---|---|---|
| 1 | `01-1a-cisla.pdf` | Čísla a numerické datové typy | 6 | 1 899 | ~10,7 min |
| 1 | `02-1b-algoritmy.pdf` | Algoritmy a výpočetní složitost | 6 | 1 709 | ~9,0 min |
| 2 | `03-2a-datove-struktury.pdf` | Datové struktury | 6 | 1 507 | ~8,0 min |
| 2 | `04-2b-pole.pdf` | Pole a operace na něm | 6 | 1 472 | ~8,1 min |
| 3 | `05-3a-logika.pdf` | Výroková logika | 6 | 1 874 | ~9,7 min |
| 3 | `06-3b-stromy.pdf` | Stromy I | 7 | 1 722 | ~9,9 min |

Celkem 37 stran a zhruba 55 minut čtení místo 455 stran a 212 minut zdrojů.
Obrázky jsou jen u věcí, které se špatně představují slovem: poziční váhy,
kódy záporných čísel, tři pohledy na REAL, růst funkcí, paměť pole vs. seznamu, adresní
aritmetika, kapacita dynamického pole, row/column-major, hradla, UDNF,
anatomie stromu, BST a split 2-3-4 uzlu.

## Jak to vzniklo

- `work/source-text/` obsahuje text všech 18 zdrojových PDF.
- `work/content/` obsahuje markdown předlohy, `work/figures/` obrázky.
- `work/scripts/build_guides.py` skládá PDF (ReportLab, DejaVu, A4).
- `work/scripts/check_guides.py` hlídá strany, slova, čtení, glyfy a přetečení.
- `work/scripts/verify_numbers.py` přepočítává všechny číselné příklady.
- `work/scripts/render_pages.py` vyrenderuje stránky do `work/render/`.

Opakovaný build:

```bash
python work/scripts/make_figures.py
python work/scripts/build_guides.py
python work/scripts/check_guides.py
python work/scripts/verify_numbers.py
```

Poznámka k 1a: zdrojový slide u násobení vytiskl `0,8539739`, správné
zaokrouhlení na sedm platných číslic je `0,8539730`; tahák používá správnou
hodnotu a rozdíl vysvětluje.

## Kalkulačka a sloučená teorie

| Soubor | Co to je | Stran |
|---|---|---|
| `07-kalkulacka-cviceni.pdf` | 23 řešených případů v 11 tématech na Casio fx-991EX, 10 sad cvičení, odpovědi a tahák | 28 |
| `08-teorie-vse.pdf` | všech 12 teorií v jednom PDF, obsah s odkazy | 82 |

Build:

```bash
python work/scripts/calc_figures.py
python work/scripts/build_calc_pdf.py
python work/scripts/merge_theory.py
python work/scripts/check_calc_pdf.py
```

## Závěrečné testy a vyplněné varianty

| Soubor | Co to je |
|---|---|
| `10-zkusebni-test.pdf`, `10-zkusebni-test-reseni.pdf` | průběžný mock test, 5 úloh, 40 bodů, 45 minut, s klíčem |
| `15-finalni-test.pdf`, `15-finalni-test-reseni.pdf` | závěrečný test všech 12 témat, 7 úloh, 60 bodů, 60 minut, s klíčem |
| `15-finalni-test-reseni-vyplneno.pdf` | závěrečný test všech 12 témat s vyplněnými řešeními, postupy a komentáři přímo v prázdném testu |
| `16-finalni-test-dny1-5-A.pdf`, `16-finalni-test-dny1-5-A-reseni.pdf` | závěrečný test dnů 1–5, varianta A, s klíčem |
| `16-finalni-test-dny1-5-B.pdf`, `16-finalni-test-dny1-5-B-reseni.pdf` | závěrečný test dnů 1–5, varianta B, s klíčem |
| `16-finalni-test-dny1-5-A-reseni-vyplneno.pdf` | varianta A s vyplněnými řešeními, postupy a komentáři přímo v prázdném testu |
| `16-finalni-test-dny1-5-B-reseni-vyplneno.pdf` | varianta B s vyplněnými řešeními, postupy a komentáři přímo v prázdném testu |

Vyplněné varianty mají řešení tmavě červeně, kód v barevném bloku se syntaxí a stromy v tmavě modrém inkoustu. Build a kontrola:

```bash
python work/scripts/build_filled_solutions.py A
python work/scripts/build_filled_solutions.py B
python work/scripts/build_filled_solutions.py FULL
python work/scripts/check_final_tests.py
```

Detailní QA průběh je v `docs/qa-notes-filled-solutions.md`.
