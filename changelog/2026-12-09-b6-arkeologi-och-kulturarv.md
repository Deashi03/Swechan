## Osläppt – 2026-12-09: etapp B6 + B7, Arkeologi & kulturarv (R04-A05) enligt standard 2

Alla 42 moduler i *Arkeologi & kulturarv* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var omkring 1 290 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Arkeologins metoder* (260 fel) och *Fornlämningar* (211 fel)
  - *Historiska föremål* (210 fel) och *Museer & samlingar* (137 fel)
  - *Byggnadshistoria* (306 fel) och *Historisk forskning* (162 fel)
- **Betydelser (K3/K4):** alla ägda poster är inventerade mot SO, och omkring 30 vanliga betydelser är nya, till exempel *begrava* (täcka över), *plöja igenom* (läsa), *rasa* (storm, arg person), *dyrka* (tycka mycket om), *vittra* (känna lukt), *smida planer*, *ställa ut* (en räkning), *deponera* (sopor), *repatriering* (människor reser hem, visas först), *konservering* (mat), *på vid gavel*, *panel* (paneldebatt, solpanel), *portal* (webbportal), *underhåll* (underhållsbidrag), *socialt kitt*, *romansk* (språk), *kvarlevor*, *nutid* (presens), *föregå med gott exempel*, *revidera* (räkenskaper). `coreSense`: *smida*.
- **Förklaringar, beskrivningar och fakta:** alla B2+-betydelser har användningsuppgift och ett andra exempel, alla beskrivningar säger vad eleven lär sig, och alla fakta har strukturerade källor (Riksantikvarieämbetet, kulturmiljölagen, NE, museer). Lagar, antal byggnadsminnen och världsarv har `recheck: "årligen"`.
- **B7, rättat:**
  - Fornfynd: man får inte alltid behålla ett fynd, men fynd som hör till en fornlämning eller innehåller till exempel guld eller silver ska anmälas. Kol 14 försvinner långsamt efter att växten dött.
  - Brandgravar var vanligast under yngre bronsåldern. Runslingan *brukar* läsas från huvudet till svansen. Adam av Bremen skrev om guld *och* gudabilder. Fornborgens *vall* har rasat. ”Det största hotet kommer från naturen” → ”även naturen kan skada fornlämningarna”; skyddsområdet heter fornlämningsområde.
  - Guld och silver ”förstörs nästan inte i jorden”. Trä förmultnar i jorden (blött trä bevaras i myr). Häleri: det är olagligt att sälja något man *vet* är stöldgods. Nazisternas konstplundring började 1938; Washingtonprinciperna är inte lag (”bör” i stället för ”måste”).
  - Kryptan i Lund är mer än 900 år (invigd 1123). Spåntak stryks med tjära. Gobeläng kommer av färgarfamiljen Gobelin. Kina slott är ett lustslott. Göteborg hade en befästning. Stockholms blodbad: omkring 80 avrättade (NE: 80–100).
  - Japanska: förklaringar som inte sa samma sak som svenskan (*tornspira*, *klockstapel*, *gotisk*, *funktionalism*, *esplanad*, *byggnadsminne* m.fl.), trasig furigana i *masugn*.
- **Animationer (K10):** 23 befintliga bilder har fått rörelse i `archaeologyMethods.ts`, `ancientMonuments.ts`, `historicalObjects.ts`, `museums.ts` och `historicalResearch.ts`. Affischbilderna är oförändrade, så blindtesten gäller.
- **Poster utanför R04:** bara `senseInventory`, kollokationer, andra exempel eller korta förklaringar: *rutnät*, *prov*, *status*, *motiv*, *prägla*, *krönika*, *kurator*, *digital*, *ljuskänslig*, *skanna*.
- **Spärren:** "ord med animation" och "poster med flera betydelser" sjönk när modulerna lämnade äldre-omfånget; registrerat med `--allow-worse`.
