# Simulering av repetitionsmotorn

Skriven av `npm run sim:repetition` 2026-12-10. Simulatorn (`src/repetition/sim/`) kör appens egna regler – FSRS, reglerna S2–S4, övningsvalet per färdighet och dagens urval – mot en simulerad elev. Elevens minne är FSRS med standardparametrar (bästa fallet: schemaläggarens modell stämmer), och att skriva ett ord är lite svårare än att känna igen det (sannolikheten × 0,9). Golv 10 kort om dagen.

| Scenario | Repetitioner/dag, första månaden | Repetitioner/dag, sista månaden | Skuld sista månaden (snitt) | Högsta skuld | Kort | Ord som sitter (summa R) | Svåra ord | Skrivövningar | Glömda svar |
|---|---|---|---|---|---|---|---|---|---|
| Modul varannan dag, tak 75 | 22,0 | 68,1 | 6,7 | 27 | 1530 | 1464 | 28 | 33 % | 13 % |
| Modul varje dag, tak 75 | 43,5 | 75,0 | 855,8 | 926 | 3060 | 2822 | 220 | 33 % | 18 % |
| Modul varje dag, tak 25 | 23,6 | 25,0 | 2138,0 | 2363 | 3060 | 2362 | 263 | 39 % | 30 % |
| Två vilodagar i veckan | 16,8 | 46,1 | 30,0 | 108 | 1105 | 1057 | 19 | 32 % | 14 % |
| Slutar med nya ord efter 90 dagar | 23,6 | 25,0 | 724,7 | 1062 | 1530 | 1339 | 314 | 35 % | 28 % |

## Scenarierna

- **Modul varannan dag, tak 75.** Planens normalfall: 17 ord varannan studiedag i ett halvår.
- **Modul varje dag, tak 75.** Den som gör en modul om dagen.
- **Modul varje dag, tak 25.** Standardtaket med en modul om dagen: skulden växer, och det ska synas.
- **Två vilodagar i veckan.** Modul varannan studiedag, ingen repetition lördag och söndag.
- **Slutar med nya ord efter 90 dagar.** Skulden ska krympa när inga nya ord kommer.

## Hur siffrorna läses

- *Skuld* är förfallna kort som inte fick plats under taket den dagen (på vilodagar: alla förfallna).
- *Ord som sitter* är summan av elevens sannolikhet att minnas varje ord den sista dagen.
- *Svåra ord* följer regel S4: minst två "glömt" bland de fem senaste svaren eller fyra glömskor, tills ordet klarats tre gånger i rad.
- Simuleringen är ett bästa fall för minnesmodellen. Verkliga elever avviker; mätpunkterna i varje svar (förutsagt R, stabilitet före, dagar sedan förra) gör att det går att jämföra senare.
