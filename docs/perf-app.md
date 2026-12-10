# Prestanda i hela appen

Mätt 2026-12-10 med `npm run build && npm run perf:app` (scripts/perf-app.mjs): Chromium med iPhone 13-emulering och 4× strypt processor. Kallstarten mäts med tom cache och ett nät som snabb 4G. Varje steg mäts från tryck till att resultatet syns och en bildruta har ritats. Mätning i emulator, inte på riktig iPhone.

| Steg | Tid (ms) | Längsta blockerande uppgift (ms) |
|---|---:|---:|
| Kallstart: första skärmen (tom cache, 4G) | 4477 |  |
| Kallstart: överförda byte | 2826 kB |  |
| Kallstart: hemskärmen klar | 18283 |  |
| Varm start: hemskärmen klar | 1602 |  |
| Hem → Ordbok (första gången) | 27008 | 2110 |
| Ordbok → Hem | 4712 | 4189 |
| Hem → Ordbok (andra gången) | 15751 | 2285 |
| Ordbok: skriv bokstav 1 ("k") | 7866 | 0 |
| Ordbok: skriv bokstav 2 ("kö") | 53 | 0 |
| Ordbok: skriv bokstav 3 ("kök") | 119 | 0 |
| Ordbok: öppna ordpost | 167 | 0 |
| Ordpost → tillbaka till sökningen | 13319 | 2397 |
| Ordbok → Kurser | 6548 | 6275 |
| Kurser → Repetition | 11 | 0 |
| Repetition → Hem | 63 | 0 |
| Hem → Statistik | 35 | 0 |
| Statistik → Inställningar | 36 | 0 |
| Inställningar → Hem | 114 | 0 |
| Öppna modul | 93 | 0 |
| Starta Lär dig orden → första ordkortet med bild | 376 | 140 |
| Fortsätt → nästa fråga/ordkort med bild | 42 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 59 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 58 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 54 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 66 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 60 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 33 | 0 |
| Fortsätt → nästa fråga/ordkort med bild | 38 | 0 |
| Passmeny → Öppna ordboken | 58 | 0 |
| … Öppna ordboken (blad) | 27 | 0 |
| … Stäng ordboksbladet | 20 | 0 |
| Lämna passet (kryss) → modulsidan | 75 | 0 |

Långa uppgifter (> 50 ms) totalt: 35, längst 7829 ms.
