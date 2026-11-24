# Použití AI – iterace 4: verze připravená k hodnocení

| | |
|---|---|
| **Období** | 8. 11. 2026, kontrola před předáním 24. 11. 2026 |
| **Výstupy iterace** | `web/` (funkce F7 a opravy chyb), `progress-04.md`, `project-specification.md` 1.3, `data.json` 1.1.3, nástroje `tools/check_html.py` a `tools/test_performance.js`, rozšířené `tools/test_web.js` a `tools/test_accessibility.js`, volba `review` v `tools/package_submission.py` |
| **Odevzdání** | cvičení 5 |

Tento soubor popisuje jen to, co udělala a strojově zkontrolovala AI. Co udělal a zkontroloval tým, zapisuje tým.

## 1. Použité nástroje

| Nástroj | Verze / model | K čemu |
|---|---|---|
| AI asistent v editoru VS Code | Claude Opus 5.5 | rezervace, opravy chyb, kontrolní skripty, dokumenty, prezentace |
| Python | 3.9 (jen standardní knihovna) | generování stránek, strukturní kontrola HTML, kontrola dat, místní server pro měření rychlosti |
| Google Chrome + playwright-core | 1.48.2 (jen pro test) | test webu, přístupnosti a rychlosti, snímky obrazovky |
| axe-core | 4.10.2 (jen pro test) | automatický audit přístupnosti |
| Microsoft PowerPoint | pro macOS | export prezentace do PDF kvůli kontrole |

## 2. K čemu byla AI použita

| Oblast | Co AI vytvořila |
|---|---|
| Rezervace místa (F7) | karta s formulářem na 10 stránkách workshopů, ukládání v prohlížeči, potvrzení, zobrazení v Mém programu, zrušení s „Vrátit“, uzavření 10 minut před začátkem |
| Opravy chyb | globální pravidlo pro atribut `hidden`, „Odebrat vše“ s „Vrátit“ místo dialogu, odolnost proti poškozeným datům v prohlížeči, den u položky na další den, text po skončení programu scény |
| Sémantika a strukturovaná data | `<aside>` pro souběžný program, celý název festivalu v zápatí, místo konání položky jako scéna v areálu |
| Kontroly | strukturní kontrola HTML, měření LCP a CLS na zpomaleném telefonu, test šířek 320–1920 px, test shody JSON-LD s textem stránky, testy rezervace a odolnosti |
| Balení | archiv `dist/sk101-pro-review.zip` s `web/` a specifikací pro hodnotící tým |
| Dokumenty | `progress-04.md`, specifikace 1.3, data 1.1.2, plán, prezentace a texty pro mluvčí |

## 3. Rozhodnutí, která AI navrhla

| Rozhodnutí | Zdůvodnění AI | Stav |
|---|---|---|
| Doplnit rezervaci místo změny textu na „rezervace na místě“ | Detail workshopu rezervaci na webu sliboval; funkce přidává smysluplnou interaktivitu pro scénář S3 | schválil uživatel |
| Rezervace vždy i v Mém programu; odebrání z Mého programu rezervaci zruší | Jedno místo, kde uživatel vidí svůj plán; obě akce jdou vrátit | – |
| Nejvýše 4 místa na jedno jméno | Pokryje rodinu nebo malou skupinu, a přitom jeden člověk nezabere velkou část kapacity 24–40 míst | – |
| Věta „Jedna rezervace platí pro dvojici“ nahrazena větou „Rezervujte místo pro dítě i pro doprovod.“ | Rezervace se počítá na osoby u všech workshopů; jinak by byl text v rozporu s formulářem | – |
| Vlastní strukturní kontrola HTML a měření rychlosti v Chrome | Stažení validátoru W3C ani instalace html-validate nebyly v prostředí AI povolené; Lighthouse by potřeboval stejnou instalaci z npm, proto se rychlost měří přímo v Chrome | – |

## 4. Jak byl výstup ověřen

| Kontrola | Postup | Výsledek |
|---|---|---|
| Web | `tools/test_web.js`: 157 stránek, shoda JSON-LD s textem, 11 šířek, 12 stránek × 2 šířky, scénáře S1–S5, F7, odolnost | 194 kontrol, všechny prošly |
| Přístupnost | `tools/test_accessibility.js`: axe-core WCAG 2.0/2.1/2.2 A a AA (13 stránek a 2 stavy formuláře × 2 šířky), klávesnice, 320 px, omezený pohyb | 52 kontrol, všechny prošly |
| Validita podle W3C | Nu Html Checker 26.11.4 (`vnu`, nainstaloval uživatel přes Homebrew): 157 stránek, `style.css`, 75 SVG | HTML 0 chyb a 0 varování; SVG 0 chyb; CSS 5 chyb, opraveno; ve zmrazeném `prototype/` 1 chyba – stejná, kterou našla i vlastní kontrola |
| Struktura HTML | `python3 tools/check_html.py` | 157 stránek, 0 chyb; na zkušební stránce s 11 úmyslnými chybami nalezeno všech 11 |
| Rychlost | `tools/test_performance.js`, zpomalený telefon | 12 stránek, LCP 0,8–2,2 s, CLS 0 |
| Data | `python3 tools/validate_data.py` | 0 chyb |
| Vzhled | snímky rezervace na telefonu, tabletu (768 px), širokém monitoru (1920 px) a telefonu na šířku | prohlédnuto |

