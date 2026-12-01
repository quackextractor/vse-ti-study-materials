# Review A (as-is): implementace šesti studijních taháků

Recenzent A, pohled „tak, jak to je“. Hodnotím hotové PDF, ne plán. Čísla stran jsou strany PDF (ne tištěná folia). Všechny citace jsem ověřil v textu PDF nebo ve zdrojovém markdownu; u obrázků uvádím id souboru z `work/figures/`.

## Skóre

| Kritérium | Známka | Stručné odůvodnění |
|---|---:|---|
| Srozumitelnost | 4 | Většina výkladu má jasnou linku a konkrétní příklad; ztrácí se REAL v 1a a normální formy v 3a. |
| Přesnost | 3 | Hromada správné aritmetiky, ale dvě blokující obsahové chyby (3a UDNF, 3b hloubky listů), k nim surový markdown a několik dalších faktických posunů. |
| Hustota | 3 | Většina bloků je úsporná; 1a je o 20 % nad slovním stropem, 3b o 12 %, a 2a/2b se opakují. |
| Čeština | 3 | Přirozená čeština a správná diakritika, ale „séčky“, „i uzlů“, „modulem“, „s n = 2³¹ uzlů“ a několik kalků bije do očí. |
| Vizuály | 3 | Adresní obrázky 2b a 2a-1 jsou výborné; 3a-3 učí špatný vzorec, 1b-1 má chybnou anotaci, 3b-2 zamlčuje levé/pravé dítě. |
| Zkoušková použitelnost | 3 | Většina odpovědí je správně a část úloh vyžaduje výpočet; odpovědi ale leží pod otázkami a 1b/3b netestují to, co slibuje „Co musíš umět“. |
| Layout | 2 | Surový markdown na stránce, osiřelý příklad, rozpůlený kvíz, přes 60 % prázdná strana v 2a, badge s prázdnou buňkou v 3a/3b. |
| Celkově | 3 | Není to aritmetický průměr (ten vychází 3,0); vážím dopad: obsah je blízko použitelnému, ale tři blokující vady a rozbitý layout drží celek na 3 a znamenají revizi, ne k vydání. |

## Průchod unaveného studenta: dá se po jednom přečtení říct pět bodů?

- **1a Čísla:** ano — poziční zápis, převody, celočíselné kódy, REAL a normalizace, chyba zaokrouhlení. Bod 4 se ale láme v „první jednička se neukládá“ vs. „uloží se 23 bitů“; student si odnese nejistotu přesně v tom, co se zkouší.
- **1b Algoritmy:** ano — konečná posloupnost kroků, počítání operací, Big-O definice, řády růstu, formalizace. Obr. 1 ale tvrdí „2^50 ≈ 1,1·10^15“ u křivky, která končí na n = 20; pátý bod („2^50 je astronomické“) je pravdivý, obrázek ho ale podkopává.
- **2a Datové struktury:** ano — pole vs. seznam, zásobník/fronta, hash, bitset, rozhodovací tabulka. Tabulka ale u řádku „vložení na začátek“ dává hashi „O(1) průměrně“, což je falešný takeaway.
- **2b Pole:** ano — adresa b + i·s, cena vkládání/mazání, dynamické pole, row/column-major, srovnání. Nejčistší tahák v sadě.
- **3a Logika:** ano — spojky a tabulka, tautologie, UDNF/UKNF, minimalizace, obvody. Obr. 1 ale u řádku 00 ukazuje UDNF „¬x2“, takže student odchází s chybným vzorcem a v rozporu s tabulkou o pár řádků výš.
- **3b Stromy:** ano — terminologie, reprezentace, průchody, BST, vyvážené stromy. Text ale tvrdí, že listy 7 a 12 jsou v hloubce 3 (jsou 2), a že v řetězu je minimum O(n) (v řetězu rostoucím doprava je minimum kořen, O(1)).

## Blokující vady

### 1. 3a: Obr. 1 učí špatnou UDNF a odporuje tabulce
**Severity:** blocker  
**PDF:** `05-3a-logika.pdf`, s. 3, `3a-3.png`  
**Citace:** „ohodnocení x1 x2 / 0 0“ → „minterm (pro 1) / ¬x1 ∧ ¬x2“ → „UDNF OR mintermů / ¬x2“

