# Cross-review týmu 109 (CineLumen) – co všechno můžeme otestovat

| | |
|---|---|
| **Hodnocený projekt** | CineLumen Film Fest – tým 109 (složka `Downloads/109`) |
| **Hodnotí** | tým sk101 – Kyrylo Polishchuk, Daniel Šimůnek, Ngoc Tuan Nguyen, David Anderle |
| **Výstup** | `review.md` (metodika a seznam nálezů) a prezentace na cvičení 6 (max. 5 minut) |
| **Stav dokumentu** | návrh metod k výběru, 30. 11. 2026; zatím neobsahuje žádné nálezy |

---

## 0. Shrnutí

Zadání vyžaduje projít **2 klíčové scénáře**, použít **alespoň 2 formalizované metody** a u každého nálezu uvést **závažnost, jak byl objeven, zdůvodnění a návrh úpravy**. Nálezy může navrhnout AI, ale **každý musí tým sám ověřit a umět zdůvodnit**.

Doporučená sestava (podrobně v kapitole 4):

1. **Heuristická evaluace podle Nielsena** – formalizovaná metoda 1.
2. **Kognitivní průchod (cognitive walkthrough)** scénáři 1 a 2 ze specifikace – formalizovaná metoda 2.
3. **Kontrola přístupnosti podle WCAG 2.2 AA** – automaticky (axe-core) a ručně (klávesnice, čtečka obrazovky, zvětšení).
4. **Soulad se specifikací a daty** – CineLumen má rozpory mezi specifikací, daty a webem (kapitola 2).
5. **Technická kontrola** – validátor W3C, odkazy, strukturovaná data, web bez JavaScriptu, responzivita 320–1920 px.

Ostatní metody z kapitoly 3 jsou doplňkové: přidají nálezy, ale nejsou povinné.

---

## 1. Co zadání požaduje a čím to pokryjeme

| Požadavek zadání | Metoda (kapitola 3) |
|---|---|
| Projít 2 klíčové uživatelské scénáře | B1 průchod scénáři, A2 kognitivní průchod |
| Alespoň 2 formalizované metody | A1 heuristiky (Nielsen), A2 kognitivní průchod; náhradníci A3–A5 |
| Informační architektura a navigace | A1, B1, I3 sitemap spec × web |
| Srozumitelnost ovládání | A1, A2, J4 formuláře, J6 texty rozhraní |
| Responzivita | G1–G4 |
| Základní přístupnost | C1–C10 |
| Konzistence | A1 (heuristika 4), J2 vizuální konzistence, I5 terminologie |
| Interaktivní funkce | B1, F1–F6 |
| U nálezu: závažnost, jak objeven, zdůvodnění, návrh | šablona v kapitole 5 |

---

## 2. Co víme z prvního průzkumu (fakta k ověření, ne nálezy)

Tyto body jsme zjistili jen čtením souborů. Než se z nich stane nález, musí je tým ověřit na webu.

- **Rozsah:** 274 stránek HTML (137 česky, 137 anglicky), 60 programových bloků, 60 hostů, 4 sály; `app.js` má 112 kB, `style.css` 45 kB, data 42 kB, anglický slovník 38 kB.
- **Rozpor specifikace × web:** specifikace uvádí *16.–20. 9. 2027, 3. ročník*, dokumentace a web *15.–17. 10. 2026, 4. ročník*. Tým 109 rozpor sám popisuje (documentation.md, kap. 1.2) – hodnotíme, zda je změna zdůvodněná a zda ji web nikde nepřiznává nekonzistentně.
- **Sliby specifikace, které statický web nemůže splnit doopravdy:** přihlášení k CinePassu, obsazenost v reálném čase, QR kódy, Apple/Google Wallet, e-mail se vstupenkou do 30 s, trailery. Podle dokumentace jsou přihlášení a platba simulované – ověřit, jak srozumitelně to web uživateli sděluje.
- **Externí písma:** každá stránka načítá písma z `fonts.googleapis.com` / `fonts.gstatic.com`. Možné téma soukromí (předání IP adresy Googlu) a výkonu; bez internetu se podle README použijí záložní písma.
- **Simulovaná platba:** `nakup.html` obsahuje formulář s platební kartou. Ověřit, že nikam nic neodesílá a že uživatel ví, že jde o simulaci.
- **Deklarované výsledky týmu 109:** 854/854 automatických kontrol, axe-core 0 chyb, html-validate bez chyb, Lighthouse SEO/přístupnost/best practices 100, výkon 92–97. Tvrzení můžeme nezávisle ověřit (F5).
- **Dokumentace** obsahuje místa „[DOPLNIT]“ (rozdělení práce, cross-review) – to je očekávané, hodnotíme web, ne jejich dokumentaci.

