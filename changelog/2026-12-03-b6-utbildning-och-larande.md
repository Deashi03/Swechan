## Osläppt – 2026-12-03: etapp B6, Utbildning & lärande (R03-A04) enligt standard 2

Alla 42 befintliga moduler i *Utbildning & lärande* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 280 kontraktsfel, och alla är rättade.

- **Ämnesgrupper:**
  - *Svensk skola* och *Universitet & högskola* (507 fel)
  - *Studieteknik* och *Pedagogik* (288 fel)
  - *Forskning & akademi* och *Utbildningssystem i världen* (474 fel)
- **Betydelser (K3/K4):** omkring 460 ordposter är inventerade mot SO, och 34 vanliga betydelser är nya. Exempel:
  - *upprop* (offentlig uppmaning), *prov* (”på prov”), *registrera sig* (på en webbplats, nu först), *föreläsning* (tillsägelse), *disposition* (förfogande; anlag), *ventilera* (släppa in luft, nu först)
  - *ramsa* (lång rad), *fräscha upp* (göra fräsch, nu först), *gå igenom* (genom ett ställe; bli godkänd), *fördjupa* (göra djupare), *utmana* (ifrågasätta)
  - *teori*/*praktik* (motsatser), *experiment* (pröva något nytt), *observation* (på sjukhus), *mätning* (opinionsmätning), *hoppa av* (lämna ett parti eller land), *klara* (klara sig; tåla), *fuska med*

  *ämne* har `coreSense` (substans).
- **Förklaringar (K5–K7):** omkring 300 B2-betydelser har fått kollokationer och ett andra exempel, och omkring 70 abstrakta B1-ord har fått en kort förklaring. Förväxlingsord förklaras i `usageNote`, t.ex. *antagning*/*urval*, *kursplan*/*ämnesplan*, *tentamen*/*tenta*, *examensarbete*/*exjobb*, *pugga*/*memorera*, *fabricera*/*förfalska*.
- **Beskrivningar:** alla 42 modulbeskrivningar säger nu vad eleven lär sig.
- **Fakta (K9):** alla källrader har `{ text, source, checked, recheck }`. Nytt och rättat:
  - Tioårig grundskola från hösten 2028 (prop. 2024/25:143) och borttagna regler om extra anpassningar från 1 juli 2028 (prop. 2025/26:195), både som faktarader och i förklaringarna till *förskoleklass* och *extra anpassning*.
  - Högskoleprovet: resultatet gäller i åtta år, och det bästa resultatet räknas.
  - PISA ”har i regel gjorts vart tredje år”; tyska skolformer beskrivs utan Hauptschule och Realschule.
  - Forskningsrön med källa: Ebbinghaus glömskekurva, utspridd repetition (Cepeda m.fl. 2006), att testa sig själv (Roediger och Karpicke 2006), formativ bedömning (Black och Wiliam 1998).
  - Rader som bara sa att scenen eller exemplen i texten är påhittade är borttagna.
- **Animationer (K10):** 75 befintliga bilder har fått rörelse i `school.ts`, `university.ts`, `studySkills.ts`, `pedagogy.ts`, `research.ts`, `eduWorld.ts` och `manualEducation.ts`. Affischbilderna är exakt desamma, så blindtestens fingeravtryck är oförändrade.
- **Poster i andra överämnens filer:** betydelser som ägs av R03-A04 men ligger i ordboksfiler för tidigare moduler har fått `senseInventory` och de minsta tillägg som kontraktet kräver, t.ex. *betyg*, *utvecklingssamtal*, *mentor*, *rast*, *referens*, *hoppa av*, *erkänna*, *bemöta*, *gå igenom*, *lägga upp*, *marginal*.
- **Spärren:** ”ord med animation” och ”poster med flera betydelser” räknas bara för äldre moduler och sjönk när modulerna lämnade det omfånget; det är registrerat med `--allow-worse`. Sju andra mått blev bättre.