**Proč je to špatně:** Pro řádek 00 je jediný pravdivý minterm `¬x1 ∧ ¬x2`; `¬x2` je pravdivé i pro řádek 10, takže to není úplná UDNF. Navíc celý tahák počítá příklad `f = x1 ∧ ¬x2`, jehož pravdivý řádek je 10, ne 00. Obrázek tedy následuje hned po tabulce a učí jinou funkci, než jakou student právě viděl.

**Přesná oprava:** V `work/scripts/make_figures.py` řádek 377 změnit na `("UDNF\nOR mintermu", "x1 ∧ ¬x2", GREEN)` a na řádku 373–374 změnit obsah prvního boxu z `"0 0"` na `"1 0"` a minterm na `"x1 ∧ ¬x2"`. Potom obrázek, tabulka i text popisují totéž. Alternativa (přepsat text na `f = ¬x1 ∧ ¬x2`) je dražší, protože musí změnit celou UKNF tabulku.

### 2. 3b: surový markdown na stránce a tabulka bez řádku „hledání“
**Severity:** blocker  
**PDF:** `06-3b-stromy.pdf`, s. 3  
**Citace:** „Vyvážený strom s n = 2³¹ uzlů má hloubku 31, degenerovaný má 2³¹ uzlů na cestě. | operace | vyvážený strom | degenerovaný strom |“

**Proč je to špatně:** Řádek s pipe znaky zůstal na konci odstavce, přetéká přes pravý okraj a je na stránce oříznutý. Výsledkem je tabulka, jejíž hlavičkou se stal řádek `hledání | O(log n) | O(n)`; hlavička „operace“ i datový řádek „hledání“ zmizely a zbyly jen řádky „vložení“ a „minimum“. Stránka vypadá jako produkční chyba a tabulka je neúplná.

**Přesná oprava:** V `work/content/3b.md` řádek 90 rozdělit: větu ukončit tečkou, pak na samostatný řádek `| operace | vyvážený strom | degenerovaný strom |`, na další `|---|---|---|` a teprve potom řádky `hledání`, `vložení`, `minimum`. Znovu sestavit a zkontrolovat, že tabulka má tři sloupce, čtyři řádky a nic nepřetéká přes okraj.

### 3. 3b: text i popisek tvrdí špatné hloubky listů
**Severity:** blocker  
**PDF:** `06-3b-stromy.pdf`, s. 1–2, `3b-1.png`  
**Citace:** „Strom na obrázku má kořen 10 v hloubce 0, listy 1, 7 a 12 v hloubce 3, takže výška je 3.“ a popisek „Obr. 1. Kořen 10 má hloubku 0, listy 1, 7 a 12 hloubku 3; výška celého stromu je 3.“

**Proč je to špatně:** Ve skutečném obrázku je 10 v hloubce 0, 5 a 15 v hloubce 1, 3, 7 a 12 v hloubce 2 a jen 1 v hloubce 3. Listy 7 a 12 tedy nejsou v hloubce 3. Definice hloubky je přitom to první, co se student učí; chyba v základním příkladu je blokující.

**Přesná oprava:** Text i popisek přepsat na „list 1 v hloubce 3, listy 7 a 12 v hloubce 2; výška stromu je 3“. Pokud chce autor opravdu tři listy v hloubce 3, musí překreslit `3b-1.png` s dalším patrem pod 7 a 12, ale to je zbytečné.

## Vážné vady

### 4. 3a: UKNF se „zjednodušuje“ špatným zákonem
**Severity:** major  
**PDF:** `05-3a-logika.pdf`, s. 3  
**Citace:** „Zjednodušení: první dva členy dají x1 (distributivita a x2 ∨ ¬x2 = 1)“

**Proč je to špatně:** `(x1∨x2) ∧ (x1∨¬x2) = x1 ∨ (x2 ∧ ¬x2) = x1 ∨ 0 = x1`. Použitý zákon je `x2 ∧ ¬x2 = 0`, ne `x2 ∨ ¬x2 = 1`. Výsledek je správný, ale odůvodněný krok je logicky nepravdivý; student, který se to naučí, udělá v písemce chybu.

