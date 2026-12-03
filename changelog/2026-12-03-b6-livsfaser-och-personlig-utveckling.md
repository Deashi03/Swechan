## Osläppt – 2026-12-03: etapp B6, Livsfaser & personlig utveckling (R02-A06) enligt standard 2

Alla 42 befintliga moduler i *Livsfaser & personlig utveckling* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 548 kontraktsfel, och alla är rättade. Överämnet låg först i region 2-trådens lista och togs över av tråd A.

- **Ämnesgrupper:**
  - *Barndom & ungdom* och *Vuxenliv* (461 fel)
  - *Åldrande* och *Lärande & färdigheter* (559 fel)
  - *Identitet & värderingar* och *Livets motgångar* (528 fel)
- **Betydelser (K3/K4):** omkring 540 ordposter är inventerade mot SO, och 68 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *medelålder* (genomsnittsålder), *skjuta i höjden* (om priser), *vägskäl*, *mognad* (om frukt), *försörja* (med el eller vatten), *ekorrhjul* (i en bur)
  - *skröplig* (om en sak), *omställning* (i samhället), *isolerad* (värme, ström), *facit* (resultat), *miss* (i sport), *gå framåt* (röra sig; visas först)
  - *bära med sig* och *krossad* (visas först), *tro på* (lita på), *respektera* (följa en regel), *moral* (kampvilja), *inkludera* (priset inkluderar)
- **Förklaringar (K5–K7):** omkring 235 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 200 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *allmän pension*/*garantipension*/*tjänstepension*, *hemtjänst*/*hemsjukvård*, *undersköterska*/*vårdbiträde* och *rutinerad*/*van*/*skicklig*. Sju förväxlingsord som lärs ut först i senare moduler fick en `synonyms`-länk i stället.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. 21 moduler har strukturerade källor, till exempel skollagen (skolmat, skolskjuts, komvux), föräldrabalken och regeringsformen (myndighets- och rösträttsålder), CSN, LAS (provanställning), Kronofogden, Pensionsmyndigheten, socialtjänstlagen (2025:400), diskrimineringslagen, SCB:s medellivslängd, Folkhälsomyndigheten om ensamhet, 1177 och Svenska kyrkans medlemsstatistik.
- **Rättat i lästexterna och förklaringarna:**
  - Pensionsbeskedet (det orange kuvertet) visar intjänad pension, inte en prognos; prognosen togs bort 2018.
  - Ensamhet är störst bland de yngsta och de allra äldsta, inte bara bland äldre.
  - Färdtjänst söker man hos kommunen eller regionen.
  - *klimakterium*: sista mens vid ungefär 50 år; *värmevallning* är ett vanligt (inte "det vanligaste") besvär; IVF: upp till tre försök.
  - En obelagd uppgift om lönedag den 25:e är struken.
- **Animationer (K10):** 177 befintliga bilder har fått rörelse i `childhood.ts`, `adulthood.ts`, `ageing.ts`, `learning.ts`, `identity.ts` och `setbacks.ts`. Affischbilderna är exakt desamma som förut, så alla blindtest gäller fortfarande.
- **Spärren:** "ord med animation" (126 → 125) och "poster med flera betydelser" (722 → 702) räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sex mått blev bättre, till exempel "abstrakt B1 utan förklaring" (1 218 → 1 019) och "verb och processord utan animation" (2 737 → 2 528).
