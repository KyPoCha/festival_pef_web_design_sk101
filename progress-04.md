# Progress 04 – verze webu připravená k hodnocení

| | |
|---|---|
| **Tým** | sk101 – Kyrylo Polishchuk, Daniel Šimůnek, Ngoc Tuan Nguyen, David Anderle |
| **Odevzdání** | cvičení 5 |
| **Odevzdávané soubory** | `web/` (spustitelný bez instalace), `project-specification.md` (verze 1.3, data 1.1.3), `progress-04.md`, prezentace (`.odp` a `.pdf`) |
| **Pro hodnotící tým** | `web/` a `project-specification.md` |
| **Jak web spustit** | Otevřít `web/index.html` v prohlížeči (dvojklikem, bez serveru a bez internetu). |

---

## 1. Aktuální stav

Web obsahuje všechny hlavní části ze specifikace a jde v něm projít všech pět scénářů (S1 až S5), z toho tři klíčové.

| Část | Adresa | Stav |
|---|---|---|
| Úvod | `index.html` | hotovo – odpočet, během festivalu „Právě teď a za chvíli“, hlavní hvězdy, témata, dny, vstupenky |
| Program | `program.html` | hotovo – 77 položek po dnech, přepínač dnů a sedm filtrů |
| Detail položky programu | `program/<název>.html` (77×) | hotovo – u 10 workshopů nově rezervace místa |
| Účinkující a jejich detail | `ucinkujici.html`, `ucinkujici/<jméno>.html` (67×) | hotovo |
| Scény a jejich detail | `sceny.html`, `sceny/<název>.html` (5×) | hotovo – klikací schéma areálu, co na scéně právě běží |
| Můj program | `muj-program.html` | hotovo – uložené položky, kolize, rezervace |
| Praktické informace | `prakticke-informace.html` | hotovo – vstupenky, doprava, přístupnost, služby, pravidla, časté dotazy |
| O festivalu | `o-festivalu.html` | hotovo |
| Vyhledávání | pole v záhlaví, `hledani.html?q=…` | hotovo |

**Interaktivní funkce:** filtr programu (F1), Můj program s možností „Vrátit“ (F2), upozornění na časové kolize (F3), vyhledávání bez ohledu na diakritiku (F4), „Právě teď na scénách“ podle času (F5), hledání, filtr a řazení účinkujících (F6) a nově **rezervace místa na workshopu (F7)**.

**Obsah a data:** všech 77 položek programu, 67 účinkujících a 5 scén z `data.json` (verze 1.1.3); každá stránka má vlastní titulek, popis, náhled pro sdílení a strukturovaná data.

## 2. Co se od iterace 3 změnilo

### 2.1 Nová funkce F7 – rezervace místa na workshopu

Detail každého workshopu vyzýval „Místo si rezervujte předem na webu festivalu“, ale web rezervaci neuměl. Hodnotící tým by to oprávněně označil jako nefunkční slib, proto jsme funkci doplnili:

- na detailu workshopu je karta **Rezervace místa** s formulářem: jméno a počet míst (1 až 4),
- prázdné jméno ohlásí chyba přímo u pole (pole je označené jako chybné i pro čtečku obrazovky a dostane fokus),
- po rezervaci se zobrazí potvrzení s časem, do kdy je potřeba přijít, a workshop se sám uloží do Mého programu,
- v Mém programu je u workshopu řádek „Rezervováno: 3 místa na jméno …“,
- rezervaci jde zrušit na detailu workshopu; zrušení i odebrání z Mého programu nabídnou „Vrátit“,
- 10 minut před začátkem se rezervace uzavře.

Kvůli funkci jsme upravili jednu větu v datech (popis rodinné dílny, verze dat 1.1.2) a specifikaci (verze 1.3, kapitoly 2 a 4.5); změny jsou zapsané ve specifikaci v kapitole 8.

### 2.2 Opravené chyby

