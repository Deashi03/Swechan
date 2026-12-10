# Prestanda i hela appen

Mätt 2026-12-10 med `npm run build && npm run perf:app` (scripts/perf-app.mjs): Chromium med iPhone 13-emulering och 4× strypt processor. Kallstarten mäts med tom cache och ett nät som snabb 4G. Varje steg mäts från tryck till att resultatet syns och en bildruta har ritats. Mätning i emulator, inte på riktig iPhone.

| Steg | Tid (ms) | Längsta blockerande uppgift (ms) |
|---|---:|---:|
| Kallstart: första skärmen (tom cache, 4G) | 4909 |  |
| Kallstart: överförda byte | 2937 kB |  |
| Kallstart: hemskärmen klar | 5430 |  |
| Varm start: hemskärmen klar | 1225 |  |
| Hem → Ordbok (första gången) | 335 | 233 |
| Ordbok → Hem | 146 | 0 |
| Hem → Ordbok (andra gången) | 98 | 0 |
| Ordbok: skriv bokstav 1 ("k") | 173 | 0 |
| Ordbok: skriv bokstav 2 ("kö") | 145 | 0 |
| Ordbok: skriv bokstav 3 ("kök") | 113 | 0 |
| Ordbok: öppna ordpost | 297 | 0 |
| Ordpost → tillbaka till sökningen | 112 | 77 |
| Ordbok → Kurser | 18 | 0 |
| Kurser → Repetition | 10 | 0 |
| Repetition → Hem | 102 | 0 |
| Hem → Statistik | 45 | 0 |
| Statistik → Inställningar | 47 | 0 |
| Inställningar → Hem | 42 | 0 |
| Öppna modul | 120 | 0 |
| Starta Lär dig orden → första ordkortet med bild | 204 | 135 |
| Fortsätt → nästa fråga/ordkort med bild | 49 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 83 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 61 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 54 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 52 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 37 | 0 |
| Passmeny → Öppna ordboken | 46 | 0 |
| … Öppna ordboken (blad) | 27 | 0 |
| … Stäng ordboksbladet | 19 | 0 |
| Lämna passet (kryss) → modulsidan | 66 | 0 |

Långa uppgifter (> 50 ms) totalt: 26, längst 647 ms.
