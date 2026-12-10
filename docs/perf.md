# Prestanda i övningsflödet

Mätt 2026-12-10 med `npm run build && npm run perf` (scripts/perf.mjs): Chromium med iPhone 13-emulering och
6× strypt processor, ungefär en äldre telefon. Tiden räknas i sidan från tryck till bildrutan efter
att gränssnittet ändrats. Det är en mätning i emulator, inte på en riktig iPhone.

| Steg | Antal | Median (ms) | 95:e percentil (ms) | Längst (ms) |
|---|---:|---:|---:|---:|
| Svar → återkoppling | 30 | 46 | 82 | 85 |
| Fortsätt → nästa fråga | 19 | 55 | 97 | 97 |
| Nästa på ordkortet | 17 | 57 | 184 | 184 |

Långa uppgifter (> 50 ms) under passet: 12 st, längst 242 ms.

Mål (rapporten från japanska appen): återkoppling och nästa fråga inom 100 ms i median på en äldre telefon.
