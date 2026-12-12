# Arkitektur

Swechan är en **local-first, statisk PWA**. All logik körs i webbläsaren, allt innehåll levereras med appen som validerad JSON, och användardata lagras i IndexedDB. Det finns ingen server och inget konto i v0.1.

## Teknikval (och varför)

| Val | Motivering |
|---|---|
| React 19 + TypeScript + Vite | Specens rekommendation; snabb utveckling, starka typer, statiskt bygge. |
| Egen hash-router (`src/ui/app/router.ts`, ~80 rader) | Fungerar på GitHub Pages utan server-rewrites; undviker ett beroende. |
| Vanlig CSS med designtokens (CSS-variabler) | Tailwind gav ingen tydlig förenkling; alla färger/avstånd/rundningar finns i `src/ui/styles/tokens.css`. |
| Dexie 4 (IndexedDB) | Välunderhållen, transaktioner, schemaversioner med migreringar, `useLiveQuery` för reaktiv UI. |
| Zod 3 | Runtime-validering av innehåll och importerade säkerhetskopior. |
| ts-fsrs 5 | Etablerad, välunderhållen FSRS-implementation (MIT). Ingen egen minnesalgoritm. |
| Vitest + Testing Library + fake-indexeddb | Tester av logik, tjänster mot riktig IndexedDB-emulering och komponenter. |
| Playwright (globalt installerad) | E2E-test av acceptansflödet (`scripts/e2e-smoke.mjs`). |

## System och kataloger

```
src/
  config/appConfig.ts     Konfiguration: streak-regler, sessionsstorlek, FSRS-parametrar, länkar
  lib/                    date (studiedatum/tidszoner), random (seedad PRNG), clock (injicerbar "nu")
  content/                CONTENT SYSTEM
    data/                   ← allt undervisningsinnehåll (JSON)
    schema.ts               Zod-scheman = innehållsformatet
    repository.ts           laddning, validering, index (getContent())
    furigana.ts             {漢字|かんじ}-markering, parsning, kvalitetskontroll
    morphology.ts           böjningsformer från lagrade tabeller, tokenisering
    validateContent.ts      utvecklarverktyg: kvalitetskontroller
    vocabularyCheck.ts      kontrollerat ordförråd (grundord + förkunskaper + inlärningsordning)
  dictionary/             DICTIONARY SYSTEM: sökindex, global sökning, textsegmentering
  learning/               LEARNING ENGINE
    exercises/              övningstyper: generatorer + standardiserat resultatformat
    answerCheck.ts          svarskontroll (å/ä/ö strikt, blanksteg/versaler tillåtna)
    learnPlan.ts            steg 1-plan, framsteg, vilka kunskapsdimensioner ett ord får
    knowledge.ts            kunskapsnivåer, svåra ord, sammanblandade ord
    placement.ts            nivåtestets poängsättning
  repetition/             REPETITION ENGINE
    scheduler.ts            utbytbart Scheduler-gränssnitt
    fsrsScheduler.ts        FSRS-implementation (ts-fsrs)
    selection.ts            urval för daglig repetition (ren funktion)
    reviewService.ts        kort skapas/uppdateras, händelselogg
  daily/                  DAILY SESSION SYSTEM (dagens plan, avslut, repetitionsskuld)
  streak/                 STREAK SYSTEM (ren logik + tunn lagringstjänst)
  modules/                modulprogression (3 steg) och personliga ord
  conversation/           CONVERSATION SYSTEM: promptgenerator + provider-adapter
  audio/                  talsyntes bakom SpeechService-gränssnitt
  feedback/               FEEDBACK SYSTEM: händelsebuss (answer_correct, streak_increased …), ljud och firande (fx.ts, sessionFx.ts)
  stats/                  statistik härledd ur användardata
  storage/                Dexie-databas, inställningar, typer, backup (export/import)
  ui/                     UI SYSTEM: app (router, hooks), components, dictionary, exercises, session (övningsram, meny, sammanfattning), screens, styles
```

### Beroenderiktning

```
ui  ──►  daily / modules / dictionary / conversation / stats / audio / feedback
             │            │
             ▼            ▼
        repetition   learning  ──►  content
             │            │
             └──► storage ◄┘        streak (ren) ◄── streak/streakService ──► storage
```

- **content** beror inte på något annat system. **streak.ts**, **selection.ts**, **learnPlan.ts**, **knowledge.ts**, **promptBuilder.ts** och övningsgeneratorerna är rena funktioner utan lagring eller UI.
- Ingen pedagogisk kod importerar React. UI-komponenter innehåller inga ordlistor eller lektionstexter.
- Pedagogiska system *emitterar* händelser (`feedback/events.ts`); avatar och framtida ljud/animationer *prenumererar*. Inget beror på att en prenumerant finns.

## Viktiga flöden