---

## 3. Katalog metod

Sloupec **Kdo**: *tým* = musí udělat člověk (zadání nebo povaha metody), *AI* = může připravit AI, tým výsledek ověří. Náročnost je odhad pro jednoho člověka.

### A. Formalizované expertní metody

| # | Metoda | Co konkrétně u CineLumen | Kdo | Náročnost |
|---|---|---|---|---|
| A1 | **Heuristická evaluace (Nielsen, 10 heuristik)** – každý hodnotitel projde web sám, pak se nálezy sloučí a ohodnotí závažností | Viditelnost stavu (obsazenost sálů, počet v diáři), soulad se skutečností (simulace plateb), kontrola a svoboda (zrušení rezervace, zpět v nákupu), konzistence CZ/EN, prevence chyb (kolize v diáři, nákup), nápověda (FAQ) | tým (2–4 hodnotitelé), AI může dát kontrolní seznam | 2–3 h na hodnotitele |
| A2 | **Kognitivní průchod** – u každého kroku scénáře 4 otázky: chce uživatel tento krok udělat? Všimne si ovládacího prvku? Pozná, že vede k cíli? Pozná po akci, že postupuje správně? | Scénář 1 (CinePass, Q&A, rezervace z mobilu) a 2 (2 lístky do letního kina bez registrace); případně 3 (kolize a přesun) | tým, AI připraví tabulku kroků | 1–2 h na scénář |
| A3 | **Osm zlatých pravidel (Shneiderman)** – náhradní nebo doplňková sada heuristik | Hlavně zpětná vazba, snadné vrácení akcí, snížení zátěže paměti v diáři | tým | 1–2 h |
| A4 | **KLM-GOMS (Keystroke-Level Model)** – odhad času úlohy z počtu kliknutí, psaní a přemýšlení | Specifikace slibuje „nákup jednorázové vstupenky na 2 kliknutí“ – spočítáme skutečný počet kroků a odhadneme čas scénáře 2 | AI spočítá, tým ověří proklikáním | 1 h |
| A5 | **WCAG-EM (W3C)** – formální metodika hodnocení přístupnosti: rozsah, vzorek stránek, audit, zpráva | Může sloužit jako 2. formalizovaná metoda místo A2; vzorek např. 12 stránek + stavy (dialog, chyba formuláře, diář s kolizí) | tým + AI | 3–4 h |

### B. Průchod scénáři

| # | Metoda | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| B1 | **Průchod scénáři 1–3 na mobilu i desktopu** podle kroků z README týmu 109 i podle specifikace | Rozdíly mezi tím, co slibuje specifikace (QR do Wallet, e-mail do 30 s, nabídka reprízy), a tím, co web dělá | tým (povinné), AI může nahrát kroky automaticky | 1 h |
| B2 | **Měření interakce** – počet kliknutí, obrazovek a psaní na scénář | Porovnání se slibem „2 kliknutí“ (scénář 2) | AI | 30 min |

