# Cross-review týmu 109 (CineLumen) – výsledky kontrol a kandidáti na nálezy

|                       |                                                                                                     |
| --------------------- | --------------------------------------------------------------------------------------------------- |
| **Hodnocený projekt** | CineLumen Film Fest – tým 109                                                                       |
| **Hodnotí**           | tým sk101 – Kyrylo Polishchuk, Daniel Šimůnek, Ngoc Tuan Nguyen, David Anderle                      |
| **Zaměření**          | funkčnost webu, použitelnost, přístupnost; doplňkově technika, soulad se specifikací a kvalita kódu |

---

## Shrnutí

Web CineLumen je technicky velmi pečlivý: na všech 274 stránkách nejsou chyby v odkazech, nadpisech, obrázcích ani strukturovaných datech, automatický audit přístupnosti nenašel žádné porušení a všechny tři scénáře ze specifikace jdou projít. Nalezené problémy jsou hlavně v **poctivosti simulovaných funkcí**, v **souladu se specifikací**, ve **validitě HTML** a v několika místech **přístupnosti, která automatické nástroje nevidí**.

| ID  | Kandidát na nález                                                                                                            | Oblast                    | Návrh závažnosti |
| --- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------- | ---------------- |
| N01 | Neplatné HTML na všech 274 stránkách (nestandardní atributy WebMCP)                                                          | technika                  | významný         |
| N02 | Potvrzení nákupu slibuje e-mail se vstupenkami, který nepřijde; simulace platby je skoro neviditelná                         | funkčnost, použitelnost   | významný         |
| N03 | „Stáhnout“ v press kitu nic nestáhne a hlásí „PDF vstupenky se stahuje“                                                      | funkčnost                 | významný         |
| N04 | Chybová hláška e-mailu v nákupu není pro čtečku obrazovky spojená s polem                                                    | přístupnost               | významný         |
| N05 | Funkce slíbené ve specifikaci chybí (trailery, hodnocení, filtry dabing/titulky a pro mládež, mapa s parkovišti a kavárnami) | soulad se specifikací     | významný         |
| N06 | Nákup jednorázové vstupenky má 6 klepnutí a 1 pole místo slíbených „2 kliknutí“                                              | použitelnost              | drobný           |
| N07 | Filtry programu snadno vedou k prázdnému výsledku                                                                            | použitelnost              | drobný           |
| N08 | Na mobilu po otevření filtrů není vidět výsledek filtrování                                                                  | použitelnost              | drobný           |
| N09 | V Mém diáři je 41 % textu menší než 12 px                                                                                    | použitelnost, přístupnost | drobný           |
| N10 | Fokus klávesnice v časové ose zajede pod sloupec sálů                                                                        | přístupnost               | drobný           |
| N11 | Ikonová tlačítka „Přidat do Mého diáře: [film]“ u různých termínů mají stejný název                                          | přístupnost               | drobný           |
| N12 | V přihlašovacím okně CinePass je odkaz „Vyplnit ukázkové údaje“                                                              | použitelnost              | drobný           |
| N13 | Datum a ročník se liší od specifikace (15.–17. 10. 2026, 4. ročník × 16.–20. 9. 2027, 3. ročník)                             | konzistence               | drobný           |
| N14 | Vyhledávání bez JavaScriptu neukáže výsledky (README tvrdí opak)                                                             | funkčnost                 | drobný           |
| N15 | Poškozená data v prohlížeči shodí skript diáře                                                                               | funkčnost                 | drobný           |
| N16 | Export do kalendáře (.ics) neobsahuje definici časového pásma                                                                | funkčnost                 | drobný           |
| N17 | Písma se načítají ze serverů Googlu                                                                                          | soukromí, výkon           | drobný           |
| N18 | Detail filmu opakuje název třikrát za sebou                                                                                  | použitelnost              | drobný           |
| N19 | Dvě reprízy mají stejný titulek stránky; popisy stránek jsou příliš dlouhé                                                   | SEO                       | drobný           |
| N20 | V anglické verzi zůstal český text („laserová projekce“)                                                                     | konzistence               | drobný           |
| N21 | Kód: jeden soubor 1 243 řádků, 43 inline stylů v šablonách, 15 varování ESLint                                               | kvalita kódu              | drobný           |

Kritický nález (který by bránil dokončit klíčový scénář) jsme nenašli.

---

## Provedené kontroly

