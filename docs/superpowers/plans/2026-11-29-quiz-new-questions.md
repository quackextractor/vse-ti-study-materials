# New questions: 32 items for the 132-question bank

All questions use exact topic strings from `app/questions.json`. Choice questions put the correct option first; the app shuffles it. Multi questions use `c` indexes into `o`; write questions use `a` accepted variants. Difficulty: 7 easy / 13 medium / 12 hard. Types: 17 choice / 7 multi / 8 write.

Source mapping: new items follow the same course blocks as the existing bank: FrED (Frame/Explore/Decide) – lecture on the FrED method; Kognitivní zkreslení – bias and information work; Analýza problému – CIDNI, 5 Whys, Ishikawa; Sebepoznání – SMART, SWOT, SLEPT; Problémy – typology and Cynefin; Komunikace – team communication; Prezentace – rhetoric and delivery; Práce s neúspěchem – failure cases; AI nástroje – responsible AI use. Each explanation names the rule or term that the item tests.

| # | topic | type | d |
|---|---|---|---|
| N01 | FrED – Frame | multi | 1 |
| N02 | FrED – Frame | choice | 3 |
| N03 | FrED – Frame | write | 3 |
| N04 | Kognitivní zkreslení a práce s informacemi | write | 1 |
| N05 | Kognitivní zkreslení a práce s informacemi | choice | 2 |
| N06 | Kognitivní zkreslení a práce s informacemi | multi | 3 |
| N07 | Kognitivní zkreslení a práce s informacemi | choice | 3 |
| N08 | Analýza problému | choice | 1 |
| N09 | Analýza problému | write | 2 |
| N10 | Analýza problému | choice | 3 |
| N11 | FrED – Explore | multi | 2 |
| N12 | FrED – Explore | choice | 2 |
| N13 | FrED – Explore | write | 2 |
| N14 | Sebepoznání a osobní rozvoj | choice | 2 |
| N15 | Sebepoznání a osobní rozvoj | choice | 2 |
| N16 | Sebepoznání a osobní rozvoj | multi | 3 |
| N17 | Problémy a jejich typologie | choice | 1 |
| N18 | Problémy a jejich typologie | choice | 3 |
| N19 | Problémy a jejich typologie | write | 2 |
| N20 | Komunikace a týmová spolupráce | multi | 2 |
| N21 | Komunikace a týmová spolupráce | choice | 2 |
| N22 | Komunikace a týmová spolupráce | choice | 3 |
| N23 | FrED – Decide a rizika | write | 1 |
| N24 | FrED – Decide a rizika | choice | 2 |
| N25 | FrED – Decide a rizika | multi | 3 |
| N26 | Prezentace a rétorika | choice | 1 |
| N27 | Prezentace a rétorika | write | 2 |
| N28 | Prezentace a rétorika | choice | 3 |
| N29 | Práce s neúspěchem | write | 2 |
| N30 | Práce s neúspěchem | choice | 3 |
| N31 | AI nástroje | choice | 3 |
| N32 | AI nástroje | multi | 1 |

## JSON