### C. Přístupnost (WCAG 2.2 AA)

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| C1 | **Automatický audit axe-core** (WCAG 2.0/2.1/2.2 A, AA) | Vzorek stránek CZ i EN, tmavý i světlý režim, mobil i desktop, stavy: otevřený dialog, chyba ve formuláři, diář s kolizí | AI | 30 min |
| C2 | **Ovládání klávesnicí** | Pořadí fokusu, viditelný fokus, past fokusu v `<dialog>`, časová osa programu, filtry, nákup | tým + AI (automatický průchod Tab) | 1 h |
| C3 | **Čtečka obrazovky** (VoiceOver na Macu/iPhonu, NVDA na Windows) | Názvy tlačítek, oznámení změn (uložení do diáře, kolize), čtení časové osy a tabulky vzdáleností | tým (AI to nezvládne) | 1–2 h |
| C4 | **Zvětšení 200 % a zalomení na 320 px (400 %)** | Časová osa „jako TV program“ s fixním sloupcem sálů na úzké obrazovce | tým + AI | 30 min |
| C5 | **Kontrast** v tmavém i světlém režimu | Neonové zvýraznění uložených bloků, barvy typů programu, text přes ilustrace | AI výpočtem, tým pohledem | 30 min |
| C6 | **Pohyb** – `prefers-reduced-motion`, View Transitions | Animace přechodů mezi stránkami | AI | 15 min |
| C7 | **Velikost cílů** (WCAG 2.5.8, 24 × 24 px) | Bloky v časové ose, ikony ve spodní liště, přepínač CZ/EN | AI | 15 min |
| C8 | **Formuláře** – popisky, chybové hlášky, `autocomplete`, povinná pole | Nákup, přihlášení k CinePassu, hledání | tým + AI | 30 min |
| C9 | **Jazyk stránky a částí** (`lang`) | Anglická verze, anglické názvy filmů v české verzi | AI | 15 min |
| C10 | **Alternativní texty** obrázků | 58 plakátů, 60 siluet, 4 ilustrace sálů, mapa | AI vypíše, tým posoudí smysl | 30 min |

### D. Technická kontrola

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| D1 | **Validátor W3C (Nu Html Checker)** HTML a CSS | Všech 274 stránek a `style.css` (validátor máme nainstalovaný) | AI | 15 min |
| D2 | **Odkazy a kotvy** | Interní odkazy, `#kotvy`, přepínač CZ ↔ EN vede na odpovídající stránku | AI | 15 min |
| D3 | **Chyby v konzoli prohlížeče** na všech stránkách | | AI | 15 min |
| D4 | **Strukturovaná data (JSON-LD)** – platnost a shoda s viditelným textem | Tvrdí „0 rozdílů“ – ověříme vlastním testem; `ScreeningEvent`, `MovieTheater`, `FAQPage` | AI | 30 min |
| D5 | **Web bez JavaScriptu** | Co uvidí robot nebo uživatel bez JS (předgenerované stránky), co přestane fungovat | AI | 15 min |
| D6 | **Spuštění ze souboru a bez internetu** | Dvojklik na `index.html`, bez sítě (záložní písma, nic se nerozbije) | tým + AI | 15 min |
| D7 | **Stránka 404, prázdné stavy, neplatné parametry v adrese** | `udalost/neexistuje.html`, `hledat.html?q=` s nesmyslem | AI | 15 min |

### E. Statická analýza a čistý kód

Hodnotíme jen jako doplněk – zadání se týká hlavně UX, přístupnosti a webu. Nálezy formulujeme jako doporučení.

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| E1 | **Struktura a čitelnost JS** | `app.js` 112 kB v jednom souboru: rozdělení na funkce, pojmenování, komentáře, globální proměnné, opakovaný kód | AI připraví přehled, tým posoudí | 1 h |
| E2 | **CSS** – počet `!important`, specificita, nepoužívané selektory, proměnné pro barvy | Tmavý a světlý režim | AI | 30 min |
| E3 | **Ošetření chyb** – poškozený `localStorage`, chybějící data | Diář, CinePass, objednávky | AI | 30 min |
| E4 | **Linter (ESLint, Stylelint)** | Vyžaduje instalaci z npm, v prostředí AI zatím nepovolenou – jen po svolení | AI po svolení | 30 min |
| E5 | **Bezpečnost kódu** – vkládání textu do HTML (`innerHTML` s daty z adresy nebo vstupu), pokus o XSS přes `hledat.html?q=` | | AI, tým ověří | 30 min |