| Metoda (podle plánu)        | Co jsme dělali                                                                                                | Nástroj                                        | Výsledek                                                                   |
| --------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------------- |
| B1, A2 – průchod scénáři    | Scénáře 1–3 na mobilu (390 px) přesně podle kroků z jejich README, snímek po každém kroku                     | Chrome + Playwright                            | všechny 3 projdou; scénář 2 má 6 klepnutí + 1 pole                         |
| A1 – heuristiky (předběžně) | Snímky 16 obrazovek na mobilu, posouzení podle 10 heuristik                                                   | ruční posouzení snímků                         | kapitola 4                                                                 |
| C1 – audit přístupnosti     | 17 stránek a stavů (diář s kolizí, přihlašovací dialog, …) × mobil a desktop × tmavý a světlý režim = 68 běhů | axe-core 4.10, WCAG 2.0/2.1/2.2 A + AA         | 0 porušení                                                                 |
| C2 – klávesnice             | 6 stránek × 2 šířky × 50 kroků Tab: viditelný fokus, fokus nezakrytý lištou, odkaz „Přeskočit na obsah“       | vlastní skript                                 | N10; dialog vrací fokus správně                                            |
| C8 – formuláře              | Chyba v nákupu, přístupnostní strom pole e-mail                                                               | Playwright                                     | N04                                                                        |
| D1 – validita               | 274 stránek HTML a `style.css`                                                                                | W3C Nu Html Checker 26.11.4                    | HTML: 1 100 chyb (N01); CSS: jen novější vlastnosti, které validátor nezná |
| D2–D4 – technika            | 274 stránek: chyby v konzoli, odkazy a kotvy, nadpisy, `id`, obrázky, JSON-LD, metadata                       | vlastní skript                                 | 0 chyb; N19                                                                |
| D5 – bez JavaScriptu        | 5 stránek                                                                                                     | Playwright                                     | N14                                                                        |
| E1–E3 – kód                 | Struktura, inline styly, ošetření chyb                                                                        | ESLint 9 (doporučená pravidla), vlastní měření | N21, N15                                                                   |
| E5 – vkládání skriptu       | Pokus o vložení skriptu přes adresu na 5 stránkách                                                            | Playwright                                     | odolné                                                                     |
| F1 – filtry                 | 120 náhodných kroků filtrů programu                                                                           | vlastní skript                                 | počty vždy sedí; 57× prázdný výsledek (N07)                                |
| F2 – diář a .ics            | Export ukázkového diáře                                                                                       | vlastní kontrola souboru                       | N16                                                                        |
| F4 – odolnost               | Poškozená data v `localStorage`                                                                               | Playwright                                     | N15                                                                        |
| F6 – parita CZ/EN           | 11 anglických stránek, text rozhraní mimo data                                                                | vlastní skript                                 | N20                                                                        |
| G1 – responzivita           | 12 stránek × 11 šířek 320–1920 px + telefon na šířku                                                          | Playwright                                     | bez vodorovného přetečení                                                  |
| H1 – výkon                  | 8 stránek na zpomaleném telefonu; Lighthouse 12 (2 běhy)                                                      | Chrome, Lighthouse                             | LCP 1,1–2,2 s, CLS ≈ 0; Lighthouse kolísá 42–98 (šum měřicího počítače)    |
| I1, I4 – specifikace        | Každá funkce slíbená cílovým skupinám a ve struktuře webu                                                     | čtení specifikace, hledání na webu             | N05, N06, N13                                                              |
| L1–L3 – SEO                 | Titulky, popisy, `sitemap.xml`, `robots.txt`, `llms.txt`                                                      | vlastní skript                                 | sitemap platná (266 adres, hreflang); N19                                  |
| M1–M2 – soukromí            | Externí požadavky, data v prohlížeči                                                                          | Playwright                                     | N17                                                                        |

---

## Kandidáti na nálezy

Návrh závažnosti: **kritický** – brání dokončit klíčový scénář; **významný** – úlohu výrazně ztěžuje, mate nebo porušuje požadavek zadání; **drobný** – kosmetika nebo malé zdržení. Kód stránky v závorce je místo, kde nález zopakovat.

### N01 – Neplatné HTML na všech stránkách (významný)

