## Osläppt – 2026-12-02: etapp B6, Politik & demokrati (R03-A01) enligt standard 2

Alla 42 befintliga moduler i *Politik & demokrati* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 531 kontraktsfel, och alla är rättade. Arbetet gjordes parallellt med andra överämnen (B6 i sex trådar, produktägarens beslut 2026-12-02).

- **Ämnesgrupper:**
  - *Demokratins grundbegrepp* och *Svensk politik* (528 fel)
  - *Val & folkomröstningar* och *Kommuner & regioner* (471 fel)
  - *Internationell politik* och *Politiska idéer* (532 fel)
- **Betydelser (K3/K4):** omkring 520 ordposter är inventerade mot SO, och 40 vanliga betydelser är nya. Vardagsbetydelsen visas först och den gamla betydelsen har fått etikett. Exempel:
  - *fängsla* (fascinera), *demonstration* (visa hur något fungerar), *utöva* (en sport, ett yrke), *grunda sig på*, *bereda* (göra i ordning)
  - *kandidat* (examen), *kryssa* (i en ruta; med båt), *mandat* (rätt att agera), *ersättare*, *nämnd* (i domstol), *samråd* (i samråd med), *berörd* (känslor), *lägga ned* (tid och arbete)
  - *diplomatisk* (om en person), *utvisa* (i sport), *immunitet* (mot sjukdom), *direktiv* (instruktion, före EU-betydelsen), *häva* (lyfta), *angripa* (med ord), *ockupera* (ta en plats), *liberal* (tolerant), *konservativ* (om en person)
- **Förklaringar (K5–K7):** omkring 400 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 50 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote` (t.ex. *översiktsplan*/*detaljplan*, *valdistrikt*/*valkrets*, *välfärdsstat*/*välfärdssamhälle*, *lokal*/*regional*) eller med en synonymlänk där ordförrådskontrollen inte tillåter förväxlingsordet (*angripa*/*anfalla*, *riksdagsledamot*/*ledamot*, *regeringschef*/*premiärminister*).
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla källrader har `{ text, source, checked, recheck }`. Lagar och siffror kontrolleras årligen, historiska årtal aldrig. Rader som bara sa att personerna i texten är påhittade är borttagna. Exempel på källor: Regeringsformen, Tryckfrihetsförordningen, Vallag (2005:837), Kommunallag (2017:725), PBL, FN-stadgan, Wienkonventionen 1961, lag (2018:1197) om barnkonventionen, val.se, riksdagen.se.
- **Rättat:**
  - Valdeltagandet: ”de senaste gångerna över 80 procent” → ”alla val från 1960 till 2022” (siffran för 2026 är inte kontrollerad).
  - Kommunstyrelsen *anställer* (inte ”utser”) en direktör (KL 7 kap. 1 §).
  - Urfolksraden: riksdagen erkände samerna som urfolk 1977, och regeringsformen nämner det samiska folket (den kallar dem inte urfolk).
  - ”EU-kommissionen har *i regel* ensam rätt att lägga fram lagförslag.”
  - Ingen text påstår något om resultatet av valet 2026.
- **Animationer (K10):** 88 befintliga bilder har fått rörelse i `democracy.ts`, `swedishPolitics.ts`, `elections.ts`, `municipal.ts`, `worldPolitics.ts`, `ideologies.ts`, `manualPoliticsReligion.ts` och `manualEducation.ts`. Affischbilderna är exakt desamma (jämförda med `posterOf` mot main), så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** några betydelser som ägs av R03-A01 ligger i ordboksfiler för tidigare moduler. Där har bara den betydelsen ändrats: `s.ogiltig.2` (*Sedlar och mynt*), `s.spärr.2` (*Tunnelbana och pendeltåg*, förklaringen kortad till tre meningar), `s.jämn.2` (*Vispa och röra*), `e.lokal` (*Salvor och inhalatorer*, ortbetydelsen först), `e.självständighet` (*Självständighet hos unga*) och `s.hållbar.2` (*Hållbarhet och förvaring*).
- **Spärren:** ”ord med animation” (476 → 472) och ”poster med flera betydelser” (906 → 893) räknas bara för äldre moduler och sjönk därför när modulerna lämnade det omfånget. Det är registrerat med `--allow-worse`. Sju andra mått blev bättre, till exempel ”verb och processord utan animation” (3 451 → 3 317) och ”B2+ med ett exempel” (8 144 → 7 771).