| Chyba | Jak se projevovala | Jak jsme ji našli |
|---|---|---|
| Karta prázdného výsledku byla vidět vždy | Pod programem i pod seznamem účinkujících stála karta „Filtrům neodpovídá žádná položka“, i když výsledky existovaly | Nová kontrola, že prvky s atributem `hidden` nejsou vidět |
| „Odebrat vše“ otevíral dialog „Opravdu?“ | Nesouhlasilo s ostatními akcemi, které nabízejí „Vrátit“ | Procházení kódu při doplňování rezervace |
| Poškozená data v prohlížeči shodila skript | Filtry, Můj program a uložení přestaly fungovat na všech stránkách | Test s úmyslně poškozenými daty v `localStorage` |
| Na úvodu chyběl den u položky, která je až další den | V sobotu večer ukazoval Terminal „Následuje 10:00 UX výzkum“, což vypadalo jako dnešek | Procházení stavů „Právě teď“ v různých časech |
| Po skončení festivalu byly na stránce Scény prázdné řádky | U každé scény chyběla informace | Stejné procházení časů |
| Pět neplatných pravidel v souboru stylů | Zbytek nezvolené varianty „výrazný pohyb“, který se při převodu stylů v iteraci 3 poškodil; prohlížeč pravidla ignoroval, takže se na vzhledu neprojevil | Validátor W3C (kontrola CSS) |

| Filtry mohly vést k prázdnému výsledku a telefon mohl použít starou verzi stylů | Kombinace jako Sandbox + Koncert nedala žádnou položku; stará verze stylů v mezipaměti telefonu ukazovala kartu „Filtrům neodpovídá žádná položka“ i pod výsledky | Nahlášeno při kontrole na telefonu; v aktuální verzi 500 náhodných kroků filtrů bez rozporu, příčina dohledána v mezipaměti a v nabídce voleb (kapitola 2.4) |
| Z popisu v historii ročníků zmizela čárka („na nábřeží který“) | Generátor stránek nahrazoval každou čárku v řádku tabulky mezerou, místo aby formátoval jen číslo návštěvnosti | Procházení textů stránek před předáním |
| Jazyková chyba „z ohledu na noční klid“ | V pravidlech areálu; opraveno v datech (verze 1.1.3) na „s ohledem na noční klid“ | Procházení textů stránek |
| Spodní lišta říkala „Můj plán“, zbytek webu „Můj program“ | Nesoulad názvů (Nielsenova heuristika konzistence) | Procházení stránek podle heuristik |
| Tlačítko „Koupit vstupenky“ vedlo na neexistující adresu | Prohlížeč ukázal chybovou stránku | Kontrola všech odkazů mimo web |
| V zápatí chyběly sociální sítě, které slibuje specifikace (4.2) | Rozdíl mezi webem a specifikací | Porovnání webu se specifikací |

### 2.3 Drobnější úpravy

- Souběžný program na detailu položky je v elementu `<aside>` (doplňující obsah).
- Zápatí uvádí celý název festivalu; strukturovaná data položek programu uvádějí scénu jako místo konání v areálu Pražské tržnice. Obojí kvůli tomu, aby strukturovaná data odpovídala viditelnému obsahu (kapitola 4).

### 2.4 Úpravy po kontrole před předáním

- **Filtry bez slepých uliček.** U každé volby filtru programu a účinkujících je počet položek, které by ukázala spolu s ostatními filtry („Workshop (10)“); volby s nulou jsou vypnuté, stejně jako dny a „Jen vhodné pro rodiny“. Filtrováním se tak nedá dojít k prázdnému výsledku.
- **Vždy aktuální styly a skript.** Odkazy na `style.css`, `app.js` a `data.js` obsahují otisk obsahu souboru (`style.css?v=…`). Po změně souboru se změní adresa a prohlížeč nepoužije starou kopii z mezipaměti.
- **Klikací schéma areálu.** Na stránce Scény je každá scéna ve schématu odkaz na svou stránku (s viditelným obrysem při najetí a fokusu). Stránka scény má nový oddíl „Kde v areálu“ se zvýrazněnou scénou, detail položky programu odkaz „na mapě“ a Praktické informace odkaz na schéma u dopravy.
- **Odkazy, které zatím nikam nevedou.** „Koupit vstupenky“ a tři sociální sítě v zápatí jsou tlačítka, která ukážou krátkou zprávu: online prodej zatím není spuštěný (vstupenky jsou na místě u pokladny), profily na sociálních sítích zatím nejsou spuštěné. Bez JavaScriptu je zpráva vidět rovnou.
- **Potvrzení s „Vrátit“** zůstává 8 sekund a nezmizí, dokud je na něm myš nebo fokus klávesnice (WCAG 2.2.1).
- **Popisy pro vyhledávače** mají nejvýše 158 znaků; popis položky programu začíná dnem, časem a scénou.
- **Drobnosti:** čísla s mezerou jako oddělovačem tisíců (2 500 osob), role účinkujících na dva řádky místo zkrácení, klávesnice telefonu ukazuje u pole hledání tlačítko „Hledat“.