**Přesná oprava:** Nahradit závorku za „(distributivita a `x2 ∧ ¬x2 = 0`)“. Pokud chce autor ukázat i verzi s OR, musí nejdřív vytknout jinak a nesmí tvrdit, že z `x2 ∨ ¬x2 = 1` vyjde `x1`.

### 5. 3a: „séčky“ místo sčítačky
**Severity:** major  
**PDF:** `05-3a-logika.pdf`, s. 3  
**Citace:** „ALU kombinuje séčky, posuvy a logické operace“

**Proč je to špatně:** „Séčky“ není české slovo ani zkratka; jde o překlep nebo zkomoleninu „sčítačky“. V části o ALU, kde se student učí, co ALU obsahuje, to vypadá jako neznalost látky.

**Přesná oprava:** „ALU kombinuje sčítačky, posuvy a logické operace“. Pokud chce autor zůstat obecný, „součty a logické operace“.

### 6. 1b: anotace 2^50 ukazuje na n = 20
**Severity:** major  
**PDF:** `02-1b-algoritmy.pdf`, s. 2, `1b-1.png`  
**Citace:** anotace „2^50 ≈ 1,1·10^15“ u konce křivky

**Proč je to špatně:** Vodorovná osa jde do 20 a konec křivky je 2^20 ≈ 1,05·10^6. Anotace 2^50 je tedy na místě, kde je 2^20, a její hodnota je o devět řádů vyšší; student si spojí „konec grafu“ s 10^15. Přesně ten bod, který má ukázat, jak rychle 2^n roste, je vizuálně nepravdivý.

**Přesná oprava:** Buď prodloužit osu na n = 50 a y do 10^15 a anotovat 2^50 až u konce, nebo anotaci změnit na „2^20 ≈ 1,0·10^6“ a 2^50 zmínit jen v textu. Zároveň oddělit `n²` a `2^n` stylem čáry (např. `n²` dashed), ne jen dvěma oranžovými odstíny.

### 7. 1a: implicitní jednička je o bit vedle
**Severity:** major  
**PDF:** `01-1a-cisla.pdf`, s. 3–4, `1a-3.png`  
**Citace:** „Mantisa 0,1101 1001 1000 0100 0110 1110 1001 má 28 bitů; do 23 bitů se vejde jen 0,1101 1001 1000 0100 0110 111 a posledních pět bitů se zahodí.“ a v obrázku „uloží se 23 bitů: 1101 1001 1000 0100 0110 111 / 5 bitů se zahodí“

**Proč je to špatně:** Text o pár řádků výš říká, že se první jednička neukládá. Když se neukládá, zbývá 27 bitů; z nich se 23 uloží a 4 se zahodí, ne 5. Uložené bity navíc nemohou začínat `1101...`, protože to je právě ta neukládaná jednička; mají začínat `1011 0011...`. Obrázek a text si tedy protiřečí o jeden bit a student neví, který model je správný.

**Přesná oprava:** Zvolit jednu konvenci a srovnat text, obrázek i tahák. Doporučuji: „první jednička se neukládá, ukládá se 23 bitů za ní: `1011 0011 0000 1000 1101 110`; zahodí se 4 bity“. Pokud chce autor ukládat 23 bitů včetně první jedničky, musí smazat tvrzení o implicitní jedničce a přepočítat přesnost.

### 8. 2a: hash nemá „začátek“, tabulka ho tam posílá
**Severity:** major  
**PDF:** `03-2a-datove-struktury.pdf`, s. 3  
**Citace:** řádky „vložení na začátek | pole O(n) | seznam O(1) | hash O(1) průměrně“ a „mazání na začátku | O(n) | O(1) | O(1) průměrně“

**Proč je to špatně:** Hashovací tabulka nemá lineární „začátek“ ani operaci „vlož na začátek“; klíč se zařadí podle hashe. Buňka `O(1) průměrně` je formálně odpověď na jinou otázku a student si odnese, že hash umí totéž co seznam. 2b přitom stejnou tabulku řeší správně přes „—“.