**Dagens session** (`daily/dailySession.ts`): `ensureDailySession()` körs när Hem öppnas. Den reglerar streaken för passerade dagar, och om dagens post saknas väljs dagens repetitionskort (fryses i posten så att "7/25" överlever omstart). Finns inga tidigare ord markeras repetitionen som klar. När både repetitionen och minst en modul är klara: `markDayCompleted()` → streak + händelser.

**Modul** (`modules/moduleService.ts`): steg 1 sparar sin plan och position efter varje svar. Stegen låses upp i ordning. När alla tre är klara skapas repetitionskort (initialt betyg från prestationen i steg 1) och dagens session meddelas.

**Repetition**: varje svar uppdaterar kortets FSRS-tillstånd och loggar en `ReviewEvent` i samma transaktion som sessionsindexet flyttas fram. Dubbla inskick ignoreras.

**Ordbok under övning**: `DictionarySheetProvider` renderar ett bottom sheet *ovanpå* nuvarande skärm. Skärmen avmonteras aldrig, så svar, inmatning och läsposition finns kvar.

## Arkitekturbeslut (ADR-logg)

1. **Hash-routing** i stället för react-router – statisk hosting utan konfiguration, inget beroende.
2. **Innehåll som JSON + Zod**, inte TS/JSX – validerbart, kan produceras av verktyg/AI och granskas.
3. **Explicita böjningstabeller per ordklass** (ingen regelgenerering) – korrekthet och granskbarhet före bekvämlighet. Alternativa former i `variants`.
4. **Furigana som `{漢字|かんじ}`-markering** – deterministisk, granskningsbar; validatorn underkänner kanji utan läsning. Renderas som `<ruby>`; global av/på via CSS-klass.
5. **FSRS via ts-fsrs, `enable_short_term=false`** – korttidsövning sker i steg 1, FSRS schemalägger i hela dagar. Bakom `Scheduler`-gränssnittet.
6. **Separata kort per kunskapsdimension** (`senseId|meaning/spelling/inflection`) – kortet knyts till *betydelse*, inte uppslagsord.
7. **Passiva ord får bara ett betydelsekort**; aktiva ord får även stavning och (om relevant) böjning.
8. **Dagens repetitionsplan fryses vid dagens början**; nya ord från idag ingår aldrig.
9. **Streak regleras lat** (när appen öppnas), idempotent per datum. Studiedatum = lokal kalenderdag i enhetens tidszon (eller fast zon i inställningar); dagaritmetik på datumsträngar med UTC-middag som ankare → sommartid kan inte påverka.
10. **Användardata refererar innehåll via stabila ID:n**, kopierar aldrig innehåll. Innehållskorrigeringar slår igenom överallt utan migrering.
11. **Innehållet laddas i steg** (v0.1 ivrigt; modulkroppar lat från 0.4; ordboken lat från kvalitetsplanen A4b, 2026-11-19). Startpaketet har appen, modulindexet, bildregistret och *uppslagsdelen* (`src/content/lexicon.ts`: lemma, ordklass, nivå, böjning, glosor, etiketter, taggar och synonymlänkar för varje post, byggd vid bygget som `virtual:swechan-lexicon`). Fulla poster (definitioner, exempel, förklaringar) laddas per ordboksfil, grupperade per ämnesgrupp, med `ContentRepository.ensureSenses()`. `getLex()`/`getLexEntry()` finns alltid; `getSense()`/`getEntry()` först när posten laddats. Skärmar som visar definitioner väntar med `useSensesReady`/`SensesGate`/`EntryGate` (`src/ui/app/useSenses.tsx`); allt laddas i bakgrunden efter start för offline. Tester, verktyg och dev-servern laddar allt direkt (`dictionarySource.ts`); produktionsbygget byter till `dictionarySource.lazy.ts` (alias i `vite.config.ts`), så den lata vägen provas i e2e. Storleksspärr: `npm run bundle:report -- --check`.
12. **Ordbokssökning utan externt bibliotek**: exakt Map + prefix via binärsökning + begränsad delsträngsskanning. Testat med 20 000 syntetiska poster.
13. **Konversation via adapter** (`ConversationProvider`) – v0.1 kopierar prompt till ChatGPT; en framtida inbyggd chatt implementerar samma gränssnitt.
14. **Kontrollerat ordförråd som automatisk kvalitetskontroll** (0.2) – `content/vocabularyCheck.ts` + `data/core/coreVocabulary.json`. Grundord känns igen med suffixregler (bara en QA-heuristik), målord via lagrade former. Testet `vocabularyCheck.test.ts` underkänner bygget om en text använder okända ord.
16. **Designsystem "Fjord"** (0.3) – alla färger/typografi/former som tokens; Manrope självhostad för offline och integritet (inga anrop till Google).
17. **Jonathan som stabil komponent** (0.3) – avatarens plats, storlek och händelsereaktioner är fasta; bara grafiken byts senare.
18. **Övningar utan auto-avancemang** (0.3) – resultatet visas i en bottenpanel och kräver "Fortsätt"; säkrare (ordboken, läsning av förklaringen) till priset av ett tryck.
19. **Utvecklingsläge** (0.3.1) – `devConfig`: nollställning vid varje versionsbyte (uttryckligt undantag från regel 1 under utvecklingen, med återställningspunkt) och utvecklarverktyg. Klockan har en förskjutning (`setClockOffsetDays`) som alla tjänster använder via `now()`. Stäng av före riktig användning.
20. **Planeringskatalog separat från lektioner** (0.4 fas B) – `planning/catalog/swechan-catalog.v1.json` (produktägarens, auktoritativ) läses av `src/content/catalog/` med egna Zod-scheman. `CatalogIndex` är rena metadata (titel, placering, status, målordsantal); bara lektioner i `ContentRepository` kan startas. Publicerade `m.*`-moduler kopplas till katalogen antingen med verifierad 1:1-länk (`links`) eller kompatibilitetsplacering (`compatibilityPlacements`) i `src/content/data/catalog/publishedMapping.json`. Katalogen laddas lat som egen del.
21. **Kurser-navigering = katalogens menyer** (0.4 fas C) – `Explore.tsx` renderar `CatalogIndex.menuItems()`; sökresultat pagineras (8 per sida). Gamla `categories.json` (`c.*`) används bara för modulschemats `categoryId` och kan tas bort när alla moduler har katalogplacering.
22. **Modulindex + lata lektionskroppar** (0.4 fas D) – `moduleIndex.json` genereras från modulfilerna (en fil per modul vid författande). `getModule` = indexpost (synkront), `loadModuleBody` = hela lektionen (asynkront, cache, retry, validering). Byggkonfigurationen ger varje lektion en egen del. Validatorer/CLI använder `src/content/tooling.ts`.
23. **Innehållsverktyg** (0.4 fas E) – logik i `src/content/tools/` (testbar, aldrig importerad av appen), tunna skript i `scripts/cli/` körda med `vite-node` (följer med Vitest, så inget nytt beroende) så att samma Vite-pipeline (JSON, `import.meta.glob`) gäller som i appen.
24. **Första verifierade katalogkopplingar** (0.4 fas F) – nya moduler skrivs direkt för en katalogpost (titel och ämne från katalogen) och kopplas med `links`; de äldre fem behåller kompatibilitetsplaceringar. Ordboken delas upp per ämne (`dictionary/food.json`), men ett uppslagsord får bara finnas i en post.
25. **0.4-releasen behåller utvecklingsnollställningen** (0.4 fas G) – produktägarens beslut; 0.3.1→0.4.0 nollställer progressionen med återställningspunkt. Beteendet med regeln både på och av testas med en fullständig 0.3.1-datamängd (`src/dev/release04.migration.test.ts`). E2E körs i CI som separat jobb (Playwright 1.63.0, Chromium) som inte blockerar publicering.
26. **Svaret maskeras i återkallningsövningar** (0.5) – `maskAnswer()` ersätter alla former av målordet i japanska texter som visas med omvända val och stavning; en valideringsregel förhindrar att svenska ordet står i `ja`/`defJa`.
27. **Katalogplaceringar bara i ämnesgrupper** (0.5) – kompatibilitetsplaceringar får inte ligga i en kategori med underkategorier, och publicerade + planerade val i en ämnesgrupp är högst åtta (`MAX_MODULES_PER_TOPIC`).
28. **Illustrationer som kod** (0.5) – stilen "Platt": motiv som små SVG-delar med roller (main/accent/accent2/light/line) och valfri egen kulör, renderade till inline-SVG med en palett per område. Inga bildfiler, inga emojis, ingen nätverksåtkomst; ett test kräver unika motiv (från 0.7 behöver inte varje modul ha en bild).
29. **Repo-omfattande kontroller körs en gång** (0.5) – `checkModules` kör innehålls-, ordförråds- och katalogkontrollerna en gång och filtrerar per modul; distraktorvalet cachar glosor per betydelse och betydelselistan per repository (WeakMap), eftersom innehållet är oföränderligt.
30. **Bilder per betydelse** (0.6) – registret `data/images/wordImages.json` (innehåll, inte användardata) läses av `content/images.ts`, som också äger distraktorregeln för bildövningar (`imageDistractorAllowed`: entydig bild, annan visuell grupp, ingen deklarerad förväxling). Illustrationer är SVG-kod i `src/ui/wordArt/` och laddas som egen del; foton ligger i `public/img/words/` och cachas av service workern. Bildövningarna (`image_choice`, `image_pick`) är betydelseövningar – inga nya korttyper.
31. **Kort för borttagna betydelser ignoreras** (0.7) – dagens plan, extrarepetitionen och repetitionsskulden använder bara kort vars `senseId` finns i innehållet (`liveCards()` i `daily/dailySession.ts`). Korten raderas inte (användardata bevaras), så de blir synliga igen om betydelsen återkommer. Moduler utan bild är tillåtna; `art.test.ts` kräver bara unika motiv för de bilder som finns.
32. **Förklaringar för svåra ord** (0.8) – `sense.explanation` (innehåll, inte användardata) visas öppet i `WordIntro` och `EntryView`. Nivån är regelns mått: modulord på B2+ (`needsExplanation`) måste ha en förklaring, som valideras som en definition (kontrollerat ordförråd, furigana, inte en kopia av `defSv`).
33. **Repetitionsurvalet räknar varje kort en gång** (0.8) – `selectReviewCards()` beräknar retrievability och förfallodatum en gång per kort innan sortering (jämförelsefunktionen anropas O(n log n) gånger). Ordningen är oförändrad. `makeAllCardsDue()` skriver om korten med `clear()` + `bulkAdd()` i en transaktion, eftersom `bulkPut` över befintliga nycklar var mycket långsamt i testmiljön.
34. **Ny betydelse på befintlig post i stället för dubblett** (0.8) – en homograf med samma ordklass får en ny `s.<lemma>.<n>` på den befintliga posten (t.ex. `s.spår.2`, järnvägsspår). Betydelsen valideras då också mot ordförrådet i den modul som äger ordboksfilen. Olika ordklasser får egen post med nyckel (`e.halka-noun`, `e.pumpa-verb`).
35. **En visuell motor: Animation_tool-** (0.12) – alla ordbilder framåt är scener från Animation_tool- (en stil, inga licensfrågor, ~1,3 kB per scen). Spelaren är kopierad till `src/ui/anim/` (paket från `npm run anim:package`, egen lat chunk `anim`). Scenerna importeras med `npm run visuals:import <dist/swechan>` till `public/anim/scenes/` och registret `wordVisuals.json`; posterbilden ritas ur scenen (`ScenePoster`) i stället för att skeppa en SVG per ord (5× mindre). `WordImage` visar animationen en gång i ordintroduktionen (`mode="intro"`, ▶ för repris, pausad under reducerad rörelse) och bara posterbilden i bildövningar och stavning (lika villkor för alternativen). Scenfilerna hämtas per modul när modulen öppnas (`prefetchModuleVisuals`) och cachas av service workern. Kodillustrationer och foton finns kvar som reserv tills de ersatts.
36. **Visualiseringsplan per betydelse** (0.12) – `visualPlan.json` anger animation/scen/symbol/ingen för varje betydelse. Ett nytt modulord kräver en rad (validatorn); innehållsrapporten visar hur många modulord som har en färdig visualisering. Planen styr produktionen i Animation_tool- men läses inte av appen.
37. **Två källor för ordbilder: scener och kodillustrationer** (0.13, ändrar ADR 35) – Animation_tool- saknar mallar för stillbilder och kroppsdelar, och sessionen kunde inte pusha dit. Därför: (a) *konkreta saker, kroppsdelar, diagram och symboler* ritas som kodillustrationer i `src/ui/wordArt/` med ett gemensamt kit (`body.ts`, `limbs.ts`, `anatomy.ts`, `organs.ts`, `senses.ts`, `figures.ts`, `medical.ts`; motiven i `bodyMotifs.ts`): en ritning per vy där den del ordet betyder fylls med accentfärgen och pekas ut med en pil, så att besläktade ord bara skiljer sig i markeringen; (b) *handlingar, tillstånd, miner och gester* skrivs som scendata i spelarens eget format i `scripts/scenes/*.scenes.ts` (hjälpfunktioner i `kit.ts`; mall `body`), byggs med `npm run scenes:build -- --out dist/scenes` till samma exportformat som `anim:export` och importeras med `npm run visuals:import dist/scenes`. Scenerna kan flyttas till Animation_tool- oförändrade. Testet `sceneDefs.test.ts` kräver att varje definition tolkas, kompileras utan varningar och stämmer med den skeppade filen. Kodillustrationerna laddas i den lata delen `render` (42 kB gzip efter 0.13) – den bör delas per överämne när nästa område tillkommer.
38. **Ansiktsrigg för ansiktsord** (0.13.1) – ord där ansiktet bär betydelsen visas med en egen rigg (`src/ui/face/rig.ts`): ett stort ansikte som fyller 120×120-rutan och styrs av numeriska parametrar (ögonbrynens höjd, lutning, hopdragning och asymmetri, ögonlock och kisning, blickriktning även uppåt, näsrynkning, näsvingar, leende, snett leende, öppen och rund mun, munbredd, läppbett, trut, tänder, uppblåsta kinder, rodnad, blekhet, gulhet, huvudets lutning, vridning och nickning, skakning, en hand vid mun, näsa, öra, panna, haka eller ögon) och överlägg (sol, lukt, ljud, pratbubbla …). Scenerna är nyckelbilder i `src/content/data/faces/faces.json` (genereras av `npm run faces:build` från `scripts/faces/*.faces.ts`) och registreras som `kind: "face"` i `wordVisuals.json`. Spelaren `AnimatedFace` och data ligger i en egen lat del (`face`, 14 kB gzip); introduktionen spelar en gång med ▶ för repris (pausad under reducerad rörelse), övningar visar posterbilden. Helfigursscenerna används inte längre för ansiktsord.
39. **Illustrationer laddas per område** (0.14) – `render.ts` innehåller bara de ursprungliga motiven. Varje områdes motiv är en egen lat del, styrd av prefixet i motiv-id:t: `kropp.` (bodyMotifs.ts), `familj.` (family.ts), `fest.` (celebrations.ts), `vän.` (friends.ts) och `mat.` (food.ts). `WordImage` anropar `loadMotif(id)` innan bilden ritas, och tester och kontaktark använder `loadAllMotifs()`. `render` gick från 61 till 6,5 kB gzip. Ett nytt område får ett nytt prefix och en ny rad i `GROUPS`. Från 0.15 finns även `kär.` (love.ts) och `livs.` (groceries.ts), och från 0.16 `kök.` (kitchen.ts) och `mål.` (meals.ts), med gemensamma kökshjälpare i `kitchenKit.ts`. Från 0.17 finns `bord.` (dining.ts), `hus.` (housing.ts) och `möb.` (furniture.ts), med gemensamma bostadshjälpare i `homeKit.ts`. Från 0.18 finns `khem.` (homeKitchen.ts), `bad.` (bathroom.ts), `städ.` (cleaning.ts), `bost.` (housingAdmin.ts) och `acc.` (accessories.ts). Från 0.19 finns `tyg.` (textiles.ts), `pass.` (fit.ts), `tvätt.` (laundry.ts), `skön.` (beauty.ts) och `bas.` (basics.ts). Etikettikoner utan text ligger i `labelIcons.ts` (0.18.1). Hjälpare för människor och relationer (figurer, pratbubblor, telefoner, hjärtan …) ligger i `people.ts`, som både `friends.ts` och `love.ts` importerar.
40. **Två stilar för japansk text** (0.15, produktägarens önskemål) – japanska som förklarar ordet som lärs in ska vara lika lätt att läsa som svenskan. *Ordtext* är översättning, definition, exempel, förklaring, användningsnot, grammatiknot, feedback i övningar och ordlistornas glosor. Den använder `ja-word` (block, full storlek, mörk `--c-ja`) eller `ja-gloss` (inline, mörk, halvfet). Där är furiganan större och mörkare (`--c-ja-ruby`). *Instruktioner och gränssnitt* ("Nytt ord", "Vilket ord passar …", "正解") behåller den lilla gråa stilen (`small`/`xsmall muted`). `LangText` tar `jaClassName` för text som kan vara svensk eller japansk. Nya komponenter ska följa samma regel, och ett test i `ExerciseView.test.tsx` vaktar ordintroduktionen och bildövningens feedback.
15. **Förkunskaper styr rekommendationen, inte åtkomsten** (0.2) – `recommendedModule()` föreslår bara moduler vars förkunskaper är klara; moduler låses aldrig.
41. **Bild → ord visar japanskan och spelar animationen en gång** (0.16, produktägarens återkoppling) – I övningen *Vilket ord passar till bilden?* står ordets japanska översättning under bilden (`prompt` med `promptLang: 'ja'`), eftersom en del bilder är svåra att tolka utan stöd. Bilden visas i läget `once`: en animation eller ett ansikte som hör till ordet spelas en gång och går sedan tillbaka till affischbilden, med ▶ för att spela igen (`ScenePlayer endOnPoster`). Stillbilder och symboler visas som vanligt. Bilder som svarsalternativ (*Vilken bild passar till ordet?*) är fortfarande stillbilder, så att alla alternativ visas på lika villkor. Läget väljs av `pictureMode()`.
42. **Övningsramen och återkopplingen från den japanska appen** (1.0) – alla pass (steg 1, repetition, extra repetition, nivåtest) ligger i `ui/session/SessionFrame.tsx`: överst kryss, ett förlopp som bara går framåt (skåror mellan delarna) och en meny (ordbok, ljud, vibration, "Kan inte lyssna nu", japansk instruktion); i mitten övningen; nederst en fot (`FrameFoot`, portal) där knapparna alltid sitter på samma ställe. Ramen anpassar sig till `visualViewport`, så att foten syns ovanför tangentbordet. Övningarna skickar bara händelser (`feedback/events.ts`); `feedback/sessionFx.ts` gör dem till ljud (`feedback/fx.ts`, syntetiserat med Web Audio, ingen ljudfil), vibration, svit och firande. Svarsrutan (`ui/exercises/AnswerBox.tsx`) visar ordet, japanskan, ett exempel och när ordet kommer igen, beräknat med samma schemaläggare som sparar svaret (`previewDue`). Flervalsfrågor har ledtråd och "Jag vet inte" i en utdragbar meny vid kanten (`EdgeDrawer`); skrivövningar har dem bredvid Kontrollera.
43. **Omprov och betyg från svarstid** (1.0) – i steg 1 kommer en fel övning tillbaka några frågor senare tills den är rätt, men bara första svaret räknas för ordets första betyg. I repetitionen läggs fel svar i dagens omprovskö (`dailySessions.retryPlan`, Dexie-version 2); omprov loggas med `retry: true` och ändrar aldrig kortets schema. Betyget (`ratingFor` i `reviewService.ts`) tar hänsyn till svarstid och ledtråd: långsamt eller med ledtråd → *Hard*, snabbt på ett inlärt kort som inte glömts upprepade gånger → *Easy* (tabellen `PACE` per övningstyp). Svarstiden mäts bara i flervalsfrågor, från det att alternativen visats.
44. **Spridning av frågor** (1.0) – `spreadItems()` i `repetition/selection.ts` sprider en lista så att samma ord inte kommer tätare än `minGap` och så att förväxlade ord (samma post, samma ämne eller par från de senaste 14 dagarnas fel) inte kommer direkt efter varandra. Den är linjär nog för tusentals kort (testat med 4 000).
45. **Egna uttal och studiedag från 04.00** (1.0) – "Fel uttal?" sparar en stavning som talsyntesen ska läsa i stället (`audio/pronunciation.ts`, meta `pronunciations`). Ersättningen görs i en passage över texten, hela ord, längsta först. Uttalen är användardata: de följer med säkerhetskopian och överlever utvecklarnollställningen. `toStudyDate()` räknar dygnsskiftet kl. 04.00 lokal tid (`sessionConfig.dayStartHour`), så att ett pass efter midnatt hör till föregående dag.

