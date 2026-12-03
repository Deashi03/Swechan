## Osläppt – 2026-12-03: etapp B6, Hälsa & sjukvård (R02-A02) enligt standard 2

Alla 42 befintliga moduler i *Hälsa & sjukvård* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 728 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Symtom & besvär* och *Vårdbesök* (629 fel)
  - *Sjukdomar & diagnoser* och *Läkemedel & behandling* (597 fel)
  - *Första hjälpen & olyckor* och *Förebyggande hälsa* (502 fel)
- **Betydelser (K3/K4):** 630 ordposter är inventerade mot SO, och 78 vanliga betydelser är nya. Vardagsbetydelsen visas först och den äldre eller fackliga betydelsen har fått etikett. Exempel:
  - *huvudvärk* (problem), *orka med* (stå ut med), *yr* (uppspelt), *mottagning* (mobilsignal, fest), *journal* (loggbok), *flimmer* (skärm)
  - *utbrott* (vulkan, känslor), *kronisk* (ständig), *misstänka* (någon), *trappa ner* (en konflikt), *expediera*
  - *chock* (delad i känsla och medicinsk chock), *bruten* (språk, känsla), *snedsteg* (misstag), *återuppliva* (en tradition), *drunkna* (i arbete), *motionär* (förslag till riksdagen)

  *blåsa* har `coreSense` (på huden).
- **Förklaringar (K5–K7):** omkring 70 abstrakta B1-ord har fått en kort förklaring. Minst 180 B2-betydelser har fått kollokationer och en användningsnot med förväxlingsorden, och 259 har fått ett andra exempel. Trötthetsorden förklaras på en gemensam skala från *hängig* till *utmattad*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strukturerade källor i de flesta modulerna: 1177, Folkhälsomyndigheten, Läkemedelsverket, TLV, Socialstyrelsen, Svenska rådet för HLR, SOS Alarm, MSB, Giftinformationscentralen, Livsmedelsverket, Arbetsmiljöverket samt patientlagen (2014:821), sjuklönelagen, hälso- och sjukvårdsförordningen (vårdgarantin) och tobakslagstiftningen.
- **Rättat eller struket:**
  - 1177-rådgivningen var "gratis"; nu står det att man kan ringa dygnet runt.
  - Sjukskrivning: läkarintyg från dag 8 (inte "pengar från Försäkringskassan efter första veckan").
  - Frikortsbeloppet 2026 och en drunkningssiffra för 2025 är strukna (inte kontrollerade).
  - "alla tog vaccin" → "de flesta vuxna tog vaccin"; flockimmunitet beskrivs som en förhoppning, inte ett uttalat mål.
  - SOS Alarm ägs av staten och SKR; ryggslag gäller spädbarn; varningstriangeln vid trafikfarliga läkemedel finns inte längre.
- **Animationer (K10):** 171 befintliga verb- och processbilder har fått rörelse i `symptoms.ts`, `care.ts`, `disease.ts`, `medicine.ts`, `firstaid.ts` och `prevention.ts`. Affischbilderna är exakt desamma som förut (kontrollerat med `posterOf`).
- **Förväxlingslänkar:** åtta länkar i `confusableWith` pekade på ord som inte finns i modulens ordförråd och är borttagna (till exempel *remiss*–*förnyad bedömning*, *BMI*–*fetma*, *egentid*–*andrum*). Den senare modulen förklarar i flera fall skillnaden själv.
- **Spärren:** "ord med animation" (474 → 473) och "poster med flera betydelser" (866 → 858) räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex andra mått blev bättre, till exempel "B2+ förväxlingsord som inte nämns" (2 021 → 1 597) och "verb och processord utan animation" (2 989 → 2 788) (siffrorna inkluderar main vid sammanslagningen).