**Přesná oprava:** V hash sloupci dát „—“ a pod tabulku napsat „hash: vložení a mazání podle klíče O(1) průměrně, bez pojmu začátek“. Nebo řádek přejmenovat na „vložení/mazání prvku“ a u pole/seznamu rozlišit „na začátek“ jen v poznámce.

### 9. 3b: minimum v řetězu rostoucím doprava není O(n)
**Severity:** major  
**PDF:** `06-3b-stromy.pdf`, s. 3  
**Citace:** „Minimum leží v nejlevějším uzlu, maximum v nejpravějším; v řetězu je proto hledání minima i maxima O(n).“

**Proč je to špatně:** Text právě předtím popisuje řetěz z vkládání `5, 10, 15, 20, 25`, který roste doprava. V něm je minimum kořen 5 a najde se v O(1); O(n) je jen maximum. Věta je v tomto kontextu nepravdivá a student může na zkoušce tvrdit, že minimum je O(n) i pro tento strom.

**Přesná oprava:** „V tomto pravém řetězu je minimum kořen (5), tedy O(1); maximum je na konci, O(n). Obecně minimum i maximum O(h), v nejhorším případě O(n).“ V tabulce nechat `minimum O(n)` jen s poznámkou „nejhorší případ (levý řetěz)“.

### 10. 2a: obrázek je o stranu níž než text, který ho zavádí
**Severity:** major  
**PDF:** `03-2a-datove-struktury.pdf`, s. 1–2, `2a-1.png`  
**Citace:** s. 1 končí 160 pt nad okrajem, `2a-1.png` začíná až na s. 2

**Proč je to špatně:** Sekce o poli a spojovém seznamu skončí na s. 1, ale obrázek `2a-1.png`, který ji ilustruje, je až v záhlaví s. 2. Student čte definice, otočí stranu a teprve tam vidí, o čem byla řeč; s. 1 přitom zůstává z pětiny prázdná.

**Přesná oprava:** Zkrátit první dva odstavce o 10–12 řádků (nebo zmenšit obrázek na ~200 pt), aby se obrázek i s popiskem vešel na s. 1 pod sekci, nebo přesunout začátek sekce na s. 2 a nechat s. 1 končit kratším, uzavřeným textem. Obrázek a jeho výklad mají být na stejné straně.

### 11. 2a: kvíz je rozpůlený a poslední strana je z 66 % prázdná
**Severity:** major  
**PDF:** `03-2a-datove-struktury.pdf`, s. 4–5  
**Citace:** „Rychlokvíz“ na s. 4 a „Odpovědi“ hned pod otázkami; s. 5 obsahuje jen „Tahák“

**Proč je to špatně:** Odpovědi jsou vidět dřív, než student zkusí odpovědět, takže vybavování z paměti nefunguje. Strana 5 má nejnižší text v y = 272, tedy přes 60 % prázdna; to je největší layoutová díra v sadě a zároveň místo, kam se dá kvíz přestěhovat.

**Přesná oprava:** Na s. 4 nechat výklad a Chytáky, na s. 5 dát celý Rychlokvíz a Tahák, „Odpovědi“ až úplně na konec (nebo na samostatnou stranu). Tím se zaplní prázdná strana a odpovědi přestanou být vidět pod otázkami.

### 12. 3a: osiřelý „Příklad“ a tabulka bez nadpisu na další straně
**Severity:** major  
**PDF:** `05-3a-logika.pdf`, s. 2–3  
**Citace:** poslední řádek s. 2 „Příklad: f = x1 ∧ ¬x2“, tabulka začíná na s. 3

**Proč je to špatně:** Student otočí stranu a neví, k čemu tabulka patří; nad tabulkou není nadpis a příklad zůstal o stranu výš. Na s. 2 přitom zůstává 98 pt prázdných, takže stačilo málo a mohlo to být pohromadě.

**Přesná oprava:** Nad tabulku dát nadpis „Pravdivostní tabulka f = x1 ∧ ¬x2“ a celý blok (příklad + tabulka) držet pohromadě (KeepTogether). Pokud se nevejde, přesunout i řádek „Příklad“ na s. 3 a na s. 2 nechat dokončenou předchozí myšlenku.

