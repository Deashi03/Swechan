## Osläppt – 2026-12-02: etapp B6 och B7, Matematikens grunder (R06-A01) enligt standard 2

Alla 42 befintliga moduler i *Matematikens grunder* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 832 kontraktsfel, och alla är rättade. Språkgranskningen B7 är gjord i samma pass.

- **Ämnesgrupper:**
  - *Tal & räkning* och *Bråk & decimaler* (255 fel)
  - *Algebraiska uttryck* och *Geometrins grundformer* (339 fel)
  - *Funktioner & grafer* och *Statistikens grunder* (238 fel)
- **Betydelser (K3/K4):** omkring 320 ordposter är inventerade mot SO, och 51 vanliga betydelser är nya. Vardagsbetydelsen visas först. Exempel:
  - *faktor* (något som påverkar), *kvot* (bestämd del), *division* (i sport), *kolumn* (i en tidning), *ställa upp* (i en match eller ett val), *gå jämnt upp* (om pengar), *gemensam nämnare* (något gemensamt)
  - *kurva* (på vägen), *bryta ut* (krig, brand), *stråle*, *bas* (grund), *olikhet* (skillnad), *parallell* (samtidigt), *storhet* (känd person)
  - *förhållande* (relation), *poäng* (poängen med något, *poänger*), *stämma* (gå till domstol; stämma träff), *stapel* (en hög), *skev* (sned), *median* (i en triangel)

  `coreSense` är satt för *produkt*, *sida*, *bas*, *kvadrat*, *kant* och *stämma*.
- **Förklaringar (K5–K7):** 93 abstrakta B1-ord har fått en kort förklaring, och omkring 150 B2-betydelser har fått kollokationer eller användningsnot och ett andra exempel.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. Omkring 50 strukturerade källor (Skolverket, SI-broschyren, trafikförordningen, Mediemyndigheten, SCB, NE, Språkrådet m.fl.). Ren matematik har `recheck: "aldrig"`, regler och belopp `"årligen"`. Påhittade priser har ingen källa.
- **Animationer (K10):** 26 befintliga bilder har fått rörelse i `numbers.ts`, `fractions.ts`, `algebra.ts`, `functions.ts`, `manualMath.ts` och `manualMathBasics.ts` (bland annat *förenkla*, *bryta ut*, *avrunda uppåt*, *öka*, *minska*, *proportionalitet*). Affischbilderna är exakt desamma, så blindtesten gäller.
- **B7, sakfel:**
  - *exponent*: "gånger sig självt n gånger" gav en faktor för mycket; nu står det hur många gånger talet finns med.
  - *tiopotens* stämde inte för 10; nu "en etta och bara nollor efter".
  - "knappt hälften" om 4/10, "nästan dubbelt så stor" om 1/6 mot 1/10, "varannan siffra är udda", primtal "större än 1".
  - *Frekvens och fördelning*: "om du kastar tusen gånger blir skillnaderna mindre" (skillnaden i antal växer); nu närmar sig varje siffra 17 procent.
  - Hektar är ingen SI-enhet; *kongruent*, *likformig*, *parallelltrapets*, *motstående* och kvartscirklarna i lästexten är rättade.
  - *Urval och population*: populationen är bara vuxna, och den som inte svarar är ingen respondent.
- **B7, figurer och japanska:** Aiko var dotter till Kenta (nu Yuki), och Leo var son i andra familjer i tre moduler (nu Nils eller omskrivet). ケン → ケンジ, アミラ → アミナ, *förtecken* hade svensk text i `defJa`, *spridningsmått* talade om japansk skola, *tvådimensionell* 立方体 → 箱, "2ヘクト" → "2 hekto（200グラム）".
- **Poster i andra överämnens filer:** när en betydelse som lärs ut först i *Matematikens grunder* ligger i en annan moduls ordboksfil är den inventerad och kompletterad där (bland annat *förhållande*, *linjär*, *population*, *spridning*, *division*, *term*, *variabel*, *volym*). Andra betydelser i de posterna är orörda.
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför när modulerna fick standard 2. Det är registrerat med `--allow-worse`, gemensamt för R06-A01–A03 (473 → 398 och 845 → 770, räknat efter R01-A06). Övriga mått blev bättre, bland annat "abstrakt B1 utan förklaring", "B2+ med ett exempel", "beskrivning som bara räknar upp orden" och "verb och processord utan animation".
