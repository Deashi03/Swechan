## 1.19 – 2026-12-19: kapitelprovens mekanik, svenska → japanska och kistorna

Produktägarens beslut: allt som beslutats om kapitelproven ska in nu, utom provtexterna med läsfrågor och de tio exempelmeningarna per ord (de kommer 24 december).

## Nytt
- **Kapitelprovet går att göra.** 20 frågor om kapitlets ord (förstå, lyssna, stava, böja; bara första svaret räknas). Före ett omprov kan man öva på de missade orden utan att det räknas. Läsdelen (`src/content/data/chapterTexts/`) läggs till automatiskt när en text finns för kapitlet.
- **Betyg A–F:** A från 90 %, B 85, C 80, D 70, E 60, F under 60. Alla frågor väger lika. Bästa resultatet sparas, och det senaste försöket visas.
- **Spärr efter F (och innan provet är gjort):** resten av underämnet hoppas över i rekommendationen och på stigen tills provet är godkänt. Övriga underämnen fortsätter som vanligt.
- **Missade ord** blir aktuella i repetitionen inom ett dygn.
- **Provet som dagens steg:** ett öppet prov blir "Dagens kapitelprov" på startsidan och räknas som dagens modul.
- **Mjuka påminnelser:** ett prov med F visas på startsidan som "… väntar på ett nytt försök", och det går att stänga för dagen.
- **Stigen** visar provets läge: låst, öppet, gör om (F) eller klart med betyget.
- **"Prov, kistor och pokaler"** (förut Kapitel) har en lista med kapitelprov: betyg, antal försök och "Gör om". Gamla prov går alltid att göra om.
- **Kistorna (B7):** de gamla "kapitlen" heter nu kistor ("Kista 3!"). Det frivilliga 15-frågorsprovet heter Övningsprov.
- **Svenska → japanska (B11):** från 21 dagars stabilitet kan repetitionen be om ordets japanska översättning, som i Japanskan-appen. Alla alternativ i översättningen godtas, i kanji och kana. Katakana och hiragana räknas lika, och mellanslag, skiljetecken och ett avslutande する/だ/な/の spelar ingen roll.

## Data
- Meta `subjectTests` (resultat per kapitel) och `testReminders` (stängda påminnelser), plus `dailySessions.testsDone`. Allt ingår i säkerhetskopian. Se `DATA_MODEL.md`.

## Tester
- `src/subjectTests.test.ts`: betygsgränser, poäng, bästa resultat, spärr per underämne, stigens provlägen, japanska svar. Hela sviten: 71 filer, 2 941 tester. Build och e2e gröna.
