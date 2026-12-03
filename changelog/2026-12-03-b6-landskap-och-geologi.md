## Osläppt – 2026-12-03: etapp B6 och B7, Landskap & geologi (R05-A01) enligt standard 2

Första överämnet i region 5. Alla 42 befintliga moduler i *Landskap & geologi* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 187 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Landskapets former* och *Bergarter & mineral* (396 fel)
  - *Jordens inre* och *Floder, sjöar & hav* (410 fel)
  - *Is & istider* och *Mark & jordarter* (381 fel)
- **Betydelser (K3/K4):** omkring 360 ordposter är inventerade mot SO, och 71 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *sträcka sig* (efter något med armen), *utsikter* (chanser), *kargt svar*, *kal* (om huvud), *göra halt*, *spränga budgeten*, *med glans*
  - *skikt* (i samhället), *kontinental* (frukost), *kollidera* (om tider), *rinna ut* (tiden), *ebb* (i kassan), *sippra* (om nyheter), *en flod av brev*
  - *dra sig tillbaka* (från ett arbete), *avsätta* (tid och pengar), *grumlig* (oklar), *dränera* (om kraft), *en ras* (djur, egen böjning)

  *flod* och *ström* har fått `coreSense`.
- **Förklaringar (K5–K7):** omkring 260 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 20 abstrakta B1-ord har fått en kort förklaring (*kal*, *lodrät*, *flack*, *stelna*, *grumlig*, *rundad* m.fl.). Förväxlingsord förklaras i `usageNote`, till exempel *tektonisk*/*plattektonik*, *sedimentär*/*avlagring* och *morän*/*osorterad*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla 42 moduler har strukturerade källor med datum och `recheck`. Exempel:
  - Kebnekaise (Tarfala), SCB:s 267 570 öar, Falu gruva (Stora stöten 1687, världsarv 2001), Kiirunavaara
  - vattenkraftens andel, nationalälvarna (miljöbalken 4 kap. 6 §), JMA:s övervakning av vulkaner
  - Storglaciärens mätserie sedan 1945/46, morän på omkring 75 procent av landytan (SGU), Höga kusten (286 meter, världsarv 2000/2006), Tuveskredet 1977 (SGI)
- **Rättat (sakfel):**
  - *Inlandsisar*: "den äldsta iskärnan" visar inte längre 800 000 år; Beyond EPICA nådde 2025 is som är över 1,2 miljoner år gammal. Texten säger nu "en lång iskärna".
  - *Kristaller och malmer*: Kirunamalmen smälts inte i en masugn vid gruvan; den blir pellets (text, fråga 5 och förklaring).
  - Ett magnitudsteg ger omkring 30 gånger mer *energi*, inte *kraft* (text, fråga och ordpost). Mittatlantiska ryggen är "omkring", inte "över" 16 000 km.
  - Wegener var inte den förste med idén om kontinentaldrift; han blev känd för en hel teori.
  - *basalt*: det är under de stora haven som berggrunden mest är basalt, inte "hela havsbottnen".
- **Språkgranskning (B7):**
  - Figurer med fast roll: Erik var en främling i tre moduler (Yukis kompis, Linas morfar, en bonde i Småland) och heter där nu Nils eller Anders. Skolflickan Mei gick i SFI; nu går hon i skolan.
  - Den påhittade ön "Gråskär" bar namnet på en verklig fyrö i Stockholms skärgård; ön har inget namn längre.
  - Meningar som "Yuki är en påhittad student" är borttagna ur lästexterna, och raderna "X är påhittade personer" följde inte med när fakta blev strukturerade. Detta gäller hela region 5.
  - Japanska som sa mer än svenskan: *litosfär*, *magnitud*, *pyroklastiskt flöde*, *flod* (tidvatten), *magma*, *i lä*.
  - Frågeförklaringar som inte citerade texten ordagrant (*Vattenfall och forsar* q3, *Permafrost* q3).
- **Animationer (K10/K2):** 50 befintliga verbbilder har fått rörelse i `landforms.ts`, `rocksMinerals.ts`, `earthInterior.ts`, `watersSeas.ts`, `iceAges.ts`, `soils.ts` och `manualLandscape.ts` (bland annat *slingra sig*, *kollidera*, *subduktion*, *forsa*, *kalva*, *landhöjning*, *frostsprängning*). Affischbilderna är exakt desamma som förut.
- **Poster i andra överämnens filer:** några betydelser som R05-A01 äger ligger i ordboksfiler för andra moduler och fick inventering, ordning eller ny betydelse där: *mantel*, *glida isär*, *källa*, *mynning*, *slingra sig*, *platå*, *tryck*, *mineral*, *glans*, *schakt*, *dra sig tillbaka*, *avsätta*, *frusen*, *urholka*.
- **Spärren:** "ord med animation" (474 → 470) och "poster med flera betydelser" (866 → 849) räknas bara för äldre moduler och sjönk därför när modulerna lämnade det omfånget. Det är registrerat med `--allow-worse`. Sju andra mått blev bättre. Exempel:
  - "B2+ med ett exempel" (7 818 → 7 550)
  - "beskrivning som bara räknar upp orden" (1 303 → 1 261)
  - "verb och processord utan animation" (2 989 → 2 929)
- **Osäkerheter:** fakta är i huvudsak kontrollerade mot agenternas kunskap om källorna, inte hämtade en och en (Tuveskredet: 65 eller 67 hus). *kontinental frukost*, *kargt svar*, *grovkornig* humor och *flack* film bör granskas av en människa. Rörelsen i *skjuta ut* och *smalna av* är inte blindtestad (stillbilden är det).
