## Osläppt – 2026-12-03: etapp B6 och B7, Väder & klimat (R05-A02) enligt standard 2

Andra överämnet i region 5. Alla 42 befintliga moduler i *Väder & klimat* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 959 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Vädrets vardagsord* och *Atmosfären* (341 fel)
  - *Nederbörd & moln* och *Extremväder* (309 fel)
  - *Klimatzoner* och *Klimatförändringar* (309 fel)
- **Betydelser (K3/K4):** omkring 350 ordposter är inventerade mot SO, och 60 vanliga betydelser är nya. Exempel:
  - *himmel* (i religion), *skina av glädje*, *uppehåll* (paus, vistelse), *motvind*/*medvind* bildligt, *det skymmer*, *värme* (vänlighet), *blåsa* (lura), *en isande blick*
  - *atmosfär* (stämning), *arbeta för högtryck*, *mättat fett*, *ledning* (i en match), *sväva i ovisshet*, *vakuum* (tomrum)
  - *frågorna haglade*, *singla slant*, *frysa till* av rädsla, *gemensam front*, *en storm av protester*, *länsa* (tömma), *insnöad* bildligt
  - *tropisk natt*, *förstärka* med fler personer, *beräknas komma fram*

  *värme* har fått `coreSense`.
- **Förklaringar (K5–K7):** alla B2-betydelser har kollokationer och ett andra exempel, och ett trettiotal abstrakta B1-ord har fått en kort förklaring. *tromb*/*tornado* och *meteor*/*stjärnfall* är synonymlänkar.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla 42 moduler har strukturerade källor med datum och `recheck` (SMHI, WMO, IPCC AR6, NOAA, JMA, Naturvårdsverket, Skogsstyrelsen, Krisinformation.se m.fl.). Kontrollerade mot källan under arbetet: SMHI:s vindskala, temperaturrekorden (−52,6 °C i Vuoggatjålme 1966, 38 °C i Målilla 1947 och Ultuna 1933), januarinormaler 1991–2020, förbudet mot kvicksilvertermometrar (1993), NOAA:s koldioxidhalt, WMO:s köldrekord på Grönland och utsläppsminskningen sedan 1990 (Naturvårdsverket).
- **Rättat (sakfel):**
  - Kvicksilvertermometrar: "sedan 1990-talet" → från 1993. Albedo för hav: omkring 5–15 %.
  - "Varje snöflinga har sex armar" gäller iskristallerna i flingan (text, fråga och förklaring).
  - SMHI var "den enda" som gör väderprognoser; nu "en myndighet som gör väderprognoser för hela Sverige". Frostvarningen tillskrivs inte längre SMHI.
  - "MSB råder" → "Myndigheterna råder" (MSB heter sedan 2026 Myndigheten för civilt försvar).
  - Okontrollerbara siffror är strukna: årsnederbörden i Stockholm och luftfuktigheten inomhus.
  - Köppen "för drygt hundra år sedan", torrt klimat på "nästan en tredjedel" av landytan, isberg som "bryts av och flyter ut".
- **Språkgranskning (B7):** "påhittad"-raderna är borttagna. Logiska fel i *Soligt och molnigt* (berättaren visste vädret i morgon), *Värme och kyla* och *Vädervarningar* ("en liknande låda"). Japanska som sa något annat än svenskan: *halvöken* (låga träd → låga växter), *byig*, *slita loss*, *singla slant*, *Regn och duggregn* q4 (午後), *Lufttryck* (däck).
- **Animationer (K10/K2):** 108 befintliga verbbilder och processbilder har fått rörelse i `weatherWords.ts`, `atmosphere.ts`, `precipitation.ts`, `extremeWeather.ts`, `climateChange.ts` och `manualWeather.ts` (bland annat *dugga*, *töa*, *mojna*, *konvektion*, *hagla*, *blixtra*, *översvämma*, *växthuseffekt*, *fasa ut*). Affischbilderna är exakt desamma som förut.
- **Poster i andra överämnens filer:** *front*, *kraftig*, *köra fast*, *lufttryck*, *reflektera*, *sträng*, *förbränning*, *trend*, *påverkan*, *osäkerhet*, *återkoppling* fick inventering, förklaring eller ny betydelse i sina ordboksfiler.
- **Spärren:** "ord med animation" och "poster med flera betydelser" räknas bara för äldre moduler och sjönk när R05-A01 och R05-A02 lämnade det omfånget (registrerat med `--allow-worse`). Sju andra mått blev bättre, bland annat "verb och processord utan animation" och "beskrivning som bara räknar upp orden".
