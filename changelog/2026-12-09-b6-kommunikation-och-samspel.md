## Osläppt – 2026-12-09: etapp B6, Kommunikation & samspel (R02-A05) enligt standard 2

Alla 42 befintliga moduler i *Kommunikation & samspel* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 606 kontraktsfel, och alla är rättade. Arbetet stod still 3–9 december på grund av användningsgränsen.

- **Ämnesgrupper:**
  - *Samtalets grunder* och *Åsikter & argument* (534 fel)
  - *Artighet & sociala normer* och *Konflikter & försoning* (569 fel)
  - *Icke-verbal kommunikation* och *Samtal på distans* (503 fel)
- **Betydelser (K3/K4):** omkring 570 ordposter är inventerade mot SO, och 74 vanliga betydelser är nya. Vardagsbetydelsen visas först. Exempel:
  - *förresten*, *apropå* ("helt apropå"), *gå över huvudet på* (förbigå chefen), *medge* (tillåta), *hävda* (kräva sin rätt), *belägg* (på tungan), *gå på* (stiga på), *kovändning* (med båt)
  - *informell* (inofficiell), *för all del* ("glöm för all del inte …"), *kritik* (recension), *konkret* (som man kan ta på), *förhandling* (i rätten), *rasera* (riva hus), *mottaglig* (för sjukdom)
  - *bister* (om tider), *monoton* (om arbete), *genomträngande* (om ljud och kyla), *det är upptaget* (toaletten), *hålla inne* (lön), *lyssna av* (läkaren), *tagga* (graffiti), *snarast* (snarare)
- **Förklaringar (K5–K7):** omkring 170 abstrakta B1-ord har fått en kort förklaring. Omkring 250 B2-betydelser har fått kollokationer och en användningsnot med förväxlingsorden, och omkring 245 har fått ett andra exempel.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. Strukturerade källor: Nationalencyklopedin (du-reformen och Bror Rexed 1967, *Sju sorters kakor* 1945), Sveriges Kungahus (tilltal), Livsmedelsverket och EFSA (koffein), 1177 (sömnråd), Icehotel och NIX-Telefon (Konsumentverket). Generaliseringar som "I Sverige är ögonkontakt viktigt" är omskrivna ("Många svenskar tycker att …").
- **Rättat:**
  - Fasta figurer: Erik var kollega, chef, vän eller Saras bror i nio lästexter (nu Jonas, Johan eller Anders); där en sambo behövs är det Erik.
  - *titel* hade `order` bara på betydelse 3, som därför visades först.
  - En exempelmening under *för all del* hörde till betydelse 2 och är flyttad.
- **Animationer (K10):** 225 befintliga verb- och processbilder har fått rörelse i `conversation.ts`, `opinions.ts`, `politeness.ts`, `conflicts.ts`, `nonverbal.ts` och `remoteTalk.ts`. Affischbilderna är exakt desamma som förut (kontrollerat med `posterOf`).
- **Betydelser i andra överämnens filer:** några poster i filer från andra överämnen har fått `senseInventory` eller en kort förklaring för just den betydelse som R02-A05 äger (till exempel *motivera.2*, *väga*, *undersökning*, *ytlig.2*, *fikarast*, *gäll.2*, *reagera.2*).
- **Spärren:** "poster med flera betydelser" räknas bara för äldre moduler och sjönk därför (registrerat med `--allow-worse`). Åtta andra mått blev bättre, bland annat "glosa med två betydelser".