```json
[
  {
    "type": "multi",
    "t": "FrED – Frame",
    "q": "Které fáze tvoří metodu FrED?",
    "o": [
      "Frame",
      "Explore",
      "Decide",
      "Evaluate",
      "Deliver"
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "FrED = Frame (co je problém), Explore (jak ho řešit), Decide (jak se rozhodnout).",
    "d": 1
  },
  {
    "t": "FrED – Frame",
    "q": "Která formulace je nejlepší quest pro tým, který chce snížit počet reklamací?",
    "o": [
      "Jak bychom mohli snížit počet reklamací o 20 % do konce roku?",
      "Proč máme reklamace?",
      "Máme zrušit reklamační oddělení?",
      "Reklamace jsou dlouhodobý problém."
    ],
    "e": "Dobrý quest začíná „jak“, má přiměřený rozsah a směřuje k řešení; „proč“ patří do diagnostiky a otázka ano/ne zužuje alternativy.",
    "d": 3
  },
  {
    "type": "write",
    "t": "FrED – Frame",
    "q": "Jak se v Chevallierově modelu frame jmenuje trojice hrdina, poklad a drak? Napište anglické názvy.",
    "a": [
      "Hero – Treasure – Dragon",
      "Hero-Treasure-Dragon",
      "hero treasure dragon",
      "Hero–Treasure–Dragon"
    ],
    "e": "Frame stojí na hrdinovi (řešiteli), pokladu (cíli) a drakovi (překážce); quest je otázka, která je spojuje.",
    "d": 3
  },
  {
    "type": "write",
    "t": "Kognitivní zkreslení a práce s informacemi",
    "q": "Jak se jmenuje zkreslení, kdy první informace nastaví rámec a ovlivní následný odhad?",
    "a": [
      "ukotvení",
      "anchoring",
      "efekt ukotvení",
      "anchor"
    ],
    "e": "Ukotvení (anchoring) popsal Kahneman s Tverskym: první číslo, i náhodné, posune další odhady.",
    "d": 1
  },
  {
    "t": "Kognitivní zkreslení a práce s informacemi",
    "q": "Po zprávě o jedné letecké nehodě se člověk začne bát létat, i když je létání statisticky bezpečné. Na který instinkt z knihy Factfulness spoléhá?",
    "o": [
      "Instinkt strachu – riziko bez kontextu a statistiky",
      "Instinkt mezery – dělení světa na dvě skupiny",
      "Instinkt přímky – očekávání stálého trendu",
      "Instinkt velikosti – osamocené číslo bez srovnání"
    ],
    "e": "Rosling doporučuje porovnat riziko s jinými riziky a podívat se na data, ne na jeden výrazný případ.",
    "d": 2
  },
  {
    "type": "multi",
    "t": "Kognitivní zkreslení a práce s informacemi",
    "q": "Která tvrzení o Systému 1 a Systému 2 jsou správná?",
    "o": [
      "Systém 1 je rychlý, automatický a náchylný ke zkreslením.",
      "Systém 2 je pomalý, analytický a energeticky náročný.",
      "Systém 2 se zapojuje při vědomém porovnávání variant.",
      "Systém 1 je vždy přesnější než Systém 2.",
      "Systém 2 nelze trénovat ani rozvíjet."
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "Systém 1 šetří energii a často stačí; Systém 2 je přesnější, ale drahý, proto ho nelze používat neustále.",
    "d": 3
  },
  {
    "t": "Kognitivní zkreslení a práce s informacemi",
    "q": "Kolega věří, že nový nástroj selže, a čte jen články o selháních podobných nástrojů. Co mu nejlépe pomůže zkreslení čelit?",
    "o": [
      "Aktivně hledat kvalitní důkazy proti svému přesvědčení",
      "Přečíst více článků, které jeho přesvědčení potvrzují",
      "Rozhodnout se rychle, dokud má jasno",
      "Zeptat se pouze lidí, kteří s ním souhlasí"
    ],
    "e": "Potvrzovací zkreslení se léčí hledáním vyvracejících důkazů a názorem člověka, který nesouhlasí.",
    "d": 3
  },
  {
    "t": "Analýza problému",
    "q": "Kolik kategorií příčin má metoda 5M používaná ve Fishbone diagramu?",
    "o": [
      "5",
      "4",
      "6",
      "3"
    ],
    "e": "5M = Man, Machine, Material, Method, Measurement; ve službách se používá 4S.",
    "d": 1
  },
  {
    "type": "write",
    "t": "Analýza problému",
    "q": "Jak se jmenuje technika, která opakovaným ptáním „proč“ hledá kořenovou příčinu?",
    "a": [
      "5 Whys",
      "5 why",
      "pět proč",
      "5x proč",
      "5 × proč"
    ],
    "e": "U 5 Whys nejde o přesný počet; ptáme se tak dlouho, dokud nenajdeme příčinu, se kterou lze něco udělat.",
    "d": 2
  },
  {
    "t": "Analýza problému",
    "q": "Tým řeší pozdní dodávky a navrhne „pospíšit dopravu“. Proč je to slabé řešení?",
    "o": [
      "Řeší symptom, ne kořenovou příčinu zpoždění",
      "Je příliš levné na to, aby fungovalo",
      "Vyžaduje příliš mnoho zaměstnanců",
      "Nevychází z brainstormingu"
    ],
    "e": "Zrychlení dopravy může maskovat příčinu (např. pozdní objednávky); bez analýzy se problém vrátí.",
    "d": 3
  },
  {
    "type": "multi",
    "t": "FrED – Explore",
    "q": "Která pravidla patří k brainstormingu?",
    "o": [
      "Během generování nápady nekritizovat.",
      "Usilovat o co největší počet nápadů.",
      "Navazovat na nápady ostatních a kombinovat je.",
      "Každý nápad hned hodnotit, aby se neplýtvalo časem.",
      "Nápady smí předkládat jen vedoucí týmu."
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "Brainstorming odděluje divergenci (mnoho nápadů bez soudu) od konvergence (hodnocení a výběr).",
    "d": 2
  },
  {
    "t": "FrED – Explore",
    "q": "Která otázka je správně formulovaná jako „How Might We“?",
    "o": [
      "Jak bychom mohli studentům pomoci najít studijní materiály rychleji?",
      "Proč studenti neradi používají knihovnu?",
      "Měli bychom zrušit tištěné materiály?",
      "Studenti knihovnu nevyužívají."
    ],
    "e": "HMW je otevřená, optimistická otázka začínající „jak bychom mohli“ a míří na řešení.",
    "d": 2
  },
  {
    "type": "write",
    "t": "FrED – Explore",
    "q": "Jak se nazývá stromová mapa řešení, jejímž kořenem je quest a větve odpovídají na otázku „jak?“",
    "a": [
      "how map",
      "how-map",
      "mapa jak",
      "how mapa",
      "howmap"
    ],
    "e": "How map strukturuje prostor řešení; větve by měly být MECE a pokrývat různé cesty k cíli.",
    "d": 2
  },
  {
    "t": "Sebepoznání a osobní rozvoj",
    "q": "Co znamená písmeno A v anglické zkratce SMART?",
    "o": [
      "Achievable (dosažitelný)",
      "Aktuální",
      "Automatický",
      "Ambiciózní"
    ],
    "e": "SMART = Specific, Measurable, Achievable, Relevant, Time-bound; A připomíná, že cíl má být dosažitelný.",
    "d": 2
  },
  {
    "t": "Sebepoznání a osobní rozvoj",
    "q": "Která položka patří do vnějších faktorů SWOT analýzy?",
    "o": [
      "Konkurence otevřela poblíž novou pobočku",
      "Student umí dobře anglicky",
      "Student má slabou matematiku",
      "Student je motivovaný dokončit školu"
    ],
    "e": "Vnější faktory jsou příležitosti a hrozby z okolí; silné a slabé stránky popisují tebe.",
    "d": 2
  },
  {
    "type": "multi",
    "t": "Sebepoznání a osobní rozvoj",
    "q": "Která přiřazení strategií SWOT jsou správná?",
    "o": [
      "S-O: silnou stránku využiji pro příležitost.",
      "W-O: slabinu odstraním pomocí příležitosti.",
      "S-T: silnou stránku použiji proti hrozbě.",
      "W-T: silnou stránku rozvinu pro příležitost.",
      "S-O: hrozbu odstraním bez práce se slabinou."
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "S-O využívá silné stránky, W-O odstraňuje slabiny, S-T čelí hrozbám silnou stránkou, W-T omezuje hrozby ohrožující slabiny.",
    "d": 3
  },
  {
    "t": "Problémy a jejich typologie",
    "q": "Co znamená písmeno N ve zkratce CIDNI?",
    "o": [
      "Non-Immediate (není okamžitý)",
      "New (nový)",
      "Narrow (úzký)",
      "Necessary (nutný)"
    ],
    "e": "CIDNI = Complex, Ill-Defined, Non-Immediate but Important; N znamená Non-Immediate, tedy problém nevyžaduje okamžité řešení.",
    "d": 1
  },
  {
    "t": "Problémy a jejich typologie",
    "q": "Tým vstupuje na nový trh, nemá historická data a příčiny ani následky nejsou jasné. Jak má podle Cynefinu postupovat?",
    "o": [
      "Experimentovat, sledovat výsledky a učit se z nich (probe–sense–respond)",
      "Postupovat podle známého návodu",
      "Nejprve situaci stabilizovat a pak analyzovat",
      "Pozvat odborníka, který má hotový postup"
    ],
    "e": "Komplexní problém se neřeší návodem ani expertízou; bezpečný experiment vytvoří data, ze kterých vznikne vzorec.",
    "d": 3
  },
  {
    "type": "write",
    "t": "Problémy a jejich typologie",
    "q": "Jak se nazývá princip, že kategorie musí být vzájemně se vylučující a společně vyčerpávající?",
    "a": [
      "MECE",
      "Mutually Exclusive, Collectively Exhaustive"
    ],
    "e": "MECE zajišťuje, že se kategorie nepřekrývají a žádná položka nechybí; porušení vede k dvojímu počítání nebo mezerám.",
    "d": 2
  },
  {
    "type": "multi",
    "t": "Komunikace a týmová spolupráce",
    "q": "Kolega nesplnil dohodu. Které tři příčiny je třeba nejprve prověřit?",
    "o": [
      "Neví nebo neumí, co má udělat.",
      "Nemůže – chybí mu podmínky, čas nebo nástroje.",
      "Nechce – má jiné cíle nebo není motivovaný.",
      "Je líný a nespolehlivý.",
      "Nemá pro práci talent."
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "Nejprve zjišťuj neví/neumí, nemůže, nechce; nálepky typu „líný“ komunikaci i řešení blokují.",
    "d": 2
  },
  {
    "t": "Komunikace a týmová spolupráce",
    "q": "Která věta je nejlepším příkladem konstruktivní zpětné vazby?",
    "o": [
      "„Včera jsi na poradu přišel o deset minut později a chyběl nám tvůj vstup k rozpočtu.“",
      "„Ty jsi ale nespolehlivý člověk.“",
      "„Vždycky všechno pokazíš.“",
      "„S tebou se nedá spolupracovat.“"
    ],
    "e": "Konstruktivní zpětná vazba popisuje konkrétní chování a jeho dopad, ne osobnost člověka.",
    "d": 2
  },
  {
    "t": "Komunikace a týmová spolupráce",
    "q": "Kolega na dotaz, proč nestihl úkol, říká: „Nemám na to čas, pořád řeším jiné věci.“ Kterou příčinu je třeba prověřit?",
    "o": [
      "Nemůže – chybí mu podmínky nebo kapacita",
      "Neví, co má udělat",
      "Nechce spolupracovat",
      "Je líný"
    ],
    "e": "„Nemám čas“ může znamenat přetížení nebo špatné priority; řešením je kapacita a priority, ne obviňování.",
    "d": 3
  },
  {
    "type": "write",
    "t": "FrED – Decide a rizika",
    "q": "Který vzorec určuje rizikové skóre?",
    "a": [
      "pravděpodobnost × dopad",
      "P × D",
      "P x D",
      "P*D",
      "PxD",
      "pravděpodobnost krát dopad",
      "P×D"
    ],
    "e": "Riziko = pravděpodobnost × dopad; výsledkem je pořadí rizik podle závažnosti.",
    "d": 1
  },
  {
    "t": "FrED – Decide a rizika",
    "q": "Riziko A má pravděpodobnost 3 a dopad 4, riziko B pravděpodobnost 4 a dopad 4, riziko C pravděpodobnost 5 a dopad 2. Které riziko má nejvyšší prioritu?",
    "o": [
      "B (skóre 16)",
      "A (skóre 12)",
      "C (skóre 10)",
      "Všechna stejnou"
    ],
    "e": "A = 12, B = 16, C = 10; nejvyšší skóre má B.",
    "d": 2
  },
  {
    "type": "multi",
    "t": "FrED – Decide a rizika",
    "q": "Která tvrzení o intuici podle T. Pouchy jsou správná?",
    "o": [
      "Intuice je zkušenost, která dorazí dřív než vysvětlení.",
      "Intuici lze věřit tam, kde měl mozek z čeho se učit.",
      "Bez zkušeností je intuice spíš sebevědomé hádání.",
      "Intuice je vždy spolehlivější než analýza.",
      "Intuice nahrazuje ověřování dat."
    ],
    "c": [
      0,
      1,
      2
    ],
    "e": "Mozek rozpozná známý vzorec; intuice je cenná v oblastech s opakovanou zkušeností, ne jako náhrada dat.",
    "d": 3
  },
  {
    "t": "Prezentace a rétorika",
    "q": "Jaká je doporučená nejmenší velikost písma na prezentaci?",
    "o": [
      "24 bodů",
      "12 bodů",
      "16 bodů",
      "8 bodů"
    ],
    "e": "Radváková doporučuje alespoň 24 bodů, kontrastní barvy a maximálně 10 snímků na 20 minut.",
    "d": 1
  },
  {
    "type": "write",
    "t": "Prezentace a rétorika",
    "q": "Jak se nazývá asi 30sekundová prezentace vlastní hodnoty nebo nápadu?",
    "a": [
      "elevator pitch",
      "elevator speech",
      "výtahová prezentace",
      "výtahový pitch"
    ],
    "e": "Elevator pitch má kostru kompatibilita – hodnota – důkaz – výzva k akci.",
    "d": 2
  },
  {
    "t": "Prezentace a rétorika",
    "q": "Na jednom slidu máš osm odrážek. Co je nejlepší úprava podle zásad prezentace?",
    "o": [
      "Rozdělit obsah do tří klíčových bodů a případně na více slidů",
      "Zmenšit písmo, aby se vše vešlo",
      "Přečíst všech osm odrážek nahlas",
      "Nechat je, protože množství informací je výhoda"
    ],
    "e": "Méně textu a tři klíčové body udrží pozornost; čtení slidů publikum odvádí od řečníka.",
    "d": 3
  },
  {
    "type": "write",
    "t": "Práce s neúspěchem",
    "q": "Jak se nazývá přerámování neúspěchu na informaci a příležitost k učení?",
    "a": [
      "reframing",
      "přerámování",
      "re-framing"
    ],
    "e": "Reframing mění význam neúspěchu: místo důkazu neschopnosti je to signál, co upravit.",
    "d": 2
  },
  {
    "t": "Práce s neúspěchem",
    "q": "Student neuspěl u zkoušky a říká: „Na to nemám.“ Která reakce nejlépe odpovídá růstovému myšlení?",
    "o": [
      "Zjistit, které konkrétní části nerozumí, a naplánovat další pokus",
      "Prohlásit, že na školu nemá buňky",
      "Přestat se učit, aby se neúspěch neopakoval",
      "Srovnávat se s nejlepšími a vzdát to"
    ],
    "e": "Růstové myšlení vidí schopnosti jako rozvíjitelné; konkrétní analýza chyb vede k dalšímu kroku.",
    "d": 3
  },
  {
    "t": "AI nástroje",
    "q": "AI chatbot nabídne konkrétní statistiku i s odkazem na zdroj. Co uděláš před použitím?",
    "o": [
      "Otevřu primární zdroj a ověřím, že číslo i kontext odpovídají",
      "Použiji ji, protože zdroj je uvedený",
      "Zkopíruji ji do prezentace bez další kontroly",
      "Zeptám se stejného chatbota, jestli je to pravda"
    ],
    "e": "Uvedený zdroj může být neexistující nebo nesouviset; ověření v primárním zdroji je nutné.",
    "d": 3
  },
  {
    "type": "multi",
    "t": "AI nástroje",
    "q": "Která využití AI jsou při řešení problému metodou FrED vhodná?",
    "o": [
      "Vygenerovat více variant řešení pro fázi Explore.",
      "Shrnout dlouhý dokument a upozornit na nejasnosti.",
      "Nechat AI rozhodnout místo týmu a rozhodnutí neověřovat.",
      "Použít AI jako kritika návrhu a hledat slabá místa.",
      "Přebírat AI odpovědi bez ověření, protože jsou rychlé."
    ],
    "c": [
      0,
      1,
      3
    ],
    "e": "AI pomáhá s divergentním myšlením, sumarizací a kritikou; rozhodnutí a ověření zůstávají na člověku.",
    "d": 1
  }
]
```
