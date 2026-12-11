# VŠE TI study materials

Short Czech study guides covering all 12 TI topics, plus a calculator guide and two practice tests.

## Start here

- [All theory in one PDF](work/out/08-teorie-vse.pdf) - all 12 topics, 82 pages, clickable table of contents.
- [Final test](work/out/15-finalni-test.pdf) - 8 tasks, 72 points, 90 minutes.
- [Final test - answer key](work/out/15-finalni-test-reseni.pdf) - solutions and point allocation.
- [Mock midterm](work/out/10-zkusebni-test.pdf) - first six topics, 5 tasks, 40 points, 45 minutes.
- [Mock midterm - answer key](work/out/10-zkusebni-test-reseni.pdf) - solutions and point allocation.
- [Calculator exercises](work/out/07-kalkulacka-cviceni.pdf) - 23 worked cases across 11 topics on the Casio fx-991EX, with screen previews and practice.

## Guides

| # | File | Topic | Pages |
|---|---|---|---|
| 01 | `01-1a-cisla.pdf` | Čísla a numerické datové typy | 6 |
| 02 | `02-1b-algoritmy.pdf` | Algoritmy a výpočetní složitost | 6 |
| 03 | `03-2a-datove-struktury.pdf` | Datové struktury | 6 |
| 04 | `04-2b-pole.pdf` | Pole a operace na něm | 6 |
| 05 | `05-3a-logika.pdf` | Výroková logika | 6 |
| 06 | `06-3b-stromy.pdf` | Stromy I | 7 |
| 09 | `09-4a-halda-huffman.pdf` | Halda a Huffmanovo kódování | 7 |
| 10 | `10-4b-parsovaci-stromy.pdf` | Gramatiky a parsovací stromy | 7 |
| 11 | `11-5a-grafy.pdf` | Grafy | 7 |
| 12 | `12-5b-modularni.pdf` | Modulární aritmetika a RSA | 7 |
| 13 | `13-6a-automaty.pdf` | Konečné automaty | 7 |
| 14 | `14-6b-tridy-slozitosti.pdf` | Třídy složitosti | 7 |

All guides are in [`work/out`](work/out). Source Markdown, figures and build scripts are in [`work`](work). Rebuild the guides with:

```
python work/scripts/build_guides.py
python work/scripts/merge_theory.py
python work/scripts/check_guides.py
python work/scripts/check_calc_pdf.py work/out/08-teorie-vse.pdf
python work/scripts/build_final_test.py
```

The quiz bank lives in the separate `vse-problemy-kviz` repository.

Course PDFs and other copyrighted source materials are not included.