46. **Böjningsvy och en/ett** (1.1) – `ui/components/InflectionTable.tsx` visar ordets former som tabell (substantiv 2×2, verb och adjektiv som lista) och ersätter de upprepade grammatikrutorna; ordets egna noteringar ligger bakom "Om böjningen". `content/genus.ts` avgör artikeln ur böjningen: `spokenLemma()` används överallt där ett ord läses upp, och `canChooseGender()` väljer ord till övningen `gender_choice` (räknebara substantiv med en vanlig singularform). Övningen är, liksom `match`, träning (`PRACTICE_TYPES`) och ger inga betyg.
47. **Ångra och "Jag hade rätt"** (1.1) – ett svar sparas först vid Fortsätt, så Ångra monterar om övningen och återställer svitens räkning (`restoreTally`). "Jag hade rätt" i skrivövningar sparar svaret i meta `acceptedAnswers` (`learning/acceptedAnswers.ts`) med nyckeln övningstyp + betydelse + rätt form, och det godkänns sedan som rätt. Användardata: säkerhetskopia och utvecklarnollställning behåller det.
48. **Skärpt repetition** (1.1, Fables genomgång) – `ratingFor`: rätt först på andra försöket → *Again*, *Easy* bara för stavning och böjning på inlärda kort. `selectReviewCards`: vid skuld tas äldst förfallna först. `applyImpliedMeaning`: en rätt stavning utan ledtråd ger betydelsekortet *Good* om det förfaller inom tre dagar (händelse med `implied: true`), och kortet tas bort ur dagens återstående plan. `exerciseTypeFor` väljer övningstyp efter kortets stabilitet (igenkänning → produktion → sammanhang). Statistiken räknar rätt på första försöket i repetitionen de senaste 30 dagarna (`retentionFrom`), mål cirka 90 %.