Strojové kontroly neověřují chování se skutečnou čtečkou obrazovky ani použitelnost s lidmi. Strukturní kontrola našla v zmrazené složce `prototype/` jeden prvek `<noscript>` přímo v seznamu; oprava je naplánovaná na závěrečnou iteraci.

## 5. Zjištěné limity a chyby

- **Chyba, kterou AI přehlédla od iterace 3.** Karta „Filtrům neodpovídá žádná položka“ byla pod programem vidět vždy, protože styl karty přebil atribut `hidden`. Předchozí testy prázdný výsledek programu ani účinkujících nezkoušely a nekontrolovaly, co je skryté. Odhaleno až při stejné chybě v novém formuláři; opraveno a doplněn test pro všechny skryté prvky.
- **Rozpor s vlastním textem.** `progress-03.md` uvádí „Vrátit“ místo potvrzovacího dialogu jako uplatněné doporučení, ale „Odebrat vše“ stále používalo dialog. Opraveno.
- **Neověřený údaj v měření.** První verze měření rychlosti hlásila délku nejdelší úlohy 0 ms na všech stránkách; protože správnost údaje nešlo ověřit, byl z měření vyřazen.
- **Příliš přísný test.** Kontrola strukturovaných dat nejdřív hlásila jako chybu odpovědi v sbalených častých dotazech, které na stránce jsou. Opraveno v testu; ostatní rozdíly (celý název festivalu, název místa) opraveny ve webu.
- **Nástroje, které nešlo použít.** Stažení validátoru W3C (vnu.jar) a instalace html-validate z npm nebyly v prostředí AI povolené. Validátor W3C pak nainstaloval uživatel přes Homebrew a AI ho spustila.
- **Chyba z převodu stylů v iteraci 3.** Skript, který odstranil nezvolené varianty vzhledu, nezvládl seznam selektorů uvnitř `:is(…)`: z pěti pravidel varianty „výrazný pohyb“ odstranil jen začátek a zbytek nechal jako neplatné CSS. Porovnání snímků to neodhalilo, protože prohlížeč neplatná pravidla ignoruje. Našel to až validátor W3C; pravidla jsou smazaná.

## 6. Kontrola před předáním (24. 11. 2026)

Na žádost uživatele AI před cross-review prošla web jako hodnotící tým: Nielsenovy heuristiky, průchod scénáři, porovnání se specifikací (kapitoly 4.2 a 4.4), texty všech hlavních stránek, odkazy mimo web a popisy pro vyhledávače.

| Nález | Oprava | Ověření |
|---|---|---|
| Nahlášená chyba filtrů (položky i hláška „nic“ zároveň) | V aktuální verzi nezreprodukováno; příznak odpovídá staré verzi stylů v mezipaměti telefonu. Odkazy na styly a skripty dostaly otisk obsahu (`?v=…`); volby filtrů ukazují počty a volby s nulou jsou vypnuté | 500 náhodných kroků filtrů bez rozporu a bez prázdného výsledku; nové testy |
| Schéma areálu nebylo klikací a nikde na něj nevedly odkazy | Scény ve schématu jsou odkazy; „Kde v areálu“ na stránce scény; „na mapě“ u položky programu; odkaz z dopravy | Polohy odkazů změřeny proti obdélníkům ve schématu; test kotev na všech stránkách |
| Čárky mizely z popisů historie ročníků | Formátuje se jen číslo, ne celý řádek tabulky | Text stránky přečten |
| „z ohledu na noční klid“ | Data 1.1.3: „s ohledem na noční klid“ | Kontrolní skript dat |
| „Můj plán“ × „Můj program“ | Jednotný název „Můj program“; popisky spodní lišty se vejdou na jeden řádek od 320 px | Změřeno na 5 šířkách |
| Mrtvý odkaz na prodej vstupenek, chybějící sociální sítě | Tlačítka se zprávou (rozhodnutí uživatele) | Test s JavaScriptem i bez něj |
| 51 popisů pro vyhledávače delších než 165 znaků | Zkrácení na celé slovo do 158 znaků, u programu den, čas a scéna na začátku | Změřeno na všech stránkách |
| Potvrzení s „Vrátit“ mizelo po 6 s i během čtení | 8 s, pauza při najetí myší nebo fokusu | Test s najetím myší |

**Limity:** AI nemá k dispozici iPhone ani Safari, chování na telefonu ověřuje jen simulací v Chrome. Původní hlášení o filtrech proto nemohla zopakovat přesně v prostředí, kde vzniklo.

