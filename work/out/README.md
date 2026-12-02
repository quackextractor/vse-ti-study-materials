# Studijní taháky TI

Šest PDF pro tři dny přípravy, vždy dvě témata na den. Každý tahák je zkrácená
verze přednáškových slidů a článku: místo desítek stran textu má 5–6 stran,
jeden pracovní příklad na každý pojem a rychlokvíz s odpověďmi.

| Den | Soubor | Téma | Stran | Slov | Čtení |
|---|---|---|---|---|---|
| 1 | `01-1a-cisla.pdf` | Čísla a numerické datové typy | 6 | 1 899 | ~10,7 min |
| 1 | `02-1b-algoritmy.pdf` | Algoritmy a výpočetní složitost | 6 | 1 709 | ~9,0 min |
| 2 | `03-2a-datove-struktury.pdf` | Datové struktury | 6 | 1 507 | ~8,0 min |
| 2 | `04-2b-pole.pdf` | Pole a operace na něm | 6 | 1 472 | ~8,1 min |
| 3 | `05-3a-logika.pdf` | Výroková logika | 6 | 1 537 | ~8,2 min |
| 3 | `06-3b-stromy.pdf` | Stromy I | 6 | 1 634 | ~8,9 min |

Celkem 36 stran a zhruba 53 minut čtení místo 455 stran a 212 minut zdrojů.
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
| `07-kalkulacka-cviceni.pdf` | 19 řešených případů na Casio fx-991EX, po každém tématu cvičení k vyzkoušení, odpovědi a tahák | 23 |
| `08-teorie-vse.pdf` | všech šest teorií v jednom PDF, jednostránkový obsah s odkazy | 38 |

Build:

```bash
python work/scripts/calc_figures.py
python work/scripts/build_calc_pdf.py
python work/scripts/merge_theory.py
python work/scripts/check_calc_pdf.py
```
