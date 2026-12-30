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

## Vad sessionen som får texten gör

1. **Kontrollera att ordet saknas** (`python3 tools/production/exists.py <ord>`). Finns det redan: säg det i svaret och lägg inte in det igen. Finns ordet men inte betydelsen: lägg till betydelsen med `tools/production/addsense.py`.
2. **Skriv ordposten** enligt `CONTENT_GUIDELINES.md` och `docs/PRODUCTION_BRIEF.md`: japanska med furigana, definition på svenska och japanska, exempel, böjning, nivå, och förklaring för B2-ord och svårare. Uppslagsordet ska vara grundformen av det användaren skrev, annars hittar appen inte ordet (se nedan).
3. **Bild** för varje betydelse enligt kvalitetskontraktet (`quality/contract.json`): bild eller animation, med blindtest för symbol- och adjektivbilder. Högst två blindtestomgångar, därefter det manuella spåret.
4. **Textövningar.** Skriv för varje omgång en kort text (80–150 ord) med frågor, där de nya orden används tillsammans med ord ur modulerna under *Klara moduler*. Använd bara ord ur de modulerna och ur det kontrollerade ordförrådet, så att texten går att läsa utan nya okända ord. Hämta modulernas ord ur `src/content/data/modules/`.
5. **Kör kontrollerna** (`npm run validate:content`, `npm run audit:content -- --check`, `npm run content:version`, typecheck, tester, bygge) och släpp en ny version enligt `PROJECT_STATUS.md` → *Release*.

## Vad appen gör när orden har kommit

När ordboken öppnas jämför appen de skickade orden med ordbokens uppslagsord (utan hänsyn till stora och små bokstäver). Ett ord som nu finns läggs i listan *Ord jag vill kunna*, och användaren får ett meddelande. Därifrån lär hon sig det som vilket valt ord som helst. Rader som var japanska eller beskrivningar kan appen inte känna igen; nämn de orden för produktägaren i svaret, så att användaren kan söka upp dem.

## Inte byggt än

- **Textövningarna har ingen egen plats i appen.** Tills den finns läggs texterna i `tools/production/missingWords/texts/<datum>.md` och lämnas till produktägaren som fil. Nästa steg är en skärm för dem under *Ord jag vill kunna*.
- Appen kan inte ta emot ordposter som fil. Nya ord kommer alltid med en ny version av appen.
