## Osläppt – 2026-12-02: etapp B6, Handel & vardagstjänster (R01-A05) enligt standard 2

Femte etappen i B6. Alla 42 befintliga moduler i *Handel & vardagstjänster* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 125 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Livsmedelsbutiken* och *Pengar & betalning* (332 fel)
  - *Butiker & köpcentrum* och *Köp på internet* (367 fel)
  - *Post & paket* och *Vardagliga tjänster* (426 fel)
- **Betydelser (K3/K4):** omkring 580 ordposter är inventerade mot SO, och 68 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *avdelning* (på sjukhus), *kassa* (en förenings pengar), *slant* (ganska mycket pengar), *matkasse* (kassen från affären visas nu först)
  - *slå in* (krossa, bli sant), *plåster* (på såren), *omdöme* (förmåga), *frakt* (last), *spåra* (djur), *lura* (finnas gömd)
  - *posta* (på nätet), *övervikt* (kropp), *behörig* (skola), *gå ur* (om en fläck), *utlämning* (av brottsling)
- **Förklaringar (K5–K7):** omkring 145 B2-betydelser har fått kollokationer och ett andra exempel, och 66 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *moms*/*exklusive*, *recensera*/*betygsätta*/*kundomdöme*, *bedrägeri*/*bluff*/*nätfiske* och *porto*/*portokod*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. 17 moduler har strukturerade källor (kontrollerade 2026-12-02, `recheck: "årligen"`), till exempel prisinformationslagen och öresavrundning, konsumentköplagen (reklamation inom tre år), distansavtalslagen (14 dagars ångerrätt), Riksbankens betalningsrapport, påminnelse- och inkassoavgifter, PostNords porto och paketregler, rotavdraget (Skatteverket), elsäkerhetslagen och bibliotekslagen.
- **Rättat i lästexterna:**
  - "Tiokronan är guldfärgad" var ofullständigt: femkronan är också av nordiskt guld.
  - "Nästan alla betalar med kort" → "de flesta" (5 % betalade kontant vid senaste köpet).
  - Ångerrätt: lagen kräver inte att varan är oanvänd; det står nu som butikens villkor.
  - PostNords hanteringsavgift (75 kr → 100 eller 175 kr) är struken, ett varubrev till Japan går nu inom Sverige (varubrev är bara inrikes), lägenhetsnummer 1102 betyder en trappa upp, och ARN kostar en liten avgift.
  - Påståenden utan källa (prisnivån i Sverige, att nästan inga postkontor finns kvar, liggetider och leveranstider) är omskrivna.
  - Ett mobilnummer som kunde vara verkligt är bytt mot ett nummer ur PTS serie för fiktion.
- **Animationer (K10):** 146 befintliga verbbilder har fått rörelse i `shopping.ts`, `money.ts`, `stores.ts`, `online.ts`, `post.ts` och `services.ts`. Inga bilder med blindtest är ändrade, och affischbilderna är exakt desamma som förut.
- **Spärren:** "ord med animation" (475 → 474) och "poster med flera betydelser" (888 → 866) räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex mått blev bättre, till exempel "verb och processord utan animation" (3 165 → 2 989) och "B2+ med ett exempel" (7 962 → 7 818).
