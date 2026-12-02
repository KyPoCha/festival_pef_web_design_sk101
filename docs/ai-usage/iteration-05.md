# Použití AI – iterace 5: cross-review projektu týmu 109

| | |
|---|---|
| **Období** | od 30. 11. 2026 |
| **Výstupy iterace** | `review.md` (metodika a nálezy), prezentace na cvičení 6; pracovní podklad `docs/cross-review/plan-review-109.md` (i jako PDF); nálezy v `review.md` a `review.pdf` se snímky v `review-img/` |
| **Odevzdání** | cvičení 6 |

Tento soubor popisuje jen to, co udělala a strojově zkontrolovala AI. Co udělal a zkontroloval tým, zapisuje tým. Podle zadání AI nálezy jen navrhuje; každý nález musí tým sám ověřit a zdůvodnit.

## 1. Použité nástroje

| Nástroj | Verze / model | K čemu |
|---|---|---|
| AI asistent v editoru VS Code | Claude Opus 5.5 | průzkum odevzdaných souborů týmu 109, návrh metod hodnocení |
| Python | 3.10 (jen standardní knihovna) | převod podkladu z Markdownu do HTML |
| Google Chrome + playwright-core | 1.48.2 (jen pro nástroje) | průchod scénáři, testy funkcí, klávesnice, responzivity a výkonu, snímky obrazovky, tisk podkladů do PDF |
| axe-core | 4.10.2 | automatický audit přístupnosti (68 běhů) |
| W3C Nu Html Checker | 26.11.4 | validita HTML a CSS |
| Lighthouse | 12.2.1 | výkon, čitelnost písma, SEO (nainstalováno se svolením uživatele) |
| ESLint | 9.14.0 | statická analýza `app.js` (doporučená pravidla, nainstalováno se svolením uživatele) |

## 2. K čemu byla AI použita

| Oblast | Co AI vytvořila |
|---|---|
| Průzkum projektu 109 | přečtení specifikace, dokumentace a `web/README.md`, přehled rozsahu webu (počty stránek, velikosti souborů, externí zdroje) |
| Kontroly webu 109 | průchod všemi 274 stránkami, scénáře 1–3 se snímky, audit přístupnosti, klávesnice, formuláře, validita, odkazy, bez JavaScriptu, vkládání skriptu, poškozená data, export .ics, filtry, responzivita, výkon, parita CZ/EN, soulad se specifikací, kvalita kódu |
| Kandidáti na nálezy | 21 kandidátů (N01–N21) a 1 bod k ověření čtečkou (K1) se závažností, postupem, zdůvodněním a návrhem; předběžný kognitivní průchod a přehled podle heuristik; seznam úkolů pro tým |
| Návrh metod | katalog metod hodnocení (formalizované expertní metody, scénáře, přístupnost, technická kontrola, statická analýza, funkční testy, responzivita, výkon, soulad se specifikací, UX, testy s lidmi, SEO, soukromí), doporučená sestava, šablona nálezu, stupnice závažnosti, osnova prezentace |

## 3. Jak byl výstup ověřen

| Kontrola | Postup | Výsledek |
|---|---|---|
| Fakta o projektu 109 v kapitole 2 podkladu | Počty a velikosti spočítány z odevzdaných souborů; rozpory převzaty z jejich specifikace a dokumentace | údaje jsou označené jako „k ověření“, nejsou to nálezy |
| PDF | prohlédnuty vykreslené stránky | plán 8 stran, nálezy 12 stran |
| Nálezy | každý má údaj „Kde“ pro zopakování; podezření z automatických nástrojů ověřena snímkem nebo přístupnostním stromem; tvrzení o síťových požadavcích ověřeno v kódu | 3 podezření vyřazena jako falešná (fokus v mapě a patičce, neplatná hodnota filtru zadaná AI) |

## 4. Zjištěné limity

- Nálezy jsou jen kandidáti: podle zadání je musí tým zopakovat a potvrdit. AI neměla skutečný telefon, Safari ani čtečku obrazovky.
- Lighthouse na tomto počítači dával u výkonu velmi rozdílné výsledky (42–98 u téže stránky), proto z něj AI nevyvozovala nález.
- Při průchodu scénáři AI několikrát klikla na jiné tlačítko, než zamýšlela (např. uložila reprízu místo hlavní projekce). Každé takové selhání AI ověřila na snímku obrazovky, než ho zapsala; z jednoho vznikl nález N11.
- Kód týmu 109 (`tools/`) AI nespouští; web se otevírá jen v prohlížeči.
