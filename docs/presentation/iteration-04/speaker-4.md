# Mluvčí 4 – testy, nedostatky a použití AI

| | |
|---|---|
| **Mluvčí** | David Anderle |
| **Snímky** | 8 a 9 |
| **Čas** | přibližně 65 sekund |
| **Přebírá slovo od** | mluvčího 3 |
| **Uzavírá prezentaci** | ano |

## Text

**Snímek 8 – Co jsme testovali**

Automatický test webu má 184 kontrol: všechny stránky, všech pět scénářů a rezervaci. Přístupnost podle WCAG 2.2 na úrovni AA má 52 kontrol včetně klávesnice a úzké obrazovky. Validátor W3C prošel všech 157 stránek bez jediné chyby i varování; v souboru stylů našel pět neplatných pravidel, ta jsme odstranili. Na pomalém telefonu se hlavní obsah vykreslí do 2,2 sekundy. Ještě nás čeká test se skutečnou čtečkou obrazovky. A hlavně vaše hodnocení.

**Snímek 9 – Známé nedostatky a použití AI**

Víme o několika nedostatcích. Rezervace a Můj program se ukládají jen v prohlížeči, nákup vstupenek je jen odkaz a účinkující mají abstraktní ilustrace místo fotek. Bez JavaScriptu je vidět celý obsah, ale filtry a rezervace nefungují. Rezervaci, opravy i kontrolní skripty vytvořila AI v Claude Code a každou opravu jsme ověřili testem. AI ale přehlédla chybu se skrytou kartou už v minulém odevzdání; našli jsme ji až teď.

Děkujeme a těšíme se na vaše hodnocení.

## Možné otázky

**Jak víte, že vlastní kontrola HTML něco najde?**
Vyzkoušeli jsme ji na stránce s jedenácti úmyslnými chybami a našla všechny.

**Proč nemáte Lighthouse?**
Rychlost měříme přímo v Chrome se stejnými hranicemi, jaké používá Lighthouse pro LCP a CLS.