### F. Funkční a E2E testy (vlastní, nezávislé na týmu 109)

Testy týmu 109 (`tools/test.cjs`) nespouštíme – píšeme vlastní, abychom tvrzení ověřili nezávisle.

| # | Test | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| F1 | **Filtry programu** – den, sál, typ, Q&A, vyprodané, fulltext, stav v URL, stránkování | Souhlasí počty s výpisem? Vede kombinace filtrů do prázdna? | AI | 1 h |
| F2 | **Můj diář** – uložení, kolize, nestihnutelný přesun, repríza, export `.ics` (platnost souboru) | Scénář 3 | AI | 1 h |
| F3 | **Nákup a rezervace** – validace, počet lístků, souhrn, potvrzení, ztráta dat při návratu | Scénáře 1 a 2 | AI | 1 h |
| F4 | **Náhodné klikání a odolnost** – stovky náhodných kroků, zpět/vpřed, obnovení stránky, poškozená data | | AI | 30 min |
| F5 | **Ověření deklarovaných výsledků** – axe, validita, shoda JSON-LD, přetékání (Lighthouse jen po svolení k instalaci) | Sedí čísla z documentation.md? | AI | 30 min |
| F6 | **Parita CZ ↔ EN** – stejné stránky, přeložené texty, žádná čeština v EN a naopak | 137 + 137 stránek | AI | 30 min |

### G. Responzivita a zařízení

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| G1 | **Šířky 320–1920 px** a telefon na šířku | Vodorovné přetečení, menu (desktopové až od 1240 px – co mezi 900 a 1239?) | AI | 30 min |
| G2 | **Skutečné telefony** (iPhone/Safari, Android/Chrome) | Spodní lišta, časová osa, dialogy, klávesnice telefonu ve formulářích | tým | 30 min |
| G3 | **Prohlížeče** – Chrome, Safari, Firefox | `<dialog>`, View Transitions, WebMCP | tým | 30 min |
| G4 | **Tmavý a světlý režim** | Čitelnost, přepínač, podle systému | tým + AI | 15 min |

### H. Výkon

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| H1 | **Core Web Vitals** (LCP, CLS) na zpomaleném telefonu | Vliv externích písem a 112 kB skriptu | AI | 30 min |
| H2 | **Objem stránek a obrázků** | SVG plakáty a siluety, počet požadavků | AI | 15 min |

### I. Obsah, data a soulad se specifikací

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| I1 | **Specifikace × web** – každá slíbená funkce a část | Přihlášení, obsazenost v reálném čase, QR, Wallet, trailery, hodnocení, press-kit ke stažení, Industry filtr | tým + AI | 1 h |
| I2 | **Data × web** – časy, sály, hosté | Web má číst data 1 : 1; namátková kontrola 10 položek | AI | 30 min |
| I3 | **Sitemap ze specifikace × skutečná struktura** | Denní kalendář, programové sekce, doprovodný program, Press & Industry | AI | 30 min |
| I4 | **Datum, ročník, místo** napříč webem, specifikací a dokumentací | Viz kapitola 2 | AI | 15 min |
| I5 | **Jazyk a terminologie** – pravopis, jednotné názvy (CinePass, Můj diář, sál/kino) | CZ i EN | tým (rodilí mluvčí) + AI | 1 h |

