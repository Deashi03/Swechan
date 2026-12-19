# Prestanda i en modul

Mätt 2026-12-19 med `npm run build && npm run perf:module` (scripts/perf-module.mjs): Chromium med iPhone 13-emulering, riktiga tryck och 4× strypt processor, från hemskärmen genom hela modulen till "Modulen är klar!". Animationerna är på. Mätning i emulator, inte på riktig iPhone.

- **Svar** är webbläsarens eget mått från tryck till nästa ritade bildruta (ms).
- **Klar** är tiden tills nästa sak att trycka på finns och en bildruta har ritats (ms).
- **Längsta ruta** är den längsta bildrutan över 50 ms innan sidan blev lugn igen (ms); tom betyder ingen.

| Tryck | Antal | Svar, median | Svar, max | Klar, median | Klar, max | Längsta ruta |
|---|---:|---:|---:|---:|---:|---:|
| Hem: dagens modul | 1 | 72 | 72 | 350 | 350 | 193 |
| Ordkort: Nästa | 36 | 64 | 136 | 65 | 150 | 116 |
| Ordkort: Öva på ordet | 10 | 80 | 160 | 82 | 166 | 138 |
| Flerval: svar | 61 | 56 | 104 | 64 | 114 | 96 |
| Svarsruta: Fortsätt | 100 | 64 | 168 | 80 | 191 | 134 |
| Para ihop: ord | 17 | 32 | 48 | 29 | 50 | 74 |
| Para ihop: betydelse | 12 | 48 | 88 | 49 | 93 | 63 |
| En eller ett: val | 16 | 48 | 72 | 43 | 65 |  |
| Bildval: svar | 6 | 64 | 72 | 63 | 72 | 59 |
| Skriv: Kontrollera | 49 | 48 | 104 | 52 | 127 | 85 |
| Skriv: Jag vet inte | 29 | 64 | 96 | 78 | 112 | 84 |
| Sammanfattning: Vidare till läsningen | 1 | 64 | 64 | 64 | 64 |  |
| Läsning: tryck på ett ord | 1 | 104 | 104 | 205 | 205 | 63 |
| Läsning: stäng ordboken | 1 | 88 | 88 | 110 | 110 |  |
| Läsning: Jag har läst texten | 1 | 56 | 56 | 92 | 92 |  |
| Läsfråga: svar | 5 | 64 | 72 | 63 | 82 |  |
| Läsfråga: Fortsätt | 5 | 56 | 72 | 47 | 59 |  |
| Läsning: Klar med läsningen | 1 | 32 | 32 | 150 | 150 |  |
| Modulen klar: Till stigen | 1 | 56 | 56 | 202 | 202 | 107 |
| Stigen: fliken Hem | 1 | 80 | 80 | 161 | 161 | 83 |

354 tryck: 14 med svar över 100 ms, 106 långa bildrutor, längsta 193 ms, sämsta svar 168 ms.
