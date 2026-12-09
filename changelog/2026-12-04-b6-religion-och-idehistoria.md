## Osläppt – 2026-12-04: etapp B6 + B7, Religion & idéhistoria (R04-A03) enligt standard 2

Alla 42 moduler i *Religion & idéhistoria* har nu `"standard": 2` och uppfyller kvalitetskontraktet. Det var 1 224 kontraktsfel, och alla är rättade. Språkgranskningen B7 gjordes i samma pass, med neutral och saklig ton om alla trosriktningar.

- **Ämnesgrupper:**
  - *Religiösa grundbegrepp* (214 fel) och *Kristendomens historia* (241 fel)
  - *Islamisk historia & kultur* (190 fel) och *Asiatiska religioner* (224 fel)
  - *Judendom & andra traditioner* (180 fel) och *Idéernas historia* (175 fel)
- **Betydelser (K3/K4):** alla ägda poster är inventerade mot SO, och omkring 20 vanliga betydelser är nya, till exempel *uppenbarelse* (plötslig insikt), *legend* (känd person), *välsignelse* (något bra), *mantra* (devis), *ha sitt kors att bära*, *mirakel* (otroligt bra), *spela martyr*, *öken* och *oas* (bildligt), *guvernör* (i en delstat), *slöja* (tunt lager), *novis*, *guru* (expert), *jämvikt* (kroppen), *getto* (i dag, med not om att ordet låter negativt). Användningsnotiser i stället för nya betydelser där SO inte har en egen betydelse (*karma* och *nirvana* i vardagligt tal, *sharia* är inte en enda lagbok, *kastlös*).

  `coreSense`: *tro*, *be*, *församling*, *kors*, *mirakel*, *martyr*, *frälsning*.
- **Förklaringar (K5–K7), beskrivningar och fakta:** alla B2+-betydelser har användningsuppgift och ett andra exempel, abstrakta B1-ord har korta förklaringar (bland andra *islam*, *buddhism*, *harmoni*, *Nya testamentet*), alla beskrivningar säger vad eleven lär sig, och alla faktapåståenden har strukturerade källor. Rader om påhittade personer i texterna är strukna ur `factSources`; antal troende och medlemmar har `recheck: "årligen"`.
- **B7, rättat:**
  - *Treenighet*: ”Gud visar sig på tre sätt” beskrev en modalistisk syn, inte kyrkans lära. Nu: en enda Gud i tre personer (父・子・聖霊, 三つの位格).
  - Uppståndelsen: Jesus lades i en grav, och på tredje dagen var graven tom. Bysantinska riket bestod i nästan tusen år. Kardinalerna är mer än 200. Korstecknet görs med handen.
  - Ramadanfastan börjar före soluppgången (i gryningen). Shiamuslimer bor i bland annat Iran, Irak, Pakistan och Indien. Koranens texter samlades under åren efter Muhammeds död. Islam saknar prästerskap ”i kristen mening”.
  - Buddhisterna anges som flera hundra miljoner (uppskattningarna varierar), hinduerna som omkring 1,1–1,2 miljarder. Neutral not om att många som förr kallades kastlösa i dag använder ett annat namn.
  - Kvinnliga rabbiner finns ”i vissa riktningar”. Afrika: flera tusen folk och omkring två tusen språk. Nåjder fanns i många samiska byar (inte i varje).
  - Svenska kyrkan efter 2000 heter スウェーデン教会 på japanska (国教会 bara om statskyrkan).
  - Japanska läsningar: 既存＝きぞん, 二十歳＝はたち. Evangelisten Markus: exemplet utan namn, eftersom figuren Markus redan heter マルクス.
- **Animationer (K10/K2):** 22 befintliga bilder har fått rörelse i `religionBasics.ts`, `islamHistory.ts`, `asianReligions.ts`, `historyOfIdeas.ts` och `manualPoliticsReligion.ts`. Affischbilderna är oförändrade, så inga blindtest påverkas. *korsfästa* har medvetet ingen animation.
- **Poster utanför R04:** bara `senseInventory`, kollokationer, andra exempel eller korta förklaringar för betydelser som R04-A03 lär ut: *kallelse*, *liknelse*, *ritual*, *bud*, *kommentar*, *lärdom*, *riktning*.
- **Spärren:** "ord med animation" och "poster med flera betydelser" sjönk när modulerna lämnade äldre-omfånget; registrerat med `--allow-worse`. Övriga mått blev bättre.