- **Kde:** všech 274 stránek, vyhledávací formulář v hlavičce.
- **Jak objeveno:** W3C Nu Html Checker: atributy `toolname`, `tooldescription`, `toolautosubmit` na `<form>` a `toolparamdescription` na `<input>` nejsou v HTML Living Standard povolené (1 100 chyb, na každé stránce 4).
- **Zdůvodnění:** zadání výslovně požaduje validní HTML podle HTML Living Standard. Dokumentace týmu uvádí „html-validate bez chyb“, ale oficiální validátor W3C stránky odmítá. Jde o deklarativní variantu navrhovaného standardu WebMCP.
- **Návrh:** nástroje WebMCP registrovat jen skriptem (imperativní API), nebo atributy odstranit; deklarovaný výsledek validace v dokumentaci opravit.

### N02 – Potvrzení nákupu slibuje e-mail, který nepřijde (významný)

- **Kde:** `potvrzeni.html` po nákupu (scénář 2), `nakup.html` krok 2 a 3.
- **Jak objeveno:** průchod scénářem 2 a kontrola kódu (`app.js` neobsahuje žádné síťové volání – `fetch`, `XMLHttpRequest` ani `sendBeacon`).
- **Zdůvodnění:** po „Zaplatit“ web píše „Zaplaceno. Vstupenky jsou na cestě. Do 30 sekund dorazí na [e-mail] jako PDF.“ E-mail ale nikdy nepřijde a jediná zmínka o simulaci je drobný šedý text pod tlačítkem v souhrnu. Uživatel navíc zvolí „Platební karta“, ale kartu nikde nezadává a platba „projde“. Heuristika 2 (soulad se skutečností) a 1 (viditelnost stavu); u reálného návštěvníka podkopává důvěru.
- **Návrh:** na potvrzení i v kroku platby jasně uvést, že platba a e-mail jsou ukázka; nebo neslibovat e-mail a vstupenky nabídnout jen v Mém diáři.

![Souhrn nákupu: „Platba: Platební karta“ bez zadání karty](review-img/e-souhrn.png) ![Potvrzení slibuje e-mail do 30 sekund](review-img/e-potvrzeni.png)

### N03 – „Stáhnout“ v press kitu nic nestáhne a hlásí špatnou zprávu (významný)

- **Kde:** `kontakt.html`, sekce „Press kit ke stažení“ (tisková zpráva, fotografie a plakáty ZIP 48 MB, logo).
- **Jak objeveno:** klepnutí na „Stáhnout“; kód `data-action="pdf"`.
- **Zdůvodnění:** všechna tři tlačítka ukážou „Simulace: PDF vstupenky se stahuje.“ – hláška mluví o vstupence, ne o tiskové zprávě, a nic se nestáhne. Specifikace slibuje novinářům (cílová skupina 3) „press centrum se stažitelnými materiály v plné kvalitě“. Heuristika 1 a 2.
- **Návrh:** odkazovat na skutečné soubory (tisková zpráva jako PDF z dat, logo jako SVG – oba je možné přidat staticky), nebo aspoň správná hláška.

![Hláška po „Stáhnout“ u ZIP fotografií](review-img/e-press.png)

### N04 – Chybová hláška e-mailu není pro čtečku spojená s polem (významný)

- **Kde:** `nakup.html?id=prog-052&krok=2`, odeslání bez e-mailu.
- **Jak objeveno:** přístupnostní strom prohlížeče po chybě: pole má jen název „E-mail pro zaslání vstupenek“, bez popisu chyby; pole nemá `aria-invalid` ani `aria-describedby`, hláška není živá oblast.
- **Zdůvodnění:** vizuálně je chyba jasná (červený text pod polem) a fokus se vrátí do pole, ale uživatel čtečky slyší jen název pole a neví, co je špatně. WCAG 3.3.1 (identifikace chyby) a 4.1.3 (stavové zprávy) z pohledu asistivních technologií. Automatický audit to neodhalí.
- **Návrh:** `aria-invalid="true"` a `aria-describedby="mail-err"` na pole, případně `role="alert"` na hlášku.

![Chyba je vidět, ale čtečka ji nepřečte](review-img/e-mail-chyba.png)

### N05 – Funkce slíbené ve specifikaci chybí (významný)