49. **Prestanda: förladdning och ordbok** (1.2, `docs/PERF_PLAN_1.2.md`) – efter starten laddas bara dagens modul, påbörjade moduler och orden som ska repeteras i dag och i morgon (`ui/app/prefetch.ts`, en uppgift per ledig stund via `requestIdleCallback`, aldrig under ett pass). Hela innehållet laddas bara med "Ladda ner allt för offline". Varje ordboksfil är en egen liten chunk. Ordbokens startsida visar en bokstav i taget (`repo.byLetter()`, lexikonet sorteras i bygget) med 60 rader per sida. Sökindexet byggs i portioner (`DictionaryIndex({ lazy: true })`, `warmDictionaryIndex`); `quickSearch` hittar uppslagsord på prefix innan indexet är klart, och `SvText` visar ren text tills indexet är klart. Produktionsbygget litar på det byggda innehållet (`trusted()` i `repository.ts`, ingen Zod-validering vid körning; standardvärden för `register` och `concept` sätts för hand), och stora JSON-filer byggs som `JSON.parse` (`json.stringify` i `vite.config.ts`).

50. **Repetitionsmotorn 1.3: ett kort per betydelse** (`docs/REPETITION_PLAN_1.3.md`, godkänd av produktägaren 10 december) – reglerna ligger rent i `repetition/engine.ts` (övningsval per färdighet `pickExercise`/`pickSkill`, omprov `retryExercise`, svåra ord `isProblem`, schemaregler `ruledDue` för S2–S4, kortets bokföring `recordReview`), så att simulatorn (`repetition/sim/`, `npm run sim:repetition`) kör exakt appens regler. `reviewService` lägger FSRS-schemat och reglerna ovanpå varandra och loggar mätpunkter i varje svar. `selectReviewCards` tar bara förfallna kort (tak, golv 10, äldst först, slumpordning inom samma förfallodag); `dailySession` läser förfallna kort via `due`-indexet och hela korttabellen bara när golvet måste fyllas. Dexie-version 3 och säkerhetskopia v3 slår ihop de gamla korten med samma rena funktion (`storage/migrateV3.ts`). `applyImpliedMeaning` och `getDifficultCardIds` togs bort: med ett kort behövs ingen överföring mellan kort, och svåra ord läses ur korten. Steg 1 skapar korten (S1), modulen räknas som klar efter steg 1 och 2, och ord som redan har kort prövas först i steg 1 (`probe` i planen, `applyProbe`).