### 13. 3a/3b: prázdná čtvrtá badge a prázdná levá patička
**Severity:** major  
**PDF:** `05-3a-logika.pdf`, s. 1 a `06-3b-stromy.pdf`, s. 1  
**Citace:** badge row „8.1 min | 1479 slov | Den 3 · 2 obrázky | [prázdný orámovaný sloupec]“; patička vlevo prázdná

**Proč je to špatně:** Šablona počítá se čtvrtou buňkou „místo N stran slidů a článku“ a s levou patičkou `PRE_READ…`; frontmatter 3a/3b ale nemá `promise`, `source` ani `replaces`, takže se vypíše prázdný rám a prázdné místo. Zároveň je tagline pod badge, zatímco u 1a/1b/2a/2b je nad ním; série tím ztrácí jednotný vzhled.

**Přesná oprava:** Doplnit do `work/content/3a.md` a `3b.md` frontmatter klíče `promise`, `source`, `replaces` (stejné schéma jako 1a), nebo v builderu čtvrtou buňku při chybějící hodnotě vůbec nevykreslovat. Srovnat pořadí tagline a badge s ostatními taháky.

### 14. 3b: jedno dítě nakreslené svisle neříká, zda je levé, nebo pravé
**Severity:** major  
**PDF:** `06-3b-stromy.pdf`, s. 3, `3b-2.png`  
**Citace:** BST 11 → 3/14, 3 → 1/7, 7 → 10, 14 → 12; hrany 7→10 a 14→12 jsou svislé

**Proč je to špatně:** U BST je levé/pravé dítě definiční vlastnost. Svislá hrana k jedinému dítěti nedá studentovi informaci, že 10 je pravé dítě 7 a 12 levé dítě 14; obrázek tak neumožňuje ověřit, že jde o BST. To je víc než kosmetika, je to ztráta učitelského obsahu.

**Přesná oprava:** V Graphviz přidat neviditelné sourozence (`style=invis`) nebo popsat hrany `L`/`R`, případně kreslit uzly na pevných x-ových pozicích. Cílem je, aby každá hrana vizuálně řekla „vlevo“ nebo „vpravo“, i když je dítě jediné.

### 15. 3b: 3-uzel a 4-uzel mají v obrázku méně dětí, než musí mít
**Severity:** major  
**PDF:** `06-3b-stromy.pdf`, s. 4, `3b-3.png`  
**Citace:** levý rodič [10, 12] (3-uzel) má jen jedno dítě [3, 5, 7]; pravý rodič [5, 10, 12] (4-uzel) má jen dvě děti [3] a [7]

**Proč je to špatně:** 3-uzel musí mít 3 děti a 4-uzel 4 děti; obrázek bez elipsy vypadá jako neplatný strom a student si odnese špatný invariant. Přitom právě rozdělení 4-uzlu je jádro látky.

**Přesná oprava:** Doplnit chybějící děti jako šedé zástupné uzly „…“ a do popisku napsat „vyznačena je jen část podstromu“. Nebo nakreslit všechny děti (u 4-uzlu čtyři) a zmenšit ostatní části.

### 16. 1b: kvíz netestuje pseudokód, který tahák slibuje
**Severity:** major  
**PDF:** `02-1b-algoritmy.pdf`, s. 4  
**Citace:** „Co musíš umět: napsat algoritmus pseudokódem“ a „Formalizace se v předmětu boduje“, ale kvíz má jen početní úlohy, jeden důkaz a vysvětlení; zápis pseudokódu v něm není a odpovědi jsou hned pod zadáním

**Proč je to špatně:** Dovednost, kterou tahák sám označuje za bodovanou (zápis algoritmu a formalizace), není procvičená. Student umí spočítat porovnání i dokázat O(n²), ale neumí napsat cyklus, což je přesně to, co ho u zkoušky potká. Odpovědi pod otázkami navíc ruší vybavování.

**Přesná oprava:** Přidat 6. otázku „Napiš pseudokód lineárního hledání a urči počet porovnání v nejhorším případě“ s řešením na konci. Odpovědi přesunout na samostatnou stranu nebo za Tahák.