- **Kde:** celý web proti `project-specification.md`, kap. 3 a 4.
- **Jak objeveno:** porovnání každé slíbené funkce s webem (hledání textu na všech stránkách a v `app.js`).
- **Zdůvodnění:**
  - trailery a hodnocení filmů (cílová skupina 1, detail filmu) – na webu nejsou,
  - filtry „Český dabing / České titulky“ a „Vhodné pro mládež“ (cílová skupina 2) – chybí,
  - mapa s parkovišti, gastro zónami, kavárnami se slevou a akreditačním střediskem (kap. 4, bod 5) – mapa ukazuje jen 4 sály; parkování je jen v textu na Praktických informacích.
    Dokumentace týmu tyto změny proti specifikaci neuvádí (kap. 1.2 popisuje jiné změny).
- **Návrh:** doplnit filtry, které jdou udělat z dat (titulky jsou u filmů uvedené), přidat body na mapu; zbylé položky výslovně odůvodnit v dokumentaci jako změnu proti výstupu 01.

### N06 – Nákup má 6 klepnutí místo slíbených „2 kliknutí“ (drobný)

- **Kde:** scénář 2 od úvodní stránky po potvrzení.
- **Jak objeveno:** průchod scénářem a počítání kroků (metoda KLM): banner → film → „Koupit jednotlivé lístky“ → „Pokračovat“ → e-mail → „Pokračovat k souhrnu“ → „Zaplatit“ (+ volba platby).
- **Zdůvodnění:** specifikace u cílové skupiny 2 slibuje „rychlý nákup jednorázové vstupenky na 2 kliknutí“. Samotný nákup od detailu filmu má 4 obrazovky; počet a e-mail by mohly být na jedné.
- **Návrh:** spojit krok 1 a 2 (počet, e-mail, platba na jedné obrazovce) nebo upravit slib ve specifikaci.

### N07 – Filtry programu snadno vedou k prázdnému výsledku (drobný)

- **Kde:** `program.html`, kombinace dne, sálu, typu a Q&A.
- **Jak objeveno:** 120 náhodných kroků filtrů: v 57 případech 0 výsledků. Počet „X z 60 bloků“ vždy odpovídá výpisu.
- **Zdůvodnění:** volby neukazují, kolik položek by našly, ani nejsou vypnuté, když by nic nenašly. Prázdný stav je dobře vyřešený (text a „Zrušit filtry“), ale uživatel se do něj dostává zbytečně často. Heuristika 5 (prevence chyb).
- **Návrh:** u voleb zobrazit počet výsledků a volby s nulou vypnout.

### N08 – Na mobilu po otevření filtrů není vidět výsledek (drobný)

- **Kde:** `program.html` na 390 px s otevřenými „Dalšími filtry“.
- **Jak objeveno:** snímek obrazovky: celá první obrazovka jsou filtry, počet výsledků i výpis (nebo hláška „Žádný program neodpovídá filtrům“) jsou až pod ní.
- **Zdůvodnění:** uživatel po změně filtru nevidí, co se stalo. Heuristika 1 (viditelnost stavu systému).
- **Návrh:** počet výsledků nad filtry nebo tlačítko „Zobrazit X výsledků“, které panel sbalí.

![Po filtrování je vidět jen panel filtrů](review-img/p-prazdno2.png)

### N09 – V Mém diáři je 41 % textu menší než 12 px (drobný)

- **Kde:** `diar.html` (štítky „Uloženo · bez místa“, sály, časy konce).
- **Jak objeveno:** Lighthouse, audit čitelnosti písma: 41 % textu má 11,5–11,8 px.
- **Zdůvodnění:** diář se podle specifikace používá na telefonu v potemnělém sále; drobné písmo zhoršuje čitelnost. Lighthouse kvůli tomu snižuje i hodnocení stránky.
- **Návrh:** nejmenší písmo 12–13 px.

![Můj diář s varováním o přesunu](review-img/p-diar.png)

### N10 – Fokus klávesnice v časové ose zajede pod sloupec sálů (drobný)

- **Kde:** `program.html?view=grid&den=2026-10-16`, desktop 1366 px, procházení bloků klávesou Tab.
- **Jak objeveno:** průchod klávesnicí: blok „Hlasy z Valparaísa“ (13:30) dostane fokus, ale osa se neposune, takže blok zůstane skoro celý pod lepivým sloupcem s názvy sálů.
- **Zdůvodnění:** WCAG 2.4.11 (AA) je splněné jen těsně (je vidět kousek rámečku), 2.4.12 (AAA) splněné není; uživatel klávesnice nepřečte, na čem je.
- **Návrh:** při fokusu posunout osu tak, aby byl blok celý vidět (`scroll-padding-inline-start` o šířku sloupce sálů nebo `scrollIntoView`).