### J. UX/UI optimalizace

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| J1 | **Vizuální hierarchie** – co oko vidí první, priorita CTA | Úvod (hero → Dnes promítáme → …), detail filmu | tým | 30 min |
| J2 | **Konzistence komponent** – karty, tlačítka, štítky, ikony | Mezi stránkami a mezi CZ/EN | tým + AI | 30 min |
| J3 | **Informační vůně** – poznám z názvu odkazu, co najdu? | „Více“ ve spodní liště, sekce programu | tým | 30 min |
| J4 | **Použitelnost formulářů** | Nákup bez registrace, přihlášení CinePass, hledání | tým | 30 min |
| J5 | **Chybové a prázdné stavy** | Prázdný diář, nic nenalezeno, vyprodáno | tým + AI | 30 min |
| J6 | **Texty rozhraní (microcopy)** | Tlačítka, hlášky, upozornění na simulaci | tým | 30 min |
| J7 | **Časová osa programu** – čitelnost a ovládání na mobilu | Vodorovné posouvání, fixní sloupec sálů, neonové zvýraznění | tým | 30 min |
| J8 | **Srovnání s jinými festivaly** (benchmark) | Weby skutečných filmových festivalů – jak řeší program, diář a nákup | tým | 1 h |

### K. Testy s lidmi (volitelné, nejvyšší výpovědní hodnota)

| # | Metoda | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| K1 | **Krátký test použitelnosti** s 3–5 spolužáky | Úkol: „Kupte 2 lístky do letního kina na sobotu“ – měřit úspěšnost a čas | tým | 1–2 h |
| K2 | **Test pěti sekund** | Po 5 s pohledu na úvod: o jaký festival jde, kdy, kde? | tým | 30 min |
| K3 | **Test prvního kliknutí** | Kam klepnete, když chcete vidět páteční program? | tým | 30 min |
| K4 | **Dotazník SUS** (System Usability Scale, 10 otázek) | Po K1 | tým | 15 min |

### L. SEO a AEO/GEO

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| L1 | **Titulky, popisy, kanonické adresy, `hreflang`** | Unikátnost, délka popisů, správné párování CZ/EN | AI | 15 min |
| L2 | **`sitemap.xml`, `robots.txt`, `noindex`** | Platnost XML, stránky v sitemapě existují | AI | 15 min |
| L3 | **`llms.txt`, Open Graph** | Obsah odpovídá webu | AI | 15 min |

### M. Bezpečnost a soukromí

| # | Kontrola | Co konkrétně | Kdo | Náročnost |
|---|---|---|---|---|
| M1 | **Externí zdroje** | Google Fonts na každé stránce: předání IP adresy (v EU řešeno soudně, např. LG München I, 2022) | AI | 15 min |
| M2 | **Formuláře s osobními údaji** | Simulovaná platba kartou a přihlášení: nic se neodesílá? Je to uživateli jasné? Co zůstane v `localStorage`? | AI, tým ověří | 30 min |
| M3 | **Vkládání vstupu do stránky** | Viz E5 | AI | – |

---

## 4. Doporučený výběr a rozdělení

**Povinné jádro (pokryje celé zadání):**

| Krok | Metody | Kdo | Odhad |
|---|---|---|---|
| 1 | Průchod scénáři 1 a 2 (B1) a kognitivní průchod (A2) | 2 členové týmu | 3 h |
| 2 | Heuristická evaluace (A1), každý zvlášť, pak sloučení | všichni 4 | 2–3 h na člověka + 1 h sloučení |
| 3 | Přístupnost: automaticky (C1, C5–C7, C9) a ručně (C2–C4, C8) | AI + 1 člen týmu | 2 h |
| 4 | Responzivita (G1, G2, G4) a technická kontrola (D1–D5) | AI + 1 člen týmu | 1 h |
| 5 | Soulad se specifikací (I1, I4) | AI + 1 člen týmu | 1 h |
| 6 | Sloučení nálezů, závažnost, návrhy, ověření každého nálezu člověkem | všichni | 2 h |

**Doplňky s dobrým poměrem cena/výkon:** F1–F3 (funkční testy), F5 (ověření jejich tvrzení), F6 (parita CZ/EN), H1 (výkon), M1–M2 (soukromí), K2–K3 (rychlé testy s lidmi).

**Co může AI připravit hned:** kontrolní seznamy pro A1 a A2, automatické kontroly C1, C5–C7, C9, D1–D7, F1–F6, G1, H1–H2, I2–I4, L1–L3, M1–M2. Výstup je vždy **kandidát na nález**, ne nález.

