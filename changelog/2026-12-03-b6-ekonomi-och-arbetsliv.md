## Osläppt – 2026-12-03: etapp B6, Ekonomi & arbetsliv (R03-A03) enligt standard 2

Alla 42 befintliga moduler i *Ekonomi & arbetsliv* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 311 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Privatekonomi* och *Arbetsplatsens vardag* (428 fel)
  - *Jobbsökande & anställning* och *Företagande* (332 fel)
  - *Marknadsekonomi* och *Banker & investeringar* (551 fel)
- **Betydelser (K3/K4):** omkring 510 ordposter är inventerade mot SO, och 48 vanliga betydelser är nya. Exempel:
  - *spendera* (tid), *lån* (”Tack för lånet!”), *försäkra* (säga säkert; försäkra sig om), *premie* (belöning), *deklaration* (uttalande), *styrka* (glasögon; grupp poliser)
  - *svaghet* (”ha en svaghet för”), *förmån* (”ha förmånen att”), *varsel* (”med kort varsel”, nu först), *locka* (på ett djur), *vinst* (fördel), *gå runt* (gå omkring, nu först), *annonsera* (meddela)
  - *uppgång*/*nedgång* (om solen), *konkurrera* (om personer), *portfölj* (väska), *förfalla* (sluta gälla), *placering* (i en tävling), *investera* (tid, kraft), *valuta* (”få valuta för pengarna”), *fond* (i matlagning)
- **Förklaringar (K5–K7):** omkring 330 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 90 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote` (t.ex. *diversifiera*/*diversifiering*/*riskspridning*, *amortera*/*betala av*).
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla källrader har `{ text, source, checked, recheck }`. Rättat och preciserat:
  - LAS: ”sakliga skäl” (inte ”saklig grund”) sedan 30 juni 2022; särskild visstidsanställning sedan 1 oktober 2022.
  - De nya bolånereglerna från 1 april 2026 (prop. 2025/26:119); ett osäkert lagnamn är struket.
  - Arbetsgivaravgiften 31,42 procent, lägre för vissa grupper (påståendet om ”67 år” är struket).
  - Riksbankens styrränta 2022–2024, barnbidraget till och med kvartalet då barnet fyller 16, insättningsgarantin 1 050 000 kr, apoteksmonopolet avskaffat 2009, pensionsavgiften 18,5 procent och riktåldern 67 år 2026.
  - Rader som bara sa att beloppen eller scenen i texten är påhittade är borttagna, liksom en rad om fördelningen 70/30 som saknade källa.
- **Animationer (K10):** 94 befintliga bilder har fått rörelse i `privateEconomy.ts`, `workplace.ts`, `jobSearch.ts`, `business.ts`, `marketEconomy.ts`, `banking.ts` och `manualEconomy.ts`. Affischbilderna är exakt desamma, så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** betydelser som ägs av R03-A03 men ligger i ordboksfiler för tidigare moduler har fått `senseInventory` och de minsta tillägg som kontraktet kräver: *skuld*, *deklarera*, *styrka*, *svaghet*, *tjänst*, *rykte*, *uppgång*, *nedgång*, *tull*, *sjunka*, *uttag* och *mäklare*.
- **Spärren:** ”ord med animation” och ”poster med flera betydelser” räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget; det är registrerat med `--allow-worse`. Sju andra mått blev bättre.