## 3. Známé nedostatky

- **Test se skutečnou čtečkou obrazovky zatím neproběhl.** Přístupnost je ověřená automatickým auditem a průchodem klávesnicí.
- **Rezervace a Můj program jsou uložené jen v prohlížeči.** Web nemá server, takže rezervace neubírá volná místa ostatním a po smazání dat prohlížeče se ztratí.
- **Bez JavaScriptu** je vidět celý obsah, ale filtry, vyhledávání, Můj program a rezervace nefungují. Filtry se bez JavaScriptu nezobrazí, ostatní tři části to na stránce oznámí.
- **Nákup vstupenek a sociální sítě** zatím jen oznámí, že online prodej a profily festivalu nejsou spuštěné.
- **Ilustrace účinkujících** jsou abstraktní monogramy, ne portréty.
- **Potvrzení s „Vrátit“** zmizí po 8 sekundách (ne dřív, než z něj uživatel odejde myší nebo fokusem); potom lze položku jen znovu přidat.
- **Program je nejpomalejší stránka:** na zpomaleném telefonu se hlavní obsah vykreslí za 2,2 s (hranice „dobrý“ je 2,5 s). Každá stránka načítá celou datovou základnu (100 kB), kterou potřebují Můj program, vyhledávání a „Právě teď“.
- **Strukturovaná data** jsme ověřili jako platná a shodná s textem stránky, ne nástroji vyhledávačů.

## 4. Co jsme testovali a jak

**Strojově (provedla AI):**

| Kontrola | Postup | Výsledek |
|---|---|---|
| Všech 157 stránek | Testovací skript: existují všechny místní odkazy a obrázky, každý odkaz na kotvu (`#…`) vede na existující `id`, každá stránka má popis, kanonickou adresu, Open Graph, viewport a jazyk, titulky jsou jedinečné | prošlo |
| Strukturovaná data odpovídají stránce | Na všech 157 stránkách se všechny názvy, popisy, časy, e-maily, adresy, kapacity a odpovědi z JSON-LD musí najít v textu stránky (bez JavaScriptu) | prošlo po úpravách z kapitoly 2.3; test předtím našel rozdíl na 80 stránkách |
| Validita HTML, CSS a SVG | Validátor W3C (Nu Html Checker 26.11.4, spuštěný na počítači) na všech 157 stránkách, souboru stylů a 75 obrázcích SVG | HTML 0 chyb a 0 varování; SVG 0 chyb; CSS 5 chyb opraveno (kapitola 2.2), teď 0; znovu ověřeno po úpravách z kapitoly 2.4 |
| Struktura HTML | Vlastní skript kontroluje neuzavřené a špatně vnořené značky, potomky seznamů a tabulek, interaktivní prvky v odkazech a tlačítkách, zdvojené atributy a `id`, odkazy na neexistující `id`, obrázky bez `alt` a pole bez popisku. Skript jsme ověřili na stránce s 11 úmyslnými chybami; našel všechny. | 157 stránek, 0 chyb |
| Responzivita | 12 stránek na 10 šířkách od 320 do 1920 px a na telefonu otočeném na šířku (844 × 390 px); snímky tabletu, širokého monitoru a telefonu na šířku prohlédnuty | žádné vodorovné přetečení |
| Hlavní stránky na mobilu a desktopu | 12 stránek × 2 šířky: chyby v konzoli, jedinečná `id`, jeden `h1`, nadpisy bez přeskoku, načtení obrázků, skryté prvky nejsou vidět | bez chyb |
| Scénáře S1 až S5 | Test prochází scénáře klikáním včetně filtrů, uložení, kolizí, „Vrátit“, zpětného odkazu s filtry, simulovaného času a hledání bez diakritiky | prošlo |
| Filtry | 500 náhodných kroků filtrů programu a účinkujících (volby, dny, rodiny, detail a zpět, znovunačtení): počet, karty a karta prázdného výsledku vždy souhlasí; volbami se nedá dojít k prázdnému výsledku; počty u voleb | prošlo |
| Schéma areálu a odkazy | 5 odkazů ve schématu, zvýraznění scény, odkaz „na mapě“, tlačítka vstupenek a sociálních sítí | prošlo |
| Prázdný výsledek | Filtr programu a účinkujících bez výsledku ukáže kartu s radou; jinak karta není vidět | prošlo |
| Rezervace (F7) | Prázdné jméno, platná rezervace, zobrazení v Mém programu, odebrání a „Vrátit“, „Odebrat vše“ a „Vrátit“, zrušení rezervace, uzavření 10 minut před začátkem | prošlo |
| Odolnost | Úmyslně poškozená data v prohlížeči; stavy „Právě teď“ před festivalem, v noci, během programu a po festivalu | prošlo po opravách z kapitoly 2.2 |
| Přístupnost – automatický audit | axe-core podle WCAG 2.0, 2.1 a 2.2 na úrovni A a AA: 13 stránek na mobilu i desktopu, u workshopu i stav s chybou ve formuláři a po rezervaci | bez porušení |
| Přístupnost – klávesnice, zvětšení, pohyb | Průchod tabulátorem (viditelný a nezakrytý fokus), šířka 320 px, vypnuté animace | prošlo |
| Rychlost | Chrome se zpomaleným telefonem (procesor 4× pomalejší, síť 1,6 Mb/s se zpožděním 150 ms), 12 stránek: LCP a CLS podle hranic web.dev | LCP 0,9–2,2 s, CLS 0 na všech; 224–366 kB na stránku |
| Data | Kontrolní skript dat včetně shody `web/js/data.js` s `data.json` | 0 chyb |

