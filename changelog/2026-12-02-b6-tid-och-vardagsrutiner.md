## Osläppt – 2026-12-02: etapp B6, Tid & vardagsrutiner (R01-A04) enligt standard 2

Fjärde etappen i B6. Alla 42 befintliga moduler i *Tid & vardagsrutiner* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 244 kontraktsfel, och alla är rättade. Etappen gjordes samtidigt som fem andra trådar arbetade med R02–R06 (produktägarens beslut 2026-12-02 att bli klar med B6 på kort tid).

- **Ämnesgrupper:**
  - *Tid & kalender* och *Morgon & kväll* (423 fel)
  - *Planering & ärenden* och *Vanliga vardagsverb* (425 fel)
  - *Mått & mängder* och *Problem i vardagen* (396 fel)
- **Betydelser (K3/K4):** omkring 610 ordposter är inventerade mot SO, och 103 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *gå ut* (ur huset, på kvällen, ut skolan), *gå av* (bussen, om larm), *ta tag i*, *komma ikapp* och *gå förbi* i bokstavlig mening (visas först)
  - *senast* (förra gången), *hålla på* (ett lag), *lämna in* (gå sönder), *lägga sig* (om vinden)
  - *uträtta*, *skjuta upp* (en raket), *komma överens*, *dyka upp* (ur vattnet), *ta hem* (vinna), *gå hem* (bli omtyckt)
  - *tal* (anförande), *räkna ut* (förstå), *kylig* (ovänlig), *svalna* (om intresse), *reda ut*, *ställa upp* (i val)

  *våg* har `coreSense` (vågen man väger på), *samtidigt* har grundbetydelsen som `coreSense`.
- **Förklaringar (K5–K7):** omkring 180 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 100 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *uppskjuten*/*framflyttad*, *dubbelbokad*/*krocka*, *tidsspann*/*varaktighet* och *gigantisk*/*enorm*/*jättestor*. *obligatorisk*, *glömska* och *storhelg* fick en `synonyms`-länk i stället, eftersom förväxlingsordet inte fanns i ordförrådet i alla moduler där betydelsen används.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. Åtta moduler har strukturerade källor, till exempel tidsskillnaden Sverige–Japan och sommartid (SFS 2001:127, NICT), allmänna helgdagar (SFS 1989:253), veckonummer (ISO 8601), midnattssolen i Kiruna (SMHI), svensk mil (SAOL) och Tokyoområdets folkmängd (FN).
- **Rättat i lästexterna:**
  - "Tokyo har tre gånger fler människor än hela Sverige" gällde bara storstadsområdet och säger nu "Tokyo med städerna runt omkring".
  - "Ett riskorn är tre millimeter" → "bara några millimeter".
  - *Veckodagar och månader* sa att första maj "i år" infaller på en torsdag; 2026 är det en fredag. Texten säger nu "förra året" (2025, en torsdag).
- **Animationer (K10):** 254 befintliga verbbilder har fått rörelse i `time.ts`, `routine.ts`, `planning.ts`, `actions.ts`, `measure.ts` och `mishaps.ts`. Ingen av dem hade blindtest, och affischbilderna är exakt desamma som förut (kontrollerat med `posterOf`).
- **Spärren:** "ord med animation" (476 → 475) och "poster med flera betydelser" (906 → 888) räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex mått blev bättre, till exempel "verb och processord utan animation" (3 451 → 3 165), "B2+ med ett exempel" (8 144 → 7 962) och "abstrakt B1 utan förklaring" (1 596 → 1 496).
