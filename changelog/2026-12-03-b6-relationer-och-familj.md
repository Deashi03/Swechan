## Osläppt – 2026-12-03: etapp B6, Relationer & familj (R02-A04) enligt standard 2

Alla 42 befintliga moduler i *Relationer & familj* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 441 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Familjemedlemmar* och *Vänskap* (540 fel)
  - *Kärlek & partnerskap* och *Föräldraskap & barn* (449 fel)
  - *Högtider & familjehändelser* och *Relationella uttryck* (452 fel)
- **Betydelser (K3/K4):** omkring 640 ordposter är inventerade mot SO, och 73 vanliga betydelser är nya. Vardagsbetydelsen visas först. Exempel:
  - *ärva* (efter ett dödsfall, nu först), *generation* (om teknik), *gäng* (kriminell grupp), *backa upp* (i datorn), *pension* (litet hotell), *såra* (fysiskt); *skvallra* är delad i "berätta" och "prata om andra"
  - *falla för* (luras), *attraktiv* (om plats eller jobb), *förhållande* (villkor), *skilja sig* (vara olik), *lyda* ("texten lyder", med egen böjning), *milstolpe* (stenen vid vägen)
  - *marskalk* (ceremoni, militär grad), *döpa till*, *urna* (valurna), *tips* (fotbollsspel), *gå igenom* (bli godkänd), *guldkant*
- **Förklaringar (K5–K7):** omkring 75 abstrakta B1-ord har fått en kort förklaring. Omkring 215 B2-betydelser har fått kollokationer och en användningsnot med förväxlingsorden, och omkring 220 har fått ett andra exempel.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strukturerade källor bland annat från föräldrabalken, äktenskapsbalken, sambolagen, socialtjänstlagen, lagen (2016:1013) om personnamn och Skatteverket, skollagen och Skolverket (maxtaxa, gymnasieexamen), Försäkringskassan, föräldraledighetslagen, 1177, Socialstyrelsens medicinska födelseregister, Livsmedelsverket, Rikshandboken, SCB:s tidsanvändningsundersökning, Svenska kyrkan, Isof, Nordiska museet och Riksarkivet.
- **Rättat eller struket:**
  - "samboslag" → sambolagen; påståendet att kvinnor friar den 29 februari är struket.
  - Kejsarsnitt "vart sjätte" → "knappt vart femte"; lustgas "vid de flesta förlossningar" → "den vanligaste smärtlindringen".
  - Att man "måste ansöka innan" om föräldrapenning, att *curlingförälder* kommer från Danmark och en datering av *dubbelarbete* är strukna; *välling* och *jollra* har fått försiktigare åldrar.
  - Fasta figurer: Erik var partner till andra än Aiko i fyra lästexter (nu Oskar), och Leo förekom med andra föräldrar i fyra moduler (nu Albin, Olle och Simon).
- **Animationer (K10):** 204 befintliga verb- och processbilder har fått rörelse i `family.ts`, `friends.ts`, `celebrations.ts`, `love.ts`, `parenting.ts`, `familyEvents.ts` och `relationSkills.ts`. Affischbilderna är exakt desamma som förut (kontrollerat med `posterOf`).
- **Betydelser i andra överämnens filer:** kontraktet räknar en betydelse till den modul som först lär ut den. Därför har några poster i filer från andra överämnen fått `senseInventory` eller en kort förklaring för just den betydelsen (till exempel *värk.2*, *sabbatsår*, *backa*, *gå bort.2*, *tåla.2*).
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex andra mått blev bättre.