![Fokus na bloku 13:30 schovaný pod sloupcem sálů](review-img/focus-timeline.png)

### N11 – Stejné názvy ikonových tlačítek u různých termínů (drobný)

- **Kde:** detail filmu s reprízou, např. `udalost/monzunove-echo-019.html` – „Další termíny“.
- **Jak objeveno:** kód stránky: ikonové tlačítko u reprízy má název „Přidat do Mého diáře: Monzunové echo“ bez data a času.
- **Zdůvodnění:** uživatel čtečky nerozliší, který termín ukládá (WCAG 2.4.6 popisky). Při našem průchodu jsme omylem uložili reprízu místo hlavní projekce.
- **Návrh:** do názvu přidat den a čas („… So 17. 10. 20:45“).

### N12 – Odkaz „Vyplnit ukázkové údaje“ v přihlášení (drobný)

- **Kde:** přihlašovací okno CinePass (scénář 1).
- **Jak objeveno:** průchod scénářem 1.
- **Zdůvodnění:** pomůcka pro testování je součástí ostrého rozhraní a míchá se s přihlašovacím formulářem; skutečný návštěvník neví, co znamená. Heuristika 8 (minimalistický design) a 2.
- **Návrh:** označit jako ukázku („Vyzkoušet s ukázkovým CinePassem“) nebo oddělit od formuláře.

![Přihlášení CinePass s odkazem na ukázkové údaje](review-img/S1-07.png)

### N13 – Datum a ročník se liší od specifikace (drobný)

- **Kde:** úvod, patička, všechny stránky × `project-specification.md`.
- **Jak objeveno:** porovnání se specifikací.
- **Zdůvodnění:** specifikace: 16.–20. 9. 2027, 3. ročník; web: 15.–17. 10. 2026, 4. ročník. Tým změnu zdůvodňuje v dokumentaci, ale hodnotitel, který dostane jen web a specifikaci, vidí rozpor.
- **Návrh:** zapsat změnu i do specifikace (kapitola změn), aby oba dokumenty souhlasily.

### N14 – Vyhledávání bez JavaScriptu neukáže výsledky (drobný)

- **Kde:** `hledat.html?q=noc` s vypnutým JavaScriptem.
- **Jak objeveno:** test bez JavaScriptu: stránka ukáže jen pole a ukázkové dotazy.
- **Zdůvodnění:** README uvádí, že vyhledávání „funguje i bez JS“; formulář se odešle, ale výsledky vykresluje skript. Uživatel nedostane žádné vysvětlení.
- **Návrh:** `<noscript>` s odkazem na program a filmy, opravit tvrzení v README.

### N15 – Poškozená data v prohlížeči shodí skript diáře (drobný)

- **Kde:** `localStorage` klíč `cinelumen-proto-v1` s hodnotou `{"diary":"x"}`.
- **Jak objeveno:** test odolnosti: chyba `S.diary.find is not a function` na úvodu, v diáři a v programu.
- **Zdůvodnění:** po změně formátu dat (nová verze webu) nebo ruční úpravě přestane diář fungovat a uživatel nemá jak se z toho dostat.
- **Návrh:** při načtení ověřit typy (`Array.isArray`) a při chybě začít s prázdným diářem.

### N16 – Export .ics bez definice časového pásma (drobný)

- **Kde:** Můj diář → „Přidat diář do kalendáře (.ics)“.
- **Jak objeveno:** kontrola staženého souboru: `DTSTART;TZID=Europe/Prague` bez bloku `VTIMEZONE`, 2 řádky delší než 75 bajtů.
- **Zdůvodnění:** RFC 5545 blok `VTIMEZONE` vyžaduje; běžné kalendáře si poradí, přísnější mohou čas posunout.
- **Návrh:** přidat `VTIMEZONE` pro Europe/Prague nebo časy v UTC, dlouhé řádky zalomit.

### N17 – Písma ze serverů Googlu (drobný)

- **Kde:** všech 274 stránek (`fonts.googleapis.com`, `fonts.gstatic.com`).
- **Jak objeveno:** záznam síťových požadavků; jedno načtení stránky trvalo 6,7 s kvůli čekání na písma, Lighthouse jednou naměřil posun rozložení CLS 0,154 na programu (při dalším běhu 0,003).
- **Zdůvodnění:** při každém zobrazení se IP adresa návštěvníka posílá Googlu (v EU řešeno soudně, LG München I, 3 O 17493/20); web závisí na cizím serveru.
- **Návrh:** písma uložit do složky webu (licence OFL to dovoluje).