---

## 5. Jak zapisovat nálezy

**Závažnost** (zadání) s převodem na Nielsenovu stupnici 0–4:

| Závažnost | Nielsen | Kdy |
|---|---|---|
| **Kritický** | 4 | Brání dokončit klíčový scénář nebo vylučuje skupinu uživatelů (např. nedostupné klávesnicí) |
| **Významný** | 3 | Úlohu výrazně zdržuje nebo mate, uživatel ji dokončí s obtížemi |
| **Drobný** | 1–2 | Kosmetika, nekonzistence, drobné zdržení |

**Šablona nálezu** (pro `review.md`):

| ID | Nález | Kde (stránka, šířka, režim) | Závažnost | Jak objeveno (metoda, nástroj) | Zdůvodnění (heuristika / kritérium WCAG / scénář) | Návrh úpravy | Ověřil |
|---|---|---|---|---|---|---|---|
| N01 | … | … | kritický / významný / drobný | např. A1, heuristika 5; axe-core | … | … | jméno člena týmu |

**Pravidla:**

- Každý nález zopakuje alespoň jeden člen týmu a doplní snímek obrazovky.
- Nález popisujeme jako problém uživatele, ne jako názor („uživatel nepozná, že platba je simulovaná“, ne „formulář je špatně“).
- Duplicitní nálezy z různých metod slučujeme; u nálezu uvedeme všechny metody, které ho našly.
- Pozitivní zjištění (co funguje dobře) zapíšeme zvlášť – pomůže to vyváženosti hodnocení i prezentaci.

---

## 6. Prezentace na cvičení 6 (max. 5 minut)

| Snímek | Obsah | Čas |
|---|---|---|
| 1 | Hodnocený projekt a metodika (2 formalizované metody + doplňky) | 1 min |
| 2–4 | 3–5 nejdůležitějších nálezů: závažnost, proč je to problém, návrh řešení, snímek obrazovky | 3 min |
| 5 | Využití AI a jak jsme ověřovali její výstupy | 1 min |

---

## 7. Co potřebujeme a omezení

- **K dispozici:** validátor W3C (`vnu`), Chrome s Playwrightem a axe-core pro vlastní testy.
- **Po svolení k instalaci z npm:** Lighthouse, ESLint, Stylelint (E4, F5).
- **Jen lidé:** čtečka obrazovky (C3), skutečné telefony a Safari (G2, G3), testy s lidmi (K1–K4), konečné posouzení každého nálezu.
- **Kód týmu 109 nespouštíme** (jejich `tools/` skripty). Web otevíráme jen v prohlížeči.

---

## Zdroje

- Nielsen, J.: *10 Usability Heuristics for User Interface Design*, Nielsen Norman Group – https://www.nngroup.com/articles/ten-usability-heuristics/
- Wharton, C. a kol. (1994): *The Cognitive Walkthrough Method: A Practitioner's Guide*; NN/g: *Cognitive Walkthroughs* – https://www.nngroup.com/articles/cognitive-walkthroughs/
- Shneiderman, B.: *The Eight Golden Rules of Interface Design* – https://www.cs.umd.edu/users/ben/goldenrules.html
- Card, S., Moran, T., Newell, A. (1980): *The Keystroke-Level Model for User Performance Time with Interactive Systems*
- W3C: *Website Accessibility Conformance Evaluation Methodology (WCAG-EM) 1.0* – https://www.w3.org/TR/WCAG-EM/
- W3C: *Web Content Accessibility Guidelines (WCAG) 2.2* – https://www.w3.org/TR/WCAG22/
- Brooke, J. (1996): *SUS – A quick and dirty usability scale*
- web.dev: *Core Web Vitals* – https://web.dev/articles/vitals
- W3C Nu Html Checker – https://validator.w3.org/nu/
- LG München I, rozsudek ze dne 20. 1. 2022, sp. zn. 3 O 17493/20 (Google Fonts a předání IP adresy)