51. **Stillastående övningsvy** (1.3.1) – svarsrutan är absolut placerad i ramen (`.frame-foot .answer-box`) och lägger sig över nederkanten; övningen rullar inte längre till rätt alternativ efter svaret. Ordkortets bild och ord ligger i ett klistrat huvud (`.intro-head`, `position: sticky`), så långa delar rullar under dem. Effekter som flyttar eller skalar innehåll (studs, gnistor, skak, inflygning) är borttagna; kvar är korta toningar och färgbyten. Utvecklarverktyget `simulateStudyHistory()` (`dev/devTools.ts`) skapar en historik genom appens egna regler (`reviewedCard`).

52. **Inga skrivningar i `useLiveQuery`** (1.3.2) – en live query får bara läsa; Dexie avbryter en skrivning med `ReadOnlyError`, och utan felgräns blev skärmen vit. Dagens pass skapas därför i en effekt (`ensureDailySession()`), och frågorna läser `dailySessions.get(today)`; `reviewLoad(at, day)` räknar utan att skriva när passet skickas med. `ErrorBoundary` runt varje skärm visar en felruta som nollställs när vyn byts.

53. **Avatarerna som bildremsor** (1.4) – varje animation är en remsa med unika bildrutor i `public/avatar/<namn>.webp` (förlustfri WebP), en stillbild `<namn>.still.webp` och en tidslista i `src/ui/avatar/manifest.json`. `Avatar` (`ui/avatar/Avatar.tsx`) stegar remsan med timers, spelar en gång och stannar på slutbilden; med "minska rörelse" hämtas bara stillbilden. Animerad WebP valdes bort: den loopar, går inte att stanna på slutbilden och går inte att styra med rörelseinställningen. Figurerna har samma skala i alla filer (huvudbredd 150 av 256 för Jonathan), så `size` ger samma figurstorlek överallt. Reglerna för *när* en avatar visas är rena funktioner i `ui/avatar/moments.ts` (`homeMoment`, `pickTogether`); minnet av vad som redan visats ligger i `localStorage` (`swechan.avatar.*`) och är inte användardata (ingår inte i backupen). Under övningar visas bara skylten var tionde rätt i rad (`SessionFrame`, i stället för toasten), aldrig något i svarsrutan. Filerna ligger utanför startpaketet och cachas av service workern vid första visningen. Källfilerna och packskriptet (`pack.py`) ligger i projektfilerna under `avatarer-1.4/`.