### N18 – Detail filmu opakuje název třikrát (drobný)

- **Kde:** např. `udalost/monzunove-echo-019.html`.
- **Jak objeveno:** snímek obrazovky: plakát s názvem, nadpis `h1` a podtitul „Soutěžní projekce: Monzunové echo“ hned pod sebou.
- **Zdůvodnění:** na telefonu zabírá opakování první obrazovku, čas a sál jsou až pod ní. Heuristika 8.
- **Návrh:** podtitul vynechat, pokud jen opakuje název.

![Detail filmu](review-img/p-detail.png)

### N19 – SEO: stejné titulky repríz a dlouhé popisy (drobný)

- **Kde:** `udalost/monzunove-echo-*.html`, `udalost/stiny-nad-mestem-*.html` (stejný titulek „… · CineLumen 2026“ v obou jazycích); popisy stránek mají medián 200 a maximum 530 znaků.
- **Jak objeveno:** kontrola metadat všech stránek.
- **Zdůvodnění:** vyhledávač nerozliší dvě projekce téhož filmu; popisy delší než ~160 znaků se ve výsledcích useknou.
- **Návrh:** do titulku přidat den a čas, popisy zkrátit na 150–160 znaků.

### N20 – Nepřeložený text v anglické verzi (drobný)

- **Kde:** `en/udalost/monzunove-echo-019.html` – „4K DCI laserová projekce, Dolby Atmos 7.1, step-free access“.
- **Jak objeveno:** hledání českých textů v anglické verzi mimo názvy z dat.
- **Návrh:** přeložit technické údaje („laser projection“).

### N21 – Kvalita kódu (drobný, doporučení)

- **Kde:** `web/js/app.js`, `web/css/style.css`.
- **Jak objeveno:** ESLint 9 (doporučená pravidla): 0 chyb, 15 varování – 8 nepoužitých proměnných (např. konstanta `FEST_URL`), 4 funkce se složitostí 16–27, 3 funkce delší než 60 řádků. Jeden soubor má 1 243 řádků; šablony obsahují 43 inline stylů `style="…"`.
- **Zdůvodnění:** kód je jinak čistý (žádné `console.log`, vlastní escapování textu ve všech 30 místech, kde se mění HTML), ale velké funkce stránek a inline styly ztěžují údržbu a obcházejí soubor stylů.
- **Návrh:** rozdělit `app.js` podle stránek, inline styly převést do tříd v CSS.

### K1 – K ověření čtečkou obrazovky

Na stránce Program je atribut `aria-live="polite"` na celé sekci s výpisem. Po každé změně filtru tak čtečka možná přečte celý seznam programu. Ověřit s VoiceOver nebo NVDA; pokud se to potvrdí, je to významný nález (návrh: živá oblast jen na počtu výsledků).

---

## Kognitivní průchod

Kognitivní průchod (Wharton a kol., 1994) hodnotí, jak snadno zvládne úlohu nový uživatel bez návodu. U každého kroku scénáře odpovídáme na čtyři otázky:

| Otázka | Co zjišťuje |
|---|---|
| **Q1** | Chce uživatel v tomto kroku udělat právě to, co web vyžaduje? Odpovídá krok jeho cíli? |
| **Q2** | Všimne si, že potřebný ovládací prvek existuje (je vidět a je na očekávaném místě)? |
| **Q3** | Pozná, že tento ovládací prvek vede k jeho cíli (srozumitelný popisek, ikona)? |
| **Q4** | Pozná po akci ze zpětné vazby webu, že postupuje správně? |

Odpovědi jsou **ano**, **částečně** nebo **ne**; pomlčka znamená krok, ve kterém uživatel nic nevolí (jen vidí výsledek). Každé „částečně“ nebo „ne“ je kandidát na nález a je u něj uveden v kapitole Kandidáti na nálezy.

**Scénář 1 – film s debatou a rezervace na CinePass (mobil)**

