## Osläppt – 2026-12-03: etapp B6, Städer & offentlig service (R03-A05) enligt standard 2

Alla 42 befintliga moduler i *Städer & offentlig service* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 983 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Stadens platser* och *Offentliga byggnader* (222 fel)
  - *Samhällsservice* och *Bostads- & stadsplanering* (401 fel)
  - *Befolkning & migration* och *Civilsamhälle* (353 fel)
- **Betydelser (K3/K4):** omkring 400 ordposter är inventerade mot SO, och 28 vanliga betydelser är nya. Exempel:
  - *duva* (i politik), *container* (för skräp), *centrum* (”stå i centrum”), *livlig* (om en person; ”livlig fantasi”), *korridor* (studentboende), *samling* (”samling vid bussen”), *väktare* (”demokratins väktare”)
  - *dra in* (dra in magen; dra in pengar; dra in någon i något), *tillgänglighet* (kunna få), *avlösning* (byte av vakt), *återvändsgränd* (bildligt), *rusta upp* (försvar)
  - *utdrag* (ur växter), *anknytning* (samband; telefon), *integration* (av delar), *gåva* (talang), *skänka* (”skänka glädje”), *kör* (”i kör”)

  *centrum* och *förening* har `coreSense` (för *förening* gruppen eller klubben, som nu visas först).
- **Förklaringar (K5–K7):** omkring 230 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 25 abstrakta B1-ord har fått en kort förklaring. Formella ord har fått `register` (*förvärva*, *naturalisering*, *testamentera*).
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen ”Vardagsscen utan faktapåståenden.” är borttagen, och alla källrader har `{ text, source, checked, recheck }`. Rättat:
  - *Medborgarskap*: lästexten sa att man ”sedan 2026 måste visa att man kan svenska”. Nu står det att kraven är hårdare sedan 6 juni 2026 (egen försörjning, hemvisttid minst åtta år för de flesta, kontrollerat hos Migrationsverket); kunskapskravet gick inte att kontrollera och är struket.
  - *rutnät*: rutnätsplaner på 1600-talet och nya stadsplaner efter bränder på 1800-talet (förut ”efter stora bränder på 1600- och 1800-talet”).
  - Passet tar ”några veckor”, inte ”ungefär två veckor”; antalet utlandssvenskar är ”mer än en halv miljon”.
  - Nya källor bland annat för sophämtning och matavfall (2024), Hesa Fredrik (Myndigheten för civilt försvar), PBL-ändringen 1 december 2025, trängselskatt, Nollvisionen, folkbokföring och skattereduktion för gåvor.
- **Japanska:** 借家人 läses nu しゃっかにん, som i resten av materialet.
- **Animationer (K10):** 43 befintliga bilder har fått rörelse i `publicBuildings.ts`, `publicServices.ts`, `urbanPlanning.ts`, `migration.ts` och `civilSociety.ts`. Affischbilderna är exakt desamma, så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** betydelser som ägs av R03-A05 men ligger i ordboksfiler för tidigare moduler har fått `senseInventory` och de minsta tillägg som kontraktet kräver: *stämning*, *föreställning*, *inflyttning*, *utflyttning*, *anknytning* och *förening*.
- **Sammanslagning med main:** R03 och R06 hade lagt till samma betydelse-id med olika innehåll för *vinst*; R06:s ”seger” ligger nu som `s.vinst.4`. För *sätta in*, *gripa* och *styrka* hade två trådar lagt till samma betydelser; en version behölls.
- **Spärren:** ”ord med animation” och ”poster med flera betydelser” räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget; det är registrerat med `--allow-worse`.
