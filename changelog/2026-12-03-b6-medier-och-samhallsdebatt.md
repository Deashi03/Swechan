## Osläppt – 2026-12-03: etapp B6, Medier & samhällsdebatt (R03-A06) enligt standard 2

Alla 42 befintliga moduler i *Medier & samhällsdebatt* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 993 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Nyhetsmedier* och *Källkritik* (330 fel)
  - *Sociala medier* och *Reklam & påverkan* (268 fel)
  - *Debatt & opinion* och *Yttrandefrihet & medierätt* (395 fel)
- **Betydelser (K3/K4):** omkring 320 ordposter är inventerade mot SO, och 37 vanliga betydelser är nya. Vardagsbetydelsen visas först där den är vanligast. Exempel:
  - *komma ut* (gå ut; bli känt), *upplaga* (version av en bok), *aktuell* (”inte aktuellt”), *korrekt* (artig), *vinkla* (ställa snett), *ensidig* (på en sida)
  - *inlägg* (i en debatt; i skon), *följare* (anhängare), *viral* (virus), *drev* (jakt), *moderator* (samtalsledare), *vädja till* (be någon), *lockbete* (för djur), *påverkan* (”under påverkan”)
  - *bärande* (bärande vägg), *felmarginal* (utrymme för misstag), *polariserad* (om ljus), *hot* (fara), *identifiera* (ett problem), *försvarlig* (ganska stor)

  *gilla* har `coreSense` (tycka om) och *läger* har `coreSense`.
- **Förklaringar (K5–K7):** omkring 260 B2-betydelser har fått kollokationer och ett andra exempel, och abstrakta B1-ord har fått korta förklaringar (t.ex. *faktum*, *sanning*, *synlig*, *dialog*). Förväxlingsord förklaras i `usageNote`: *vinkla*/*vinkel*, *polariserad*/*splittring*, *pressfrihet*/*tryckfrihet*, *förtala*/*smutskasta*, *förolämpning*/*kränkande* och *påverkan* (”under påverkan”).
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla källrader har `{ text, source, checked, recheck }`. Fiktionsrader och rader som bara sa ”vardagsscen” är borttagna. Nya källor är bland annat Tryckfrihetsförordningen, YGL, marknadsföringslagen 8–10 §§, radio- och tv-lagen, Mediemyndigheten, Konsumentverket, Tullverket, Medieombudsmannen, Nordicom och SCB:s Partisympatiundersökningen. Rättat: tullen kan stoppa piratkopior i beställda paket, inte i resebagage för eget bruk (EU-förordning 608/2013).
- **Animationer (K10):** 82 befintliga bilder har fått rörelse i `newsMedia.ts`, `sourceCriticism.ts`, `socialMedia.ts`, `advertising.ts`, `debate.ts`, `mediaLaw.ts` och `manualMedia.ts`, och *sprida sig* har fått flaggan för sin befintliga rörelse. Affischbilderna är exakt desamma (jämförda med `posterOf` mot main), så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** betydelser som ägs av R03-A06 men ligger i ordboksfiler för tidigare moduler har fått `senseInventory` och de minsta tillägg som kontraktet kräver: *bilaga*, *uppdatera*, *rapportera*, *beroende* (förklaringen kortad), *i andra hand*, *spåra*, *vinkel*, *utmaning*, *behörighet*, *tilltala*, *inställning*, *räckvidd*, *visning*, *gå framåt* och *replik*.
- **Spärren:** ”ord med animation” och ”poster med flera betydelser” räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget; det är registrerat med `--allow-worse`. Övriga mått blev bättre.