### 17. 1a: přes 1 400 slov a tři místa, kde se to dá zkrátit
**Severity:** major  
**PDF:** `01-1a-cisla.pdf`, celý, zejména s. 2–3  
**Citace:** 1682 slov (badge 9.2 min); „Za 60 sekund“ má ~120 slov; „Slide v tomto místě vytiskl 0,8539739; správné zaokrouhlení sedmé číslice je 0, takže používej 0,8539730.“

**Proč je to špatně:** Tahák je o 20 % nad stropem 1 400 slov a 60sekundový box je o třetinu delší, než má být. Meta odkaz na slide („Slide v tomto místě vytiskl…“) je archivalní šum, ne učivo; student na přednášce slide nevidí a číslo 0,8539739 mu nepomůže.

**Přesná oprava:** Vypustit větu o slidu (~20 slov), zkrátit odvození násobení mantisy (~80 slov), sloučit dva Chytáky o přetečení (~50 slov), zkrátit „Za 60 sekund“ na 5 krátkých bodů po ~18 slovech (~30 slov), odstranit položky „Co musíš umět“, které se doslova opakují v těle (~40 slov), a zkrátit výklad převodů na s. 2 (~80 slov). Tím se dostane pod 1 400 a uvolní se půl strany.

### 18. 1a: Q6 osamocená na nové straně, 48 % strany prázdné
**Severity:** major  
**PDF:** `01-1a-cisla.pdf`, s. 4–5  
**Citace:** Q1–Q5 na s. 4, Q6 na začátku s. 5, hned pod ní „Odpovědi“; s. 5 končí v y = 415

**Proč je to špatně:** Kvíz je rozdělený a poslední otázka vypadá jako dodatek. Odpovědi jsou vidět hned, takže si student nezkusí vzpomenout. Strana 5 je z 48 % prázdná, zatímco s. 4 je natěsnaná (33 pt volných).

**Přesná oprava:** Přesunout dva Chytáky z s. 4 na s. 5, tím se na s. 4 uvolní místo pro všech 6 otázek; na s. 5 pak dát Chytáky, Tahák a Odpovědi až úplně na konec (nebo na samostatnou stranu). Kvíz zůstane celý a odpovědi nebudou pod očima.

## Menší vady

Všechny položky v této tabulce mají severity **minor**.

