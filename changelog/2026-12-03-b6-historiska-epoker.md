## Osläppt – 2026-12-03: etapp B6 + B7, Historiska epoker (R04-A01) enligt standard 2

Alla 42 moduler i *Historiska epoker* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 387 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Förhistorisk tid* (197 fel) och *Antiken* (244 fel)
  - *Medeltiden* (215 fel) och *Tidigmodern tid* (266 fel)
  - *Revolutioner & industrialisering* (215 fel) och *1900-tal till nutid* (250 fel)
- **Betydelser (K3/K4):** alla ägda poster är inventerade mot SO, och omkring 90 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *gräva* (leta), *tämja*, *härd*, *horn*, *skaft*, *bördig*
  - *tragedi* (olycka), *ruin* (ekonomisk), *tyrann* (person som bestämmer över andra), *laga förfall*, *i uppror*
  - *helgon* (snäll person), *pest* (plåga), *hov* (på häst, egen böjning), *bal* (hö), *karavan* (bilkö)
  - *stånd* (skick, ”i stånd att”), *ena* (”enas om”), *depression* (sjukdom, visas först), *satellit* (måne, lydstat), *beredskap* (jour)

  *klassisk* har `coreSense`. Glosor med två betydelser i samma definition är delade (*aristokrati*, *senat*, *provins*, *tron*, *tragedi*, *barbar*).
- **Förklaringar (K5–K7):** alla B2+-betydelser har kollokationer eller användningsuppgift och ett andra exempel, och de abstrakta B1-orden har en kort förklaring. Där förväxlingsordet inte finns i modulens ordförråd används en synonymlänk (*stadsstat*/*civilisation*, *luthersk*/*protestantisk*, *medfödd*/*instinkt*).
- **Beskrivningar:** alla 42 modulbeskrivningar säger vad eleven lär sig.
- **Fakta (K9):** alla moduler med faktapåståenden har strukturerade källor (`text`, `source`, `checked`, `recheck`). Historiska händelser har `recheck: "aldrig"`, lagar och siffror som ändras `"årligen"`.
- **B7, rättat:**
  - Akropolis och Pnyx är kullar. Senatorernas toga hade lila rand, inte röd. Kristendomsförföljelserna kom i perioder.
  - Frälset var också undersåtar. De sista stora nödåren var 1867–1869. Karantänen var 30 eller 40 dagar (Ragusa 1377).
  - Avlatsbrevet lovade att man skulle slippa en del av straffet för synderna, inte att Gud förlät dem. Luther översatte till folkets modersmål.
  - De flesta kolonier i Afrika och Asien blev fria först på 1900-talet. Versailles byggdes ut från ett mindre slott. Ludvig XIV var kung i 72 år.
  - Självständighetsförklaringen antogs den 4 juli 1776. Napoleon tog makten 1799. Folkskolestadgan 1842 gällde folkskolor i hela landet.
  - Påståendet att strejkbrytare är förbjudna i Sverige var fel och är struket (det saknades också i japanskan). Nationalförsamlingen är en del av Frankrikes parlament.
  - Hesa Fredrik-texten gäller varningssystemet VMA. Avkoloniseringen: mer än 80 tidigare kolonier sedan 1945 (FN).
  - Rasismförklaringen säger att diskriminering är förbjuden. *jude* har en ny definition (folk eller religion).
  - Japanska: Erik = エリック, glosor som avslöjade svaret i frågor flyttade till `usageNote` (*stånd*, *ena*, *laga förfall*, *i uppror*), förklaringar till *torpare* samstämmiga.
- **Animationer (K10):** 48 befintliga bilder har fått rörelse i `prehistory.ts`, `antiquity.ts`, `middleAges.ts`, `earlyModern.ts`, `revolutions.ts`, `modernHistory.ts`, `manualHistory1.ts` och `manualPhilosophy.ts`. Affischbilderna är oförändrade, så inga blindtest påverkas. Elva tillståndsord (*jämlikhet*, *neutralitet*, *beredskap* m.fl.) hade definitioner som började med ”När …” och har fått definitioner som beskriver tillståndet.
- **Poster utanför R04:** för betydelser som R04-moduler lär ut men som ägs av andra moduler är bara `senseInventory`, kollokationer, andra exempel och några nya betydelser tillagda (*mobilisera*, *län*, *ärftlig*, *mässa*, *marknad*, *mästare*, *perspektiv*, *båge*, *röja*, *gjuta*, *offra*, *utesluta*, *myt*).
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget. Det är registrerat med `--allow-worse`. Andra mått blev bättre, till exempel "beskrivning som bara räknar upp orden" och "verb och processord utan animation".
- **Osäkert (till `quality/uncertainties.md`):** sockerransonering i Sverige ”redan 1916”, källnamnet för Myndigheten för civilt försvar (tidigare MSB), medellivslängd ”omkring 30 år” på medeltiden, ”omkring tolv miljoner” i slavhandeln.
