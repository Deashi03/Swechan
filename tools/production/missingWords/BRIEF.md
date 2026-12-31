# Ord som saknas i ordboken – arbetsgång

Från 1.21 (produktägarens beslut 30 december 2026). Gäller **bara ord som inte finns i ordboken**. Ord som redan finns lär man sig med *Lär dig ordet nu* i appen.

## Så kommer orden hit

1. I appen skriver användaren upp orden under *Ordbok → Mina listor → Ord som saknas* (eller med knappen under *Inga träffar* i sökningen).
2. *Kopiera och radera* lägger en text i urklipp och tömmer listan. Appen minns orden som skickade (`missingSent` i `meta`).
3. Produktägaren klistrar in texten i Claude-projektets chatt. Texten ser ut så här:

```
Swechan: ord som saknas i ordboken

Lägg in orden nedan i Swechans ordbok enligt tools/production/missingWords/BRIEF.md i Swechan-repot: …

Ord (2):
- snöröjning
- 雪かき

Klara moduler (3):
m.frukost, m.kladbutiken, m.pa-tunnelbanan

Appversion: 1.21
```

En rad kan vara ett svenskt ord, ett japanskt ord eller en kort beskrivning. Fråga produktägaren om en rad inte går att tolka; gissa inte.

## Alltid med, för varje ord (produktägaren 31 december)

Ett önskat ord ska ha samma bild, meningar och inlärning som alla andra ord, utan att användaren behöver be om det:

| Vad | Var | Kontroll |
|---|---|---|
| Ordpost med japanska, definition, förklaring och minst två exempel | `src/content/data/dictionary/x-onskade-ord.json` | `npm run validate:content` |
| Bild (symbol- och adjektivbilder med blindtest) | motiv i `src/ui/wordArt/`, registrerat med `vis.py` | `npm run validate:content`, `npm test` |
| Tio övningsmeningar (4, 3 och 3 på nivå 1, 2 och 3) och ordbokens exempel som nivå 0, alla med granskade felalternativ | `src/content/data/sentences/x-onskade-ord.json` | `npm run sentences -- --check m.x-onskade-ord` |
| Inlärning: *Lär dig ordet nu*, bildövningar, luckfrågor och repetition | kommer av sig själv när de tre raderna ovan finns | `src/v1213-wanted-words.test.ts` |

Kontrollerna körs i CI, så ett ord som saknar något kan inte publiceras. Lägg nya ord i just de här filerna: då gäller reglerna. Reglerna för meningarna står i `tools/production/sentences/BRIEF.md`. Mall: *skagenröra*.

## Vad sessionen som får texten gör

1. **Kontrollera att ordet saknas** (`python3 tools/production/exists.py <ord>`). Finns det redan: säg det i svaret och lägg inte in det igen. Finns ordet men inte betydelsen: lägg till betydelsen med `tools/production/addsense.py`. Den ligger då i en annan ordboksfil, så kontrollerna ovan når den inte: ge den ändå bild, förklaring och två exempel, och tio övningsmeningar i `x-onskade-ord.json` om ingen modul lär ut den.
2. **Skriv ordposten** i `src/content/data/dictionary/x-onskade-ord.json` enligt `CONTENT_GUIDELINES.md` och `docs/PRODUCTION_BRIEF.md`: japanska med furigana, definition på svenska och japanska, exempel, böjning, nivå, och förklaring (alltid, oavsett nivå). Uppslagsordet ska vara grundformen av det användaren skrev, annars hittar appen inte ordet (se nedan).
3. **Bild** för varje betydelse enligt kvalitetskontraktet (`quality/contract.json`): bild eller animation, med blindtest för symbol- och adjektivbilder. Högst två blindtestomgångar, därefter det manuella spåret: rita om bilden för hand och pröva igen, eller fråga produktägaren. Ordet publiceras inte utan bild. `npm run art:blind -- <mapp> pending` tar med de önskade orden på ett eget ark.
4. **Tio övningsmeningar** per ord med felalternativ (tabellen ovan).
5. **Textövningar.** Skriv för varje omgång en kort text (80–150 ord) med frågor, där de nya orden används tillsammans med ord ur modulerna under *Klara moduler*. Använd bara ord ur de modulerna och ur det kontrollerade ordförrådet, så att texten går att läsa utan nya okända ord. Hämta modulernas ord ur `src/content/data/modules/`.
6. **Kör kontrollerna** (`npm run validate:content`, `npm run sentences -- --check`, `npm run links:check` (ordlänkar i förklaring och exempel, `docs/LINKS.md`), `npm run audit:content -- --check`, `npm run content:version`, typecheck, tester, bygge) och släpp en ny version enligt `PROJECT_STATUS.md` → *Release*.

## Vad appen gör när orden har kommit

När ordboken öppnas jämför appen de skickade orden med ordbokens uppslagsord (utan hänsyn till stora och små bokstäver). Ett ord som nu finns läggs i listan *Ord jag vill kunna*, och användaren får ett meddelande. Därifrån lär hon sig det som vilket valt ord som helst. Rader som var japanska eller beskrivningar kan appen inte känna igen; nämn de orden för produktägaren i svaret, så att användaren kan söka upp dem.

## Inte byggt än

- **Textövningarna har ingen egen plats i appen.** Tills den finns läggs texterna i `tools/production/missingWords/texts/<datum>.md` och lämnas till produktägaren som fil. Nästa steg är en skärm för dem under *Ord jag vill kunna*.
- Appen kan inte ta emot ordposter som fil. Nya ord kommer alltid med en ny version av appen.
