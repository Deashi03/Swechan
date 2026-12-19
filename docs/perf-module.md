# Prestanda i en modul

Mätt 2026-12-19 med `npm run build && npm run perf:module` (scripts/perf-module.mjs): Chromium med iPhone 13-emulering, riktiga tryck och 4× strypt processor, från hemskärmen genom hela modulen till "Modulen är klar!". Animationerna är på. Mätning i emulator, inte på riktig iPhone.

- **Svar** är webbläsarens eget mått från tryck till nästa ritade bildruta (ms).
- **Klar** är tiden tills nästa sak att trycka på finns och en bildruta har ritats (ms).
- **Längsta ruta** är den längsta bildrutan över 50 ms innan sidan blev lugn igen (ms); tom betyder ingen.

| Tryck | Antal | Svar, median | Svar, max | Klar, median | Klar, max | Längsta ruta |
|---|---:|---:|---:|---:|---:|---:|
| Hem: dagens modul | 1 | 136 | 136 | 513 | 513 | 194 |
| Ordkort: Nästa | 36 | 80 | 152 | 78 | 152 | 127 |
| Ordkort: Öva på ordet | 10 | 96 | 176 | 103 | 188 | 163 |
| Flerval: svar | 68 | 72 | 192 | 82 | 233 | 151 |
| Svarsruta: Fortsätt | 106 | 72 | 216 | 97 | 245 | 163 |
| Para ihop: ord | 17 | 32 | 56 | 31 | 53 |  |
| Para ihop: betydelse | 13 | 40 | 56 | 43 | 56 |  |
| En eller ett: val | 16 | 56 | 216 | 61 | 245 | 171 |
| Bildval: svar | 3 | 80 | 88 | 81 | 96 | 68 |
| Skriv: Kontrollera | 49 | 64 | 120 | 67 | 126 | 91 |
| Skriv: Jag vet inte | 29 | 80 | 136 | 94 | 151 | 105 |
| Sammanfattning: Vidare till läsningen | 1 | 72 | 72 | 68 | 68 |  |
| Läsning: tryck på ett ord | 1 | 168 | 168 | 309 | 309 | 95 |
| Läsning: stäng ordboken | 1 | 120 | 120 | 172 | 172 |  |
| Läsning: Jag har läst texten | 1 | 96 | 96 | 245 | 245 |  |
| Läsfråga: svar | 5 | 64 | 96 | 62 | 95 |  |
| Läsfråga: Fortsätt | 5 | 32 | 72 | 34 | 95 |  |
| Läsning: Klar med läsningen | 1 | 32 | 32 | 114 | 114 |  |
| Modulen klar: Till stigen | 1 | 80 | 80 | 257 | 257 | 142 |
| Stigen: fliken Hem | 1 | 104 | 104 | 230 | 230 | 115 |

365 tryck: 42 med svar över 100 ms, 193 långa bildrutor, längsta 194 ms, sämsta svar 216 ms.
