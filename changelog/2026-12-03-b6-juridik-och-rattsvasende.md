## Osläppt – 2026-12-03: etapp B6, Juridik & rättsväsende (R03-A02) enligt standard 2

Alla 42 befintliga moduler i *Juridik & rättsväsende* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 568 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Rättens grunder* och *Brott & straff* (539 fel)
  - *Polis & utredning* och *Domstolar & rättegång* (469 fel)
  - *Civilrätt & vardagsjuridik* och *Myndigheter & förvaltning* (560 fel)
- **Betydelser (K3/K4):** omkring 480 ordposter är inventerade mot SO, och 48 vanliga betydelser är nya. Vardagsbetydelsen visas först där den är vanligast. Exempel:
  - *författning* (grundlag), *förarbete* (förberedelse), *tvingande* (tvingande skäl), *stycke* (musik; sträcka), *kapitel* (tid i livet), *stjäla* (tid, uppmärksamhet), *försök* (experiment), *fånge* (i krig)
  - *berusad* (av en känsla), *förhör* (prov i skolan), *alibi* (ursäkt), *anhålla* (be om), *underlag* (det man står på), *dom* (omdöme), *klient* (dator), *pröva* (försöka), *fälla* (säga), *gripa* (känslor), *tips* (gissning), *klara upp* (om vädret)
  - *jämka* (anpassa), *vräka* (om regn), *avsked* (farväl), *bifall* (applåder), *avvisa* (säga nej till), *obehörig* (om utbildning), *maska* (arbeta långsamt)

  *stycke* har `coreSense` (bit) och *stämning* har `coreSense` (känsla, nu först; domstolsbetydelsen är order 2).
- **Förklaringar (K5–K7):** omkring 420 B2-betydelser har fått kollokationer och ett andra exempel med en annan konstruktion eller situation, och abstrakta B1-ord har fått korta förklaringar (t.ex. *i tjänst*, *advokat*, *bifoga*). Förväxlingsord förklaras i `usageNote` (*anhålla*/*anhållande*, *sekretess*/*sekretessbelagd*/*hemlighålla*, *tillsvidareanställning*, *avslag*) eller med en synonymlänk där ordförrådskontrollen inte tillåter förväxlingsordet (*bevisning*/*evidens*).
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla källrader har `{ text, source, checked, recheck }`. Rader som bara sa att personerna eller reglerna i texten är påhittade är borttagna. Rättat:
  - Fängelse är lägst en månad sedan 1 januari 2026 (prop. 2025/26:34, bet. JuU8), inte fjorton dagar; villkorlig frigivning efter tre fjärdedelar för straff på sex år eller mer.
  - *Brottets rekvisit* hänvisade till fel proposition; rätt är prop. 2025/26:293 (bet. JuU41, i kraft 10 september 2026), och texten säger ”vissa mycket allvarliga brott”.
  - ”Ringa skadegörelse kallas åverkan” → ”ringa skadegörelse (före 2017 kallad åverkan)”; inbrottsstöld gäller sedan 1 mars 2021.
  - Mened står i BrB 15 kap. 1 § och våldsamt motstånd i 17 kap. 5 §; rättsintyg begärs av undersökningsledaren.
  - Förvaltningslagen 38 §: beslut som ”i något väsentligt avseende är oriktiga”, inte ”uppenbart oriktiga”.
  - Rätt till ersättning vid tågförsening gäller vid en timme eller mer (EU 2021/782).
  - En polis som inte är i tjänst *kan* hjälpa till (inte *måste*).
- **Animationer (K10):** 124 befintliga bilder har fått rörelse i `lawBasics.ts`, `crime.ts`, `police.ts`, `courts.ts`, `civilLaw.ts`, `authorities.ts` och `manualLaw.ts`. Affischbilderna är exakt desamma (jämförda med `posterOf` mot main), så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** betydelser som ägs av R03-A02 men ligger i ordboksfiler för tidigare moduler har fått `senseInventory` och de minsta tillägg som kontraktet kräver: *tips*, *misstanke*, *utredning*, *förhöra*, *neka*, *gripa*, *bryta upp*, *klara upp*, *fria*, *uppsägning*, *ogiltig*, *umgänge*, *service*, *skyldig*, *gå före*, *tolka*, *försök*, *återfall*, *förvaltningsrätt* och *grov* (förklaringen kortad till tre meningar).
- **Spärren:** ”ord med animation” och ”poster med flera betydelser” räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget; det är registrerat med `--allow-worse`. Övriga mått blev bättre.
