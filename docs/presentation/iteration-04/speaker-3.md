# Mluvčí 3 – zařízení a hledání chyb

| | |
|---|---|
| **Mluvčí** | Ngoc Tuan Nguyen |
| **Snímky** | 6 a 7 |
| **Čas** | přibližně 60 sekund |
| **Přebírá slovo od** | mluvčího 2 |
| **Předává slovo** | mluvčímu 4 |

## Text

**Snímek 6 – Od telefonu po monitor**

Zadání chce, aby se web přizpůsobil jakékoli šířce, ne jen několika telefonům. Proto test prochází deset šířek od 320 do 1920 pixelů a telefon otočený na šířku. Na žádné šířce se stránka nemusí posouvat do strany. Vlevo je tablet, vpravo monitor.

**Snímek 7 – Jak jsme hledali chyby**

Chyby jsme hledali cíleně. Jeden test kontroluje, že nic skrytého není vidět – tak jsme našli kartu „nic nenalezeno“. Druhý rozbije data uložená v prohlížeči – tak jsme našli pád skriptu. Úvod a scény jsme zkusili v různých časech: před festivalem, v noci, během programu a po něm. A strukturovaná data pro vyhledávače jsme porovnali s textem všech stránek. Každá oprava má test, který na chybě selhal.

Co všechno jsme testovali a co víme, že chybí, řekne David Anderle.

## Možné otázky

**Proč chyba s kartou „nic nenalezeno“ nikdo neviděl dřív?**
Karta byla až pod celým programem a test prázdný výsledek nezkoušel. Teď ho zkouší a navíc hlídá všechny skryté prvky.

**Na jakých skutečných zařízeních jste to zkoušeli?**
Automatický test běží v Chrome na simulovaných šířkách telefonu, tabletu a monitoru.