| # | Kde | Citace / jev | Proč a jak opravit |
|---|---|---|---|
| 19 | 1a s. 3 | „8 bitů exponentu včetně jednoho znaménkového (7 bitů velikosti, 0..127)“ | `0..127` je rozsah 7bitové velikosti; celkový rozsah závisí na kódování (znak–velikost `−127..127`, nebo posun). Napsat, které z nich kurz používá. |
| 20 | 1a s. 2, Obr. 1 | „3·256 + 15·16 + 9·1 + 0/16 + 12/256“ | `9·1` mezi zlomky je nekonzistentní; použít `9` nebo `9/1`. Zároveň obrázek předchází výklad zlomkové části — přesunout ho až za odstavec o `0C`. |
| 21 | 1a s. 3, Obr. 2 | popisek „nulu uprostřed rozsahu“ | Obrázek nulu neukazuje (řádky −5, −5, 3). Buď doplnit řádek s 0, nebo tvrzení z popisku vypustit. |
| 22 | 1a s. 1 | „tři-eff-devět“ | Míchá anglické hláskování s českým; napsat „tři-ef-devět“. |
| 23 | 1a s. 4, Obr. 3 | pruh 1 : 23 : 8 nakreslený v poměru ~1 : 5,5 : 2,1 | Šířky nejsou proporcionální, takže „1 bit znaménka, 23 mantisy, 8 exponentu“ vizuálně nesedí. Nastavit šířky 1:23:8 (např. 12 : 276 : 96 pt). |
| 24 | 1b s. 2, Obr. 1 | popisek `O(1)` u osy, dvě oranžové křivky | `O(1)` je nalepené na osu a vypadá oříznuté; `n²` a `2^n` se liší jen odstínem. Posunout label dovnitř grafu a `n²` udělat dashed. Legenda i přímé popisky jsou redundantní — nechat jedno. |
| 25 | 2a s. 3, Obr. 2 | zásobník bez značky „top“, kruhová fronta s nerovnoměrnými dílky | Zásobník nemá vyznačený vrchol, fronta nemá číselný příklad (`front=6, rear=2`). Přidat „top“ a jeden konkrétní insert/remove; zvážit vypuštění panelů zásobník/fronta, protože LIFO/FIFO už popisuje text a panel nepřidává číselný příklad. |
| 26 | 2a s. 3 | „Příklad: P = {0, …, 14} a M = {0, 1, 8, 11, 12}; průnik je bitový AND, sjednocení OR, rozdíl AND NOT a doplněk NOT.“ | Nejsou vidět žádné bitové řetězce, takže „příklad“ nic nepočítá. Dopsat 15bitové řetězce pro P a M a jeden konkrétní AND/OR; doplněk maskovat na 15 bitů. |
| 27 | 2a s. 3 a s. 5 | tělo „AND NOT“ pro rozdíl vs. tahák „AND/OR/XOR“ | Tělo a tahák si protiřečí a XOR se v těle nevysvětluje. Sjednotit: rozdíl `A AND NOT B`, symetrický rozdíl `XOR`, a v taháku uvést obojí. |
| 28 | 2a s. 4 | „seznam musí projít i uzlů“ | Gramatika: „musí projít i uzly“ nebo „projít všechny uzly“. |
| 29 | 2a s. 4 | „Indexy se zatočí modulem“ | Nesprávný pád; „pomocí modula“ nebo „modulo N“. |
| 30 | 2a/2b | skoro stejná tabulka pole/seznam/hash a stejný výklad pole | 2a a 2b se v den 2 navzájem dost opakují. V 2a nechat jen ADT chování a odkázat „podrobně 2b“, nebo tabulku vypustit a nechat ji jen v 2b. |
| 31 | 2b s. 3 | „posun n−k prvků“ | Chybí mezery kolem mínusu, jinde je `n − k`; sjednotit typografii. |
| 32 | 3a s. 1 | „Co musíš umět“ má 7 bodů | Strop je 3–5; sloučit „převést tabulku na UDNF/UKNF“ a „zjednodušit výraz“ do jednoho bodu. |
| 33 | 3a s. 4, Obr. 2 | NOT gate bez popsaného vstupu | Doplnit `x` na vstup, jinak je symbol neúplný. |
| 34 | 3a s. 1, 3–5 | QM je v cílech, ale chybí skupinová tabulka i otázka | Buď doplnit malou QM tabulku (3–4 mintermy) a jednu kvízovou otázku, nebo QM z „Co musíš umět“ vypustit. |
| 35 | 3b s. 1 | „s n = 2³¹ uzlů“ | Pád: „s n = 2³¹ uzly“. |
| 36 | 3b s. 1 | „strom abstraktní syntaxe“ | Kalk z angličtiny; správně „abstraktní syntaktický strom“ (AST). |
| 37 | 3b s. 2 | „O(h + 1)“ | Nestandardní; stačí `O(h)`. |
| 38 | 3b s. 5 | osiřelý bod „Rozhodování“ | Visí sám na začátku strany, patří k seznamu „Kde se stromy používají“ na s. 4. Přesunout nebo seznam zopakovat s nadpisem. |
| 39 | 3b s. 5–6 | kvíz + odpovědi na s. 5, s. 6 jen Tahák (463 pt volných, 58 %) | Odpovědi přesunout na s. 6 za Tahák; s. 5 uvolnit a s. 6 zaplnit. Zároveň přidat otázku na průchod stromem a vložení 6, které „Co musíš umět“ slibuje. |
| 40 | 2a s. 4 | Rychlokvíz 1–6: všechny otázky jen „vysvětli/pojmenuj“ | Chybí jakýkoli výpočet nebo trasování. Přidat např. „kruhová fronta N = 8, front = 6, rear = 2: kolik prvků a kam vložíš další?“ nebo „simuluj vložení 5 do hash tabulky velikosti 7 s h(k) = k mod 7“. |
| 41 | 1a s. 4–5 | „Co musíš umět“ slibuje „sečíst dvě dvojková čísla včetně přenosu“ a „vysvětlit rozdíl mezi znak–velikost, dvojkovým doplňkem a aditivním kódem“, ale kvíz má jen převody, doplněk (Q2), aditivní rozsah (Q3), zlomek, mantisu a vysvětlení přetečení (Q6); žádný čistý součet s přenosem ani srovnání tří kódů | Přidat „sečti 1101 + 1011 a výsledek ověř v desítkové“ a „v čem se liší znak–velikost, doplněk a aditivní kód pro −5?“. |
| 42 | 3a s. 1, 3b s. 1 | badge 1479 slov (3a) a 1571 slov (3b); strop je 1 400 | 3a je 5,6 % a 3b 12,2 % nad stropem. Zkrátit hlavně 3b (dlouhý výklad 2-3-4 a „Kde se stromy používají“) a 3a (7 bodů „Co musíš umět“ a QM). |

