## Osläppt – 2026-12-09: etapp B6 + B7, Filosofi & etik (R04-A04) enligt standard 2

Alla 42 moduler i *Filosofi & etik* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var omkring 1 160 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Filosofins grundord* (213 fel) och *Kunskapsteori* (175 fel)
  - *Etik & moral* (158 fel) och *Politisk filosofi* (194 fel)
  - *Medvetande & identitet* (174 fel) och *Existens & verklighet* (245 fel)
- **Betydelser (K3/K4):** alla ägda poster är inventerade mot SO, och omkring 20 vanliga betydelser är nya, till exempel *anständig* (tillräckligt bra), *ge vika* (gå sönder), *fly från rättvisan*, *rädda en straff*, *autonomi* (självstyre för ett område), *anarki* (oordning), *godtycklig* (i matematik), *ta i anspråk*, *uttrycka sitt deltagande*, *materialism* (pengar och saker), *agera lärare*, *av ren beräkning*, *idealism* (höga ideal), *en odödlig sång*.

  `coreSense`: *induktion* (slutledning), *materialism*, *agera*, *beräkning*, *idealism*, *odödlig*.
- **Förklaringar (K5–K7), beskrivningar och fakta:** alla B2+-betydelser har användningsuppgift och ett andra exempel, abstrakta B1-ord har korta förklaringar, alla beskrivningar säger vad eleven lär sig, och alla fakta har strukturerade källor (Augustinus, Descartes, Locke, Hume, Kant, Foot, Thomson, Turing, Searle, Bostrom m.fl.). Rader om påhittade scener är strukna ur `factSources`.
- **B7, rättat:**
  - Deduktion: slutsatsen måste vara sann om premisserna är sanna (man går *ofta* från det allmänna till det särskilda). Sokrates-syllogismen är ett klassiskt exempel som bygger på Aristoteles logik, inte ett citat från honom.
  - ”Jag tänker, alltså är jag” (som i NE). Galilei *sa* att jorden går runt solen.
  - Webers tre legitimitetsgrunder: tradition, lag och karisma (inte ”fria val”). Statens suveränitet skiljs från folkets makt genom fria val.
  - FN-förklaringen: ”lika i värde och rättigheter” (den svenska översättningen). Spårvagnsproblemets brovariant: ”knuffa ner”.
  - Neutral ton: värderande meningar om omfördelning och om ”två läger” i politisk filosofi är omskrivna.
  - *självmedvetenhet* (SO: känner sitt eget värde) i stället för en anglicism. Ljusår är en sträcka, inte en tid (”har rest flera hundra ljusår”). *ond tro* i juridisk mening preciserad.
  - Tillståndsord (*legitimitet*, *suveränitet*, *anarki*, *tyranni*, *maktbalans*, *anspråk*) har fått definitioner som beskriver tillståndet i stället för ”När …”.
- **Animationer (K10/K2):** 31 befintliga bilder har fått rörelse i `manualPhilosophy.ts`, `epistemology.ts`, `ethics.ts`, `politicalPhilosophy.ts` och `consciousness.ts`. Affischbilderna är oförändrade.
- **Poster utanför R04:** bara `senseInventory`, kollokationer, andra exempel eller korta förklaringar för betydelser som R04-A04 lär ut: *tro*, *kollektiv*, *mogna*, *robot*, *nödvändighet*.
- **Spärren:** "ord med animation" och "poster med flera betydelser" sjönk när modulerna lämnade äldre-omfånget; registrerat med `--allow-worse`.
