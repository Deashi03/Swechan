## Osläppt – 2026-12-03: etapp B6 och B7, Djurvärlden (R05-A03) enligt standard 2

Tredje överämnet i region 5. Alla 42 befintliga moduler i *Djurvärlden* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 102 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass.

- **Ämnesgrupper:**
  - *Däggdjur* och *Fåglar* (395 fel)
  - *Fiskar & vattenlevande djur* och *Insekter & andra ryggradslösa* (352 fel)
  - *Kräldjur & groddjur* och *Djurens beteenden* (355 fel)
- **Betydelser (K3/K4):** omkring 480 ordposter är inventerade mot SO, och 118 vanliga betydelser är nya. Många djurnamn har fått sina bildliga betydelser. Exempel:
  - *en gammal räv*, *tass* (hand), *råtta* (förrädare), *mullvad* (spion), *marsvin* (försöksperson), *tumlare* (torktumlare, visas först), *unge* (barn), *lya* (bostad), *gök* (person)
  - *håll näbben*, *hökar och duvor*, *vara i knipa*, *ruva på en plan*, *när barnen lämnat boet*, *kvittra*/*kraxa*/*snattra* om människor
  - *rom* (fiskägg och drycken skilda), *spö*, *bete*, *stim*, *haj* (skicklig person), *drottning*, *svärma* (för något), *parasit*, *larv*
  - *groda* (fel i tal), *padda* (surfplatta), *dinosaurie* bildligt, *ligga på lur*, *sluka* en bok, *revir* om människor, *uppvaktning* på födelsedagar, *yla* om vinden, *spinna vidare på*

  *drottning* har fått `coreSense`.
- **Förklaringar (K5–K7):** alla B2-betydelser har kollokationer och ett andra exempel; abstrakta B1-ord har korta förklaringar.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla 42 moduler har strukturerade källor med datum och `recheck`. Kontrollerade mot källan under arbetet: björnstammen (omkring 2 450 hösten 2023) och vargstammen (omkring 355 vintern 2025/26, Naturvårdsverket), viltolyckor 2025, myskoxarna i Härjedalen, havsörnen, tranorna vid Hornborgasjön, Sveriges 6 kräldjur och 13 groddjur (SLU Artdatabanken), fridlysningen av grod- och kräldjur (Naturvårdsverket), krokodildjurens antal och temperaturberoende kön, mördarsnigeln (Helsingborg 1975), vildbin och humlor, flodkräftan och kräftpesten (HaV), blåmusslan (rödlistan 2025).
- **Rättat (sakfel):**
  - björnarna "ungefär 2 500" → "över 2 000"; "flera miljoner fåglar" vid Falsterbo → tusentals på en dag
  - valar har ett eller två blåshål; pilgrimsfalken är snabbast när den störtdyker; svalor bygger inne i ladugårdar
  - krokodildjur: knappt trettio arter, de flesta i tropiska länder; havssköldpaddans ägg kläcks efter ungefär två månader
  - ekoxens "horn" är käkar; tjäderhanen (inte tjädern) är svart
- **Språkgranskning (B7):**
  - Fasta figurer: Aiko och Erik är gifta (två moduler sa annat), Leo var Hassans son (nu Adam) och ringer sin faster, inte moster.
  - Adam tar inte längre upp den fridlysta grodan; en gök som gal i april är en tupp.
  - Frågor och svarsalternativ som inte stämde med texten (rödhaken på hösten, "tallen" i revirfrågan).
  - Svenska konstruktioner i japanska definitioner ligger nu i `usageNote`.
- **Animationer (K10/K2):** 82 befintliga verbbilder har fått rörelse i `mammals.ts`, `birds.ts`, `aquatic.ts`, `invertebrates.ts`, `reptiles.ts` och `animalBehaviour.ts` (bland annat *idissla*, *ruva*, *kvittra*, *ömsa*, *svärma*, *förpuppa sig*, *ringla sig*, *gå i dvala*, *hamstra*, *yla*). Affischbilderna är exakt desamma som förut.
- **Poster i andra överämnens filer:** *fälla*, *anpassning*, *sträcka*, *stjärt*, *tärna*, *vinterkvarter*, *snäcka*, *vandra*, *bläck*, *koloni*, *arbetare*, *spinna*, *drönare*, *fladdra*, *pansar*, *hamstra*, *försvara sig*, *uppvaktning*, *rangordning*, *migration*, *ultraljud*.
- **Krockar med main:** `s.sträcka-verb.3` (skada en muskel) fanns redan på main; R05-A03:s betydelse "dra ut" heter nu `s.sträcka-verb.4` och den dubbla muskelbetydelsen är sammanslagen. Kollokationerna för `s.dominant.2` från R06-A05 är bevarade.
- **Spärren:** "ord med animation" (107 → 96) och "poster med flera betydelser" (652 → 623) sjönk när modulerna lämnade äldre-omfånget (`--allow-worse`). Sex andra mått blev bättre.