Test webu má 194 kontrol, test přístupnosti 52 kontrol; všechny prošly.

## 5. Použití AI a ověření výstupů

| K čemu | Nástroj | Jak ověřeno |
|---|---|---|
| Rezervace místa (F7): formulář, ukládání, zobrazení v Mém programu, zrušení s „Vrátit“ | Claude Opus | Test funkce (kapitola 4), audit přístupnosti stavů formuláře, prohlédnuté snímky na telefonu |
| Hledání chyb a jejich opravy | Claude Opus | Každá chyba má test, který na ní selhal a po opravě prošel |
| Skripty pro kontrolu struktury HTML a rychlosti | Claude Opus | Kontrola struktury ověřená na 11 úmyslných chybách; u měření rychlosti jsme vyřadili údaj, jehož správnost jsme nedokázali ověřit (délka nejdelší úlohy hlavního vlákna) |
| Kontrola strukturovaných dat proti obsahu stránky | Claude Opus | Test na všech stránkách; nalezené rozdíly opraveny ve webu, ne v testu, kromě obsahu sbalených častých dotazů, který na stránce je |
| Kontrola webu před předáním (heuristiky, porovnání se specifikací, texty, odkazy) a opravy z kapitoly 2.4 | Claude Opus | Každá oprava má test; validátor W3C, audit přístupnosti a měření rychlosti zopakovány |
| Úprava specifikace, dat a dokumentů | Claude Opus | Kontrolní skript dat, přečteno týmem |

**Chyby, které AI udělala a test odhalil:** v nové rezervaci zůstával formulář vidět i po odeslání, protože styl formuláře přebil atribut `hidden` – stejná příčina jako u karty prázdného výsledku, kterou AI zanesla do webu v iteraci 3 a tehdy nepoznala. První verze kontroly strukturovaných dat brala za chybu obsah sbalených častých dotazů; opraveno v testu, protože text na stránce je. Validátor W3C odhalil pět neplatných pravidel CSS, která AI vytvořila v iteraci 3 při odstraňování nezvolených variant vzhledu; porovnání snímků je neodhalilo, protože je prohlížeč ignoroval. Generátor stránek z iterace 3 mazal čárky v popisech historie ročníků; odhaleno až čtením textů stránek, protože žádný test obsah textů neporovnával.