| Krok                                                       | Q1  | Q2       | Q3  | Q4       |
| ---------------------------------------------------------- | --- | -------- | --- | -------- |
| Spodní lišta → Program                                     | ano | ano      | ano | ano      |
| Den „Pá 16. 10.“                                           | ano | ano      | ano | částečně |
| Další filtry → „Pouze s debatou tvůrců (Q&A)“              | ano | částečně | ano | ne       |
| Detail „Ztraceni v čase“ → „Rezervovat na CinePass“        | ano | ano      | ano | ano      |
| Přihlášení CinePass                                        | ano | ano      | ano | ano      |
| Potvrzení s QR a upozorněním „Potvrďte příchodem do 20:35“ | –   | –        | –   | ano      |

**Scénář 2 – 2 lístky do letního kina bez registrace**

| Krok                                            | Q1  | Q2                | Q3  | Q4       |
| ----------------------------------------------- | --- | ----------------- | --- | -------- |
| Úvod → banner „Speciální projekce pod hvězdami“ | ano | ano (po posunutí) | ano | ano      |
| Film → „Koupit jednotlivé lístky“               | ano | ano               | ano | ano      |
| Počet 2 ks → „Pokračovat“                       | ano | ano               | ano | ano      |
| E-mail a platba → „Pokračovat k souhrnu“        | ano | ano               | ano | částečně |
| Souhrn → „Zaplatit“                             | ano | ano               | ano | ne       |

---

## 4. Heuristická evaluace – předběžný přehled (Nielsen)

| Heuristika                    | Kandidáti na nálezy | Co funguje dobře                                                       |
| ----------------------------- | ------------------- | ---------------------------------------------------------------------- |
| 1 Viditelnost stavu systému   | N03, N08            | počet v hlavičce a na liště, stav obsazenosti u projekcí, kroky nákupu |
| 2 Soulad se skutečností       | N02, N03, N12       | srozumitelné české texty, časy a sály                                  |
| 3 Kontrola a svoboda          | –                   | „Zrušit filtry“, Escape zavře dialog, zpět v nákupu                    |
| 4 Konzistence a standardy     | N01, N13, N20       | jednotné komponenty, spodní lišta podle specifikace                    |
| 5 Prevence chyb               | N07                 | varování o kolizi a nestihnutelném přesunu, nabídka reprízy            |
| 6 Rozpoznání místo vybavování | N11                 | uložené položky zvýrazněné v celém webu                                |
| 7 Flexibilita a efektivita    | N06                 | stav filtrů v adrese, export do kalendáře                              |
| 8 Estetika a minimalismus     | N12, N18            | výrazná vlastní vizuální identita                                      |
| 9 Pomoc při chybách           | N04, N14            | dobrá stránka 404 a prázdné výsledky hledání s dalším krokem           |
| 10 Nápověda a dokumentace     | –                   | FAQ s hledáním na Praktických informacích                              |

---

## 5. Co funguje dobře

- **Technika:** 274 stránek bez chyby v odkazech, kotvách, nadpisech, `id`, obrázcích a JSON-LD; `sitemap.xml` s 266 adresami a jazykovými verzemi.
- **Přístupnost (automaticky):** 0 porušení WCAG 2.2 AA v 68 bězích axe-core (CZ i EN, tmavý i světlý režim, mobil i desktop, dialog, diář s kolizí). Odkaz „Přeskočit na obsah“ na každé stránce, dialogy s fokusem, Escape a návratem fokusu.
- **Funkčnost:** všechny tři scénáře ze specifikace jdou projít; varování „máte jen 15 min, pěšky 18 min“ a nabídka jiného termínu bez kolize jsou výborně vyřešené.
- **Responzivita a výkon:** žádné vodorovné přetečení na šířkách 320–1920 px; LCP 1,1–2,2 s na zpomaleném telefonu.
- **Bezpečnost:** text z adresy se vždy escapuje, pokus o vložení skriptu na 5 stránkách nevyšel.

![Kolize v diáři s nabídkou jiného termínu](review-img/S3b-dialog.png) ![Varování o přesunu s trasou na mapě](review-img/S3-03.png)

---

## 6. Použití AI a limity

- AI připravila skripty kontrol, spustila je a navrhla kandidáty na nálezy; nálezy jsou formulované tak, aby je šlo zopakovat.
- Validátor W3C, axe-core, Lighthouse a ESLint jsou nezávislé nástroje; jejich výsledky AI jen převzala.
- AI neviděla web na skutečném telefonu ani v Safari a nemá čtečku obrazovky. Výkon měřený Lighthousem na tomto počítači kolísal (42–98), proto jsme z něj nevyvozovali nález.
