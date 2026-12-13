# Två system: Vardagssvenska och Universitetsord

Produktägaren godkände planen 12 december 2026 ("Ämnesspår för modulerna – plan", https://claude.ai/artifact/3dJ45gQ3xoHMTZkgqjTtMj). Underlaget (tabellfiler, skript och simuleringar) ligger i projektfilerna under `plans/amnesspar/`; `tva-system/` gäller.

## Beslutet i korthet

- Materialet delas i två fristående system som studeras varannan dag: **Vardagssvenska** (fem spår) och **Universitetsord** (sex ämnesspår, var och en en trappa från grunderna).
- Den rekommenderade modulen byter system varje dag. Inget i det ena systemet låser det andra. Repetitionen är gemensam, och ett ord lärs ut en gång.
- Exakt tio ord per modul och en text med frågor per modul. Modulen har två steg: lär dig orden och läs texten. Talövningen är ett frivilligt sidospår.
- Efter den dagliga ordrepetitionen läser hon om en tidigare text med tre frågor, vald slumpvis med tyngd mot ord hon har haft svårt för.
- Minnesmålet 90 procent står kvar. Repetitionens tak höjs till 250 om dagen.

## Etapper

| Etapp | Innehåll | Status |
| --- | --- | --- |
| 1. Två system och ordningen | Inställningsfilen `src/content/data/tracks/systems.json`, ordningsskriptet `npm run tracks:order` (varannan dag, ämnenas trappor), måttet för okända ordformer längs vägen (`quality/track-path.json`, kontrolleras i CI), arbetslistan `quality/backlog/forhandsord.json`, rekommenderad modul längs vägen, system och spår på startsidan och modulsidan | 1.6 |
| 2. Tio ord och två steg | Högst tio nya ord om dagen i moduler som inte är omskurna (dagsdelar), dagens ord in i repetitionen samma dag, modulen klar efter texten, samtalet som frivillig länk, taket 250 | 1.6 |
| 3. Textrepetitionen | Urvalet med vikter i `textReviewConfig`, steget efter ordrepetitionen, markering av svåra ord, ny lagring (Dexie 4), tester | 1.6 |
| 4. Stigen med två sidor | Startsidan är en stig med Vardagssvenska till vänster och Universitetsord till höger (`ui/home/PathView.tsx`, utsnittet i `modules/pathWindow.ts`), systemens framsteg överst, dagens pass med knappen till den rekommenderade modulen och "I morgon". En kommande modul öppnar sitt ark med nivå, nya ord, när den nås, förhandsord, "Gör den här nu" och "Lägg i Min kö". Ord i texterna som ännu inte är inlärda är streckade (`content/newWords.ts`) | 1.7 |
| 5. Studiesvenska | Ny katalogversion (v2, R08-A07) och 28 tiomoduler byggda på Akademisk ordlista, texter mot grundordförrådet, textord för funktionsord, Studiesvenska först i Universitetsord (dag 1 och var tredje universitetsdag) | 1.8 |
| 6. Grundkursen i Universitetsord | 246 tiomoduler med titlar, omskrivna förklaringar och egna texter (de första 275 universitetsdagarna med Studiesvenska); omskärningen frusen i `tools/production/grundkurs/units.json`; ordförrådskontrollen räknar med vägen; omsorgspasset till noll okända ordformer i Grundkursen; gamla modul-ID:n som hänvisningar, sammanslagna katalogposter och sex nya ämnesgrupper | 1.9 |
| 7. Vardag 1 | 209 tiomoduler med texter; Kompissvenska och Småord & sambandsord | – |
| 8. Kurser, inriktning och belöningar | Översikten under Kurser, inriktning, kapitel, kistor, talövningens länk, pokaler | – |
| 9. Blandmoduler | Listan läses igenom, krav, bricka och lås | – |
| 10. Resten av kurserna | Fortsättning, Vardag 2 och resten, alltid en kurs före | – |

## Vad 1.6 inte gör än

- **Omskärningen till tiomoduler** är gjord för Grundkursen i Universitetsord (1.9, etapp 6) och Studiesvenska (1.8). Vardagssvenska skärs om i etapp 7. Där håller etapp 2 dagen på högst tio nya ord genom att dela modulen över flera dagar.
- **Texterna i Universitetsord** efter Grundkursen förutsätter fortfarande vardagsord som ännu inte är inlärda längs vägen: 1 434 okända ordformer i 1 235 moduler (1,16 per modul; före etapp 6 3,07). De första 275 universitetsmodulerna har noll. Måttet får inte bli sämre (`npm run tracks:order -- --check`).
- **Ordningen är fryst** sedan etapp 6 (`src/content/data/tracks/order.json`). En ny beräkning flyttar vad som är känt före varje modul och gör texter som nu är rena osäkra; spara måttet med `npm run tracks:order -- --save-baseline`.
- **Kompissvenska och Småord** finns inte än (etapp 7). Studiesvenska kom i 1.8 och börjar Universitetsord.
- **Textrepetitionens tyngd** räknar alla ord i texten för texter som lästs från 1.6 (orden sparas när texten läses). För texter som lästes före 1.6 räknas modulens egna ord tills texten har visats en gång.
