# Kapiteltexter: produktionsbrief (24 december)

Läs bara den här filen, `src/content/data/chapterTexts/README.md` och underlagen för dina egna kapitel.

## Uppdraget
Varje kapitelprov (220 kapitel, `src/content/data/tracks/chapters.json`) får en längre läsuppgift: en text och 8 läsfrågor. Provet har redan 20 ordfrågor; texten kommer efter dem. Alla frågor väger lika i betyget A–F.

Din grupp (A, B eller C) står i `groups.json`. Ta underämnena i den ordningen och kapitlen i nummerordning. De första proven på stigen kommer först.

## Arbetsgång per kapitel
1. `npm run chapters:texts -- --brief <underämne>`, till exempel `--brief R06-A03`, skriver underlaget till `tools/production/chapterTexts/brief/<kapitel>.json`. Underlaget innehåller kapitlets moduler (titel och början av modultexten), alla ord (lemma, japanska och former) och provets plats på stigen. Underlagen är inte incheckade (`.gitignore`).
2. Skriv `src/content/data/chapterTexts/<kapitel>.json`. Exemplet att följa är `R01-A01.1.json` (Hem & boende kap. 1).
3. Kontrollera med `npm run chapters:texts -- --check <kapitel …>` och rätta tills den säger OK. Kör flera kapitel åt gången, för kontrollen tar cirka 25 sekunder att starta.
4. Gör en commit för varje underämne och pusha till din gren (se nedan).

## Texten
- Den ska vara 400–600 ord, i 5–9 stycken, med en egen rubrik.
- Använd minst 12 av kapitlets ord, gärna 20–30, och i olika böjningsformer. Texten ska kännas som en sammanfattning av hela kapitlet, inte av en modul.
- Vardagsämnen skrivs som en berättelse med appens figurer: Aiko och Erik, barnen Mia och Leo, grannar och kollegor. Universitetsämnen skrivs som en saklig text: en förklaring, en kort historia eller en artikel. Välj bara fakta som inte ändras med åren, och inga siffror som kan bli inaktuella.
- Ordförrådet: kontrollen godtar grundord, alla ord som lärts ut på stigen fram till och med kapitlets sista modul (i båda systemen) och sammansättningar av kända ord. Byt ut ett okänt ord mot ett enklare. Ändra aldrig ordboken för att få en text att gå igenom.
- Inga citat, varumärken eller verkliga privatpersoner. Kända historiska personer går bra.
- Svenskan ska vara naturlig och korrekt. Läs texten högt för dig själv innan du sparar den.

## Frågorna (8 per text)
- 5–6 flervalsfrågor (`choice`, exakt 4 alternativ) och 2–3 påståenden (`truefalse`).
- Blanda frågornas `focus`: minst 3 `detail`, minst 1 `cause`, minst 1 `inference` och högst 2 `usage` (vad ett ord eller uttryck betyder i texten).
- Svaret ska stå i texten eller följa tydligt av den. Felalternativen ska vara rimliga i ämnet men fel enligt texten, och aldrig delvis rätta.
- Rätt alternativ får inte gå att gissa på längd eller ordval. Variera var det rätta svaret står (`correctIndex` 0–3).
- `explanationSv` är en kort mening om var svaret står. `explanationJa` säger samma sak på japanska, och varje kanji har furigana: `{漢字|かんじ}`.
- Frågor och alternativ klarar samma ordförrådskontroll som texten.

## Grenar och sammanslagning
- Grupp A pushar till `claude/kapiteltexter-a`, B till `claude/kapiteltexter-b` och C till `claude/kapiteltexter-c`. Skapa grenen från `claude/project-thread-gzdxyf`.
- Ändra bara dina egna filer i `src/content/data/chapterTexts/`. Hittar du ett fel i verktyget, säg till i tråden *Kapitelprov per underämne* i stället för att rätta det själv.
- Öppna ingen egen PR. Allt slås ihop i en uppdatering efter julafton kl. 15.00 (kodfrysen, produktägarens beslut). Säg till när ett underämne är pushat.
- Kör ett underämne i taget. Rutinsteg (kontroll, commit, push) kör du med låg ansträngningsnivå, men själva texterna skriver du med full noggrannhet.