54. **Två system och den rekommenderade vägen** (1.6, `docs/TRACKS_PLAN.md`) – vilka ämnen som hör till Vardagssvenska och Universitetsord och reglerna för ordningen ligger i `content/data/tracks/systems.json`; `npm run tracks:order` (logik i `content/tools/trackOrder.ts`) räknar fram `order.json` och måttet `quality/track-path.json`, och `--check` i CI stoppar en försämring. Ordförrådskontrollen och vägens kontroll delar `forEachModuleText` (`content/vocabularyCheck.ts`). Vid körning laddas vägen latt (`content/trackPathRuntime.ts`, egen chunk), och `TrackPath.recommend` väljer nästa modul i det system som står på tur (det andra än den senast klara modulens). Påbörjad modul och Min kö går före; samtalet ensamt gör ingen modul påbörjad. Moduler med fler än tio nya ord lärs in i dagsdelar (`planLearnParts`, `moduleProgress.learnParts`); väntan till nästa dag är en regel i gränssnittet (`learnPartWaiting`), inte i tjänsten. Textrepetitionen (`daily/textReview.ts`) är rena funktioner för vikter och urval (`textWeight`, `pickText`, `pickQuestions`) och en tjänst som väljer dagens text först när ordrepetitionen är klar, utanför live queries (ADR 52). Siffrorna står i `textReviewConfig`.
55. **Stigen på startsidan** (1.7, `docs/TRACKS_PLAN.md` etapp 4) – utsnittet av vägen är en ren funktion (`modules/pathWindow.ts`): högst fyra klara moduler, den rekommenderade och femton kommande i den ordning de kommer att rekommenderas (Min kö först, sedan systemen turvis via `TrackPath.recommend`), med antal dagar dit (en dag per tio nya ord). `ui/home/PathView.tsx` ritar stigen som absolut placerade knappar i en lista (skärmläsaren läser dem i tidsordning) över en SVG-kurva; panelen rullar själv och börjar med den rekommenderade modulen i mitten. Bara cirka tjugo steg ritas åt gången. Förhandsord (`content/newWords.ts`): ett ord i en text är nytt när ordboken kopplar det till uppslagsord som någon modul lär ut, inget av dem har ett repetitionskort, det inte är modulens eget ord och grundformen inte står i kärnordförrådet (samma regel som innehållskontrollen). Kärnordförrådet laddas latt. Om en form hör till flera uppslagsord räknas den som ny bara om inget av dem är känt.

