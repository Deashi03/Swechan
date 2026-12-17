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
| 7. Vardag 1 | 209 tiomoduler med titlar, texter och frågor (de första 274 vardagsdagarna); omskärningen frusen i `tools/production/vardag1/units.json`; Kompissvenska (47) och Småord & sambandsord (18) i katalogen och på vägen; omsorgspasset till noll okända ordformer i Vardag 1 och Grundkursen; resten av Vardagssvenska efter vad Universitetsord behöver först; 21 nya ämnesgrupper | 1.10 |
| 8. Kurser, inriktning och belöningar | Kurserna i varje system (`courses` i `systems.json`), översikten under Kurser med systemets kurser och spår, inriktningen (`settings.focusTrack`: ämnet får hälften av universitetsdagarna, `focusOrder`), kapitel om tio moduler med kista, Uraras nya stunder och länken till talövningen, pokal per kurs, Dexie 5 (`rewards`) | 1.11 |
| 9. Blandmoduler | Kandidaterna ur dagens texter (`npm run tracks:mixed`), genomläsningen (`tools/production/bland/review.py`: 211 blandmoduler, 21 falska träffar bortvalda), kravet som steg i det andra ämnesspåret (`data/tracks/mixed.json`, kontrolleras i CI), låset utanför vägen och med inriktning, brickan i två färger, arket med krav, förlopp och ord | 1.12 |
| 10. Resten av kurserna | 1 576 tiomoduler: Fortsättning (274) och Fördjupning (541) i Universitetsord, Vardag 2 (274), Vardag 3 (274) och Vardag 4 (213); omskärningen frusen i `tools/production/<kurs>/units.json` (skript i `kurs2/` och `kurs3/`); 559 gamla moduler som hänvisningar; noll okända ordformer på hela vägen; 15 nya ämnesgrupper; blandmodulerna omräknade (136) | 1.13 |
| 11. Universitetsstigar med fokus | Se [TRACKS_PLAN_ETAPP11.md](TRACKS_PLAN_ETAPP11.md) | – |

## Vad 1.6 inte gör än

- **Omskärningen till tiomoduler** är gjord för alla kurser (Grundkursen och Vardag 1 i 1.9–1.10, resten i 1.13, etapp 10). Kvar efter kurserna står 7 äldre moduler sist i Fördjupning och 14 sist i Vardag 4; där håller etapp 2 dagen på högst tio nya ord genom att dela modulen över flera dagar.
- **Texterna** har noll okända ordformer på hela vägen från 1.13 (3 300 i 1.12, 5 777 före etapp 6). Måttet får inte bli sämre (`npm run tracks:order -- --check`).
- **Ordningen är fryst** sedan etapp 6 (`src/content/data/tracks/order.json`). En ny beräkning flyttar vad som är känt före varje modul och gör texter som nu är rena osäkra; spara måttet med `npm run tracks:order -- --save-baseline`.
- **Kompissvenska och Småord & sambandsord** kom i 1.10 och ligger inne i Vardag 1. Studiesvenska kom i 1.8 och börjar Universitetsord.
- **Textrepetitionens tyngd** räknar alla ord i texten för texter som lästs från 1.6 (orden sparas när texten läses). För texter som lästes före 1.6 räknas modulens egna ord tills texten har visats en gång.
- **Inriktningen** (1.11) ändrar bara ordningen i appen. Texterna är skrivna för vägen utan inriktning, så ett valt ämne har okända ordformer i Grundkursen (`npm run tracks:order -- --focus`). Ämnet behöver ett eget omsorgspass när det är valt; i 1.13 är det 298–1 182 okända ordformer i Grundkursen beroende på ämne.

## Etapp 11: universitetsstigar med fokus

Produktägarens beslut 16 december 2026, efter etapp 10: Vardagssvenska är en stig, och Universitetssvenska delas i stigarna STEM, Humaniora och Samhälle, med Studiesvenska som en egen kort stig i femordsmoduler. Varannan modul och den rekommenderade modulen står kvar, och ett valt fokus får två av tre universitetsmoduler. Hela beskrivningen: `docs/TRACKS_PLAN_ETAPP11.md`.
