## Osläppt – 2026-12-03: etapp B6 och B7, Astronomi & rymd (R06-A06) enligt standard 2

Alla 42 befintliga moduler i *Astronomi & rymd* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 744 kontraktsfel, och alla är rättade. Språkgranskningen B7 är gjord i samma pass.

- **Ämnesgrupper:**
  - *Solens system* och *Himlens rörelser* (320 fel)
  - *Stjärnor* och *Galaxer* (237 fel)
  - *Rymdfart* och *Astronomins metoder* (187 fel)
- **Betydelser (K3/K4):** ordposterna är inventerade mot SO, och omkring 36 vanliga betydelser är nya. Vardagsbetydelsen visas först. Exempel:
  - *stjärna* (känd person), *måne* (kal fläck), *zenit* (höjdpunkt), *korona* (covid-19), *centrum* (stadens centrum), *strimma* (en strimma hopp)
  - *gäststjärna* (gästartist), *chockvåg* (bildligt), *dragkraft* (lockelse), *docka* (leksak), *obemannad*/*bemannad* (personal), *fotavtryck* (spår, klimatavtryck), *återinträde* (på arbetsmarknaden), *plaska ner*, *rikta*
- **Förklaringar (K5–K7):** B2-betydelser har fått kollokationer och ett andra exempel, och abstrakta B1-ord har fått en kort förklaring.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strukturerade källor (NE, SMHI, Rymdstyrelsen, ESA, NASA, NAOJ m.fl.).
- **Animationer (K10):** sex bilder har fått rörelse (*solförmörkelse*, *mörkna*, *tindra*, *stjärnskådning* i `skyMotion.ts`, *återinträde*, *plaska ner* i `spaceflight.ts`). Affischbilderna är exakt desamma.
- **B7, sakfel:**
  - Venus är ljusare än alla stjärnor *på natthimlen*; skottsekunden beskrivs rätt; raketer väger flera tusen ton; ISS syns från Sverige bara ibland; en signal till Mars tar 3–22 minuter; Hubble kretsar på drygt 500 km höjd.
  - Gastrycket håller solen i jämvikt; guld och uran bildas mest när neutronstjärnor krockar; Andromeda närmar sig med omkring 100 km/s (den uppmätta blåförskjutningen motsvarar omkring 300 km/s); Vintergatan är en stavspiralgalax.
- **B7, figurer och japanska:** Aiko är Eriks fru, inte sambo; Leo → Nils och Erik → Johan där rollerna krockade med `quality/characters.json`. Japanska förklaringar som sa något annat än svenskan är rättade.
- **Poster i andra överämnens filer:** betydelser som lärs ut först här är inventerade och kompletterade där (*dragkraft*, *rikta*, *obemannad*, *docka*).
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`.