## Co funguje

- **Šedesátisekundové boxy** v 1a/1b/2a/2b/3a/3b skutečně dávají kostru: student po přečtení tuší, o čem téma je, i když ještě neumí detaily.
- **Aritmetika v 1a a 1b je převážně správná** a je vidět postup: převody, dvojkový doplněk, `3F9,0C`, `2^50`, tabulka řádů. To je přesně to, co student potřebuje vidět spočítané, ne jen popsané.
- **2b je nejlepší tahák sady:** adresa `b + i·s`, obrázek pruhu s `A[3]`, dynamické pole s `len/cap`, row/column-major s konkrétními adresami 1024/1028. Všechno sedí a obrázky nesou informaci, kterou text sám neřekne.
- **2a-1 (pole vs. seznam)** je čitelný a má dobrou pointu: pole je souvislý blok, seznam uzly s `dalsi`; student to vidí na první pohled.
- **3b dobře vypráví degradaci BST** na řetěz a potřebu AVL/2-3-4; to je přesně „proč“ za látkou.
- **Většina odpovědí v kvízech je správně** (1a Q1–Q6, 2b adresy, 3a UDNF/UKNF, 3b výška/listy/split). Kvízy nejsou jen „poznávačky“, u adres a minimalizace se opravdu počítá.
- **Typografie a diakritika** jsou v PDF v pořádku, žádné rozbité znaky; sazba je klidná a jednotná.

## Proč gate nezabral

`python work\scripts\check_guides.py` skončí s exit 0 a „hard gates passed“, ale kontroluje jen počet stran, počet obrázků, Unicode superscripts v textu, přítomnost „Zdroje“, přetečení bloků, minimální počet slov na straně, slovní cíl ±5 % a badge ±15 %. Nezachytí:

- surový markdown (`| operace | …`) vytištěný na stránce,
- obsahovou pravdivost (UDNF `¬x2`, hloubky listů, min/max v řetězu),
- obrázky, které odporují textu (1b-1, 3a-3, 3b-1),
- odpovědi pod otázkami a prázdné strany (2a s. 5, 3b s. 6),
- chybějící čtvrtou badge a patičku,
- chybějící odkazy „viz obr. N“ v textu.

Doporučuji do gate přidat aspoň: (a) odmítnout řádek začínající `|` uvnitř odstavce, (b) varovat, když poslední blok strany končí nad y = 500 pt a strana není poslední, (c) varovat, když jsou „Odpovědi“ na stejné straně jako „Rychlokvíz“, (d) varovat, když se v textu nevyskytuje „obr.“ ani jednou, (e) u frontmatteru vyžadovat `promise`, `source`, `replaces`.

## Verdikt

**Revize, ne k vydání.** Obsah je blízko: většina výkladu je správná, kvízy mají správné odpovědi a 2b je hotový. Ale tři blokující vady (3a učí špatnou UDNF; 3b má v PDF surový markdown; 3b udává špatné hloubky listů) a k nim rozbitý layout (prázdné strany, rozpůlené kvízy, badge s prázdnou buňkou) znamenají, že tohle se studentovi před zkouškou dát nedá. Po opravách 1–18 a doplnění chybějících kontrol v gate to vidím na 4/5.
