## Osläppt – 2026-12-02: etapp B6 och B7, Avancerad matematik (R06-A02) enligt standard 2

Alla 42 befintliga moduler i *Avancerad matematik* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 787 kontraktsfel, och alla är rättade. Språkgranskningen B7 är gjord i samma pass.

- **Ämnesgrupper:**
  - *Analys & derivata* och *Integraler & differentialekvationer* (205 fel)
  - *Linjär algebra* och *Sannolikhetsteori* (275 fel)
  - *Diskret matematik* och *Matematikens specialområden* (307 fel)
- **Betydelser (K3/K4):** omkring 240 ordposter är inventerade mot SO, och 46 vanliga betydelser är nya. Vardagsbetydelsen visas först. Exempel:
  - *närma sig* (bli mer överens), *studsa* (om ett mejl), *konvergera*/*divergera* (om åsikter), *accelerera* (om en förändring), *nudda vid* ett ämne, *övre*/*undre gräns*
  - *vektor* (smittbärare), *pil* (trädet), *komponent* (del av en helhet), *eliminera* (ta bort helt), *resonans* (gensvar), *rotation* (turordning), *projektion*, *urna* (valurna), *vinst* (seger)
  - *snitt* (genomsnitt, skåra, klädsnitt), *sats* (grammatik, en sats bullar, ta sats), *rot* (ursprung), *förbindelse*, *validera* (biljett, känslor), *mapp* (för papper)

  `coreSense` är satt för *pil*, *träd*, *rot* och *löv*.
- **Förklaringar (K5–K7):** omkring 210 B2-betydelser har fått kollokationer och ett andra exempel, och ett tjugotal abstrakta B1-ord har fått en kort förklaring.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** omkring 90 strukturerade källor. Ren matematik har `recheck: "aldrig"` ("Kontrollräkning (ren matematik)" eller NE), regler och siffror som ändras (registreringsskyltar, Svenska Spel, personnummer, elnätet) `"årligen"`. Kurshänvisningar som "Matematik 3/5" är borttagna, eftersom gymnasiets kurser har bytts ut.
- **Animationer (K10):** 11 befintliga bilder har fått rörelse i `analysis.ts`, `integrals.ts`, `linearAlgebra.ts` och `manualMath.ts` (*närma sig*, *studsa*, *konvergera*, *divergera*, *avgränsa*, *underskatta*, *överskatta*, *subtrahera*, *byta plats*, *transponera*, *varians*). Affischbilderna är exakt desamma.
- **B7, sakfel:**
  - En tangent nuddar kurvan i punkten men kan skära den på andra ställen; andraderivatans villkor gäller där derivatan är noll; integralen är F(övre gräns) − F(undre gräns), inte "större minus mindre värde".
  - *differentialekvation*: det räcker att derivatan finns med (definition, lästext, fråga och japanska).
  - Substitutionsexemplet (3x + 1)² gav inte exakt u²; nu 2x(x² + 1)².
  - Växelström med 50 Hz byter riktning 100 gånger i sekunden, inte 50; Caesarchiffret har 28 förskjutningar i det svenska alfabetet; linjärprogrammering: *om* det finns en bästa lösning finns en i ett hörn; primtalsfaktorisering är svår bara för vissa stora tal.
  - Registreringsskyltar kan sluta med en bokstav sedan 2019; de stora talens lag: andelen hamnar *oftast* närmare 50 %.
  - Logik: frågor i *Slumpförsök* och *Kombinatorik* följde inte av texten (regeln om disken, Hanas plats).
- **B7, figurer:** Leo var gymnasieson, klasskompis, apputvecklare och lillebror i fyra moduler (nu Nils, Oskar och Olle), Aiko var syster till Emil (nu Ida), Erik var Aikos kompis (nu hennes man). Namn utanför `quality/characters.json` (Kenta, Hana, Mika, Hannah) är bytta.
- **Poster i andra överämnens filer:** betydelser som lärs ut först här är inventerade och kompletterade där (*gränsvärde*, *extremvärde*, *avgränsa*, *proportionell*, *pil*, *belopp*, *index*, *element*, *rotation*, *oberoende*, *urna*, *fakultet*, *diskret*, *vinst*, *union*, *träd*, *rot*, *löv*, *munk*, *noggrannhet*, *knäcka*).
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför när modulerna fick standard 2. Det är registrerat med `--allow-worse`, gemensamt för R06-A01–A03 (473 → 398 och 845 → 770, räknat efter R01-A06). Övriga mått blev bättre, bland annat "abstrakt B1 utan förklaring", "B2+ med ett exempel", "beskrivning som bara räknar upp orden" och "verb och processord utan animation".