## Praktiska lärdomar (kod)

- Kör `npm run content:index` efter varje ändring i en modulfil. Modulindexet är genererat.
- **Menybilder** (`src/ui/art`) är ett eget system, skilt från ordbilderna i `src/ui/wordArt`. De använder 64×64-geometri med färgroller och rotområdets färgton.
  - `accent` vrider nyansen 28 grader och `accent2` 200 grader. En del med egen nyans (`hue`, till exempel vatten, hjärtan eller eld) ska därför ha `main` eller `light`.
  - Bara rollen `line` stryks, alla andra roller fylls. En öppen bana utan `Z` med rollen `light` syns därför inte.
  - Skriv inga villkorsuttryck (`x.t === 'path' ? … : …`) i motivlistorna. Skriv delarna direkt.
  - En bågbana (`A`) där radien är för liten för avståndet ger en tom yta. Räkna ut skärningspunkterna.
  - En ny katalogmodul behöver ett motiv i rätt `moduleArtR0x.ts`, annars fallerar täckningstestet.
- **Produktionsverktyg** för moduler och ordbilder ligger i `tools/production/`: DSL, ordkontroll, bildspecifikation, registrering, kontaktark och blindtestshjälp. De beskrivs i `docs/PRODUCTION_BRIEF.md`. Agenternas arbetskopior ligger i `.claude/worktrees/`, som är utesluten i `.git/info/exclude` och i vitest.
- `scripts/e2e-smoke.mjs` använder en *planerad* katalogmodul som exempel. Byt exemplet när den modulen publiceras.

