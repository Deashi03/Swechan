## Osläppt – 2026-11-28: etapp B6, Kläder & personlig stil (R01-A03) enligt standard 2

Tredje etappen i B6. Alla 42 befintliga moduler i *Kläder & personlig stil* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 249 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Vardagskläder* och *Skor & accessoarer* (297 fel)
  - *Textilier & material* och *Storlek & passform* (464 fel)
  - *Tvätt & klädvård* och *Skönhet & grooming* (488 fel)
- **Betydelser (K3/K4):** omkring 600 ordposter är inventerade mot SO, och 77 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *känga* (kritik), *klack* (supporterklack), *nöta* (öva), *cool* (lugn)
  - *garva* (skratta), *styv* (duktig), *dra en nit*, *tappa tråden*, *matt* (trött)
  - *alpacka* (djuret), *ta in* (förstå), *tajt* (om tid och pengar)
  - *punkt* (skiljetecken), *gå upp* (ur sängen, öka), *spilla* (tid), *skumma* (läsa snabbt), *såpa* (tv-serie)

  *spets* har `coreSense` (den yttersta delen).
- **Förklaringar (K5–K7):** omkring 230 B2-betydelser har fått kollokationer och ett andra exempel, och 70 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *slimmad*/*tajt*/*åtsittande*, *manchester*/*denim*, *skäggstubb*/*orakad* och *tidlös*/*stilig*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. 16 moduler har strukturerade källor. Exempel:
  - lovikkavanten (Lovikka, Pajala kommun)
  - skatten på plastbärkassar, slopad 1 november 2024
  - ull värmer när den är fuktig, dun gör det inte
  - barnstorlek efter längd, jeans i tum
  - mörk kostym och högtidsdräkt (Systembolagets "Avkoda klädkoderna")
  - tvättsymboler (ISO 3758), vattenhårdhet, tvättkapslar och barn (Kemikalieinspektionen), solskydd för barn (1177)
- **Rättat:**
  - *smoking*: "till exempel på kungens fest" → "en stor fest på kvällen" (kungliga middagar kräver i regel frack).
  - *lovikkavante*: definitionen sa att vanten är "av ull från norra Sverige". Nu säger den att vanten kommer från en by i norra Sverige.
- **Animationer (K10):** 78 befintliga verbbilder har fått rörelse i `accessories.ts`, `textiles.ts`, `fit.ts`, `laundry.ts` och `beauty.ts`. Ingen av dem hade blindtest, och affischbilderna är exakt desamma som förut.
- **Spärren:** "ord med animation" (489 → 476) och "poster med flera betydelser" (925 → 900) räknas bara för äldre moduler och sjönk därför när modulerna lämnade det omfånget. Det är registrerat med `--allow-worse`. Sex andra mått blev bättre. Exempel:
  - "abstrakt B1 utan förklaring" (1 666 → 1 596)
  - "B2+ med ett exempel" (8 368 → 8 144)
  - "verb och processord utan animation" (3 565 → 3 451)
