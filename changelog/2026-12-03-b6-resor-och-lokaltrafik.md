## Osläppt – 2026-12-03: etapp B6, Resor & lokaltrafik (R01-A06) enligt standard 2

Sjätte etappen i B6. Alla 42 befintliga moduler i *Resor & lokaltrafik* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 065 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Kollektivtrafik* och *Vägbeskrivningar* (333 fel)
  - *Bil & vardagskörning* och *Cykel & gång* (368 fel)
  - *Tåg & långresor* och *Flyg & hotell* (364 fel)
- **Betydelser (K3/K4):** omkring 600 ordposter är inventerade mot SO, och 67 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *komma fram till* (en slutsats), *grönt ljus* (tillåtelse), *avgång* (från ett jobb), *planka* (kopiera), *korsa* (armarna; djur och växter)
  - *motor* (drivande kraft), *broms* (insekten), *parkera* (lägga åt sidan), *krock* (två saker samtidigt), *rostig* (inte övad)
  - *bagage* (erfarenheter), *plattform* (tjänst på nätet), *terminal* (kortterminal), *turbulens* (oro), *svit* (musikstycke; efter en olycka)
  - *larma* hade två betydelser i samma definition; "ringa polisen" är nu en egen betydelse.
- **Förklaringar (K5–K7):** omkring 125 B2-betydelser har fått kollokationer och ett andra exempel, och 43 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, till exempel *företräde*/*väjningsplikt*/*högerregeln*, *parkeringsbot*/*kontrollavgift*, *dubbdäck*/*vinterdäck*, *cykelöverfart*/*cykelpassage* och *medborgarskap*/*nationalitet*/*visum*/*uppehållstillstånd*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** strängen "Vardagsscen utan faktapåståenden." är borttagen. 16 moduler har strukturerade källor, till exempel SL:s biljettregler, lag (2015:953) om kollektivtrafikresenärers rättigheter, trafikförordningen (högerregeln, övergångsställen, cyklister), vägmärkesförordningen, Polisens regler om cykelhjälm och cykelöverfarter, Transportstyrelsen om handbagage, Migrationsverket och Schengenkodexen om pass och visum, och SCB om län och storstäder.
- **Rättat i lästexterna och förklaringarna:**
  - Gratis resa med barnvagn i Stockholm (gäller inte längre), en tilläggsavgift på 1 500 kronor och "lika pris överallt" kunde inte beläggas och är omskrivna.
  - Svenska rondellskyltar har ingen text "cirkulationsplats"; gågator kan ha viss trafik.
  - Cykling på trottoaren: barn till och med åtta år, inte "till och med det år de fyller åtta".
  - Ingen passkontroll mellan Sverige och Finland gäller inte vid utresa ur Schengen från Helsingfors; texten säger nu det.
  - Det är regionen, inte länet, som ansvarar för sjukvård och kollektivtrafik. Knivar i handbagaget: gränsen 6 cm.
  - Obelagda tider (nattåget "sexton timmar", Uppsala "fyrtio minuter") och "liggvagn med sex bäddar" är omskrivna.
- **Animationer (K10):** 79 befintliga bilder har fått rörelse i `transit.ts`, `nav.ts`, `car.ts`, `bike.ts`, `rail.ts` och `travel.ts`. Inga bilder med blindtest är ändrade, och affischbilderna är exakt desamma som förut.
- **Spärren:** "ord med animation" (474 → 473) och "poster med flera betydelser" (866 → 845) räknas bara för äldre moduler och sjönk därför. Det är registrerat med `--allow-worse`. Sju mått blev bättre, till exempel "verb och processord utan animation" (2 989 → 2 864) och "glosa med två betydelser" (3 → 2).