## Regler för vidareutveckling

1. Bevara användardata – ingen ändring får radera progression utan uttryckligt godkännande. Schemaändring = ny `db.version(n)` med `upgrade()`.
2. Undvik duplicering – en ordpost/betydelse per begrepp; moduler refererar `senseId`.
3. Separera funktioner – nya funktioner som egna moduler med tydliga gränssnitt.
4. Dokumentera beslut – lägg till i ADR-loggen ovan.
5. Testa viktiga förändringar – särskilt repetition, streak, datamodell, backup.
6. Bygg inte onödiga funktioner.
7. Innehållskvalitet först – felaktiga översättningar/böjningar är allvarliga buggar.
8. Ingen falsk funktionalitet – visa inte knappar som saknar implementation (t.ex. ljudeffekter visas inte förrän de finns).
9. Använd konfiguration (`config/appConfig.ts`, `Settings`).
10. Bevara enkelheten.
11. Bilder bedöms av någon annan än den som ritat dem (0.19.1) – symbol- och egenskapsbilder kräver ett godkänt blindtest av exakt den bild som visas (`blindTest` i bildregistret, se `CONTENT_GUIDELINES.md`). Testet stoppar annars bygget.
12. Kvalitetsspärren (kvalitetsplanen A2) – `npm run audit:content -- --check` i CI: inget kvalitetsmått i `quality/metrics.json` får bli sämre, och nya moduler (och moduler med `standard: 2`) ska uppfylla `quality/contract.json`. `contentVersion` räknas ut av `npm run content:version`.
