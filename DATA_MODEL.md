# Datamodell

Två helt separata delar: **innehåll** (levereras med appen, `src/content/data/`, validerat av `src/content/schema.ts`) och **användardata** (IndexedDB, `src/storage/types.ts`). Användardata refererar innehåll endast via stabila ID:n.

## Innehåll

```
Category (c.*) ──parentId──► Category        hierarki, obegränsat djup, flyttbar
   ▲
   │ categoryId (huvudplacering) + tags[] + related[]
Module (m.*) ── words[] ──► ModuleWord { senseId, active }
   │                              │
   ├─ reading: ReadingText        ▼
   │    paragraphs[], questions[]  WordSense (s.<lemma>.<n>) ◄── synonyms[] (per betydelse)
   └─ conversation                 ▲   examples[], defSv/defJa, explanation (0.8), usageNote, grammarNotes[]
                                   │ senses[]
                          VocabularyEntry (e.<lemma>)
                            lemma, pos, level, inflection (per ordklass), pronunciationNote

coreVocabulary.json  grundordförråd (lemman, oregelbundna former, egennamn) för språkkontrollen
GrammarNote (gn.*)   återanvändbara japanska förklaringar (genus, bestämd form, partikelverb …)
Comparison (cmp.*)   jämförelse av närliggande betydelser (intensitet, formalitet, nyans)
PlacementItem (p.*)  nivåtestets frågor
```

### Nyckelprinciper
- **VocabularyEntry** = uppslagsord. **WordSense** = en betydelse. Flera betydelser (t.ex. *laga* 1 'laga mat', 2 'reparera'; *storma*; *ämne*; *förening*) ligger under samma uppslagsord.
- **Moduler refererar betydelser** (`senseId`), aldrig kopior. Samma betydelse kan finnas i flera moduler; en rättelse slår igenom överallt.
- **Inflection** är en diskriminerad union per ordklass (`noun`, `verb`, `adjective`, `none`). Alla former lagras explicit; `variants` håller godtagna alternativ (t.ex. *dammsög / dammsugde*). Partikelverb har `particle`; substantiv utan plural har `indefPl: null`.
- **Japansk text** använder furigana-markering `{分子|ぶんし}`; varje kanji måste ha läsning (valideras).
- **frame** (valfri) på en betydelse: `{ subject?, complement? }` för böjningsövningarnas meningsramar, t.ex. `{ subject: "Isen" }` för *smälta* → "Isen ___ i går." Standardsubjekt är "Hon".
- **labelSv** (valfri) är en kort etikett per betydelse ("substans", "skolämne") som visas i ordintroduktion och ordbok.
- **Ordningen i `Module.words`** är inlärningsordningen och styr vilka ord en definition får använda.
- **Synonymrelationer** ligger på betydelsenivå (`synonym | near | antonym | related`) med valfria förklaringar.
- **quality.status** (`ai-draft | reviewed`) markerar granskningsstatus per betydelse.
- **Betydelser (kvalitetsplanen A6):** `order` (visningsordning: betydelser med `order` först, sedan resten i filordning – id-numret ändras aldrig), `level` (betydelsens nivå, annars postens) och `inflection` (betydelsens böjning när den skiljer sig från postens, t.ex. *ett damm* "smuts" / *en damm* "sjö"). Repositoriet ger varje betydelse en vy av posten där `level` och `inflection` är betydelsens egna (`getSense(id).entry`), så övningar och ordintroduktion använder rätt värden.
- **Modulens `standard`** (kvalitetsplanen A7): `2` = modulen uppfyller kvalitetskontraktet `quality/contract.json` (kontrolleras av `npm run audit:content`); saknas = modul från före kontraktet (`quality/legacy-modules.json`). Nya moduler har alltid `standard: 2`. `reading.factSources[]` är `{ text, source, checked: ÅÅÅÅ-MM-DD, recheck: årligen|aldrig }`; fri text godtas bara i moduler från före kontraktet.
- **senseInventory** på posten (A6): `{ checkedAgainst: "SO"|"SAOL"|"Lexin"|…, date, coreSense?, note? }` – betydelserna är kontrollerade mot en ordbok och de vanliga är inlagda (de behöver inte vara modulord). `coreSense` = grundbetydelsens id för ett lemma i grundordförrådet. Sätts med `python3 tools/production/senses.py --mark`. Ingen lagrad användardata påverkas: progression och kort refererar `senseId`, som aldrig ändras.
- **ID-format**: `e.<lemma>`, `s.<lemma>.<n>`, `m.<slug>`, `c.<sökväg>`; mellanslag i lemma → bindestreck (`e.plocka-undan`). ID:n får aldrig återanvändas för ett annat begrepp.

### Innehållsversioner
Varje modul har `contentVersion` och `updatedAt`. Användarens `ModuleProgress.contentVersion` sparar vilken version hen började med. (Hantering av ändrad version under pågående modul: se PROJECT_STATUS – planerat.)

## Planeringskatalog (0.4)

`planning/catalog/swechan-catalog.v2.json` – produktägarens auktoritativa planeringsdata (ändras inte av appen):

```
CatalogCategory  catalogCategoryId (R01 · R01-A01 · R01-A01-T01), parentCatalogCategoryId, titleSv, titleJa (null = ej granskad)
CatalogModule    catalogId (SWC-XXX-nn-nn-nn), catalogCategoryId (alltid en ämnesgrupp), titleSv, titleJa, status planned|published, targetWordCount 15–20
```
8 rotområden → 49 underområden → 298 ämnesgrupper → 2 044 moduler (7 per ämnesgrupp; de sex grupperna T07 från etapp 6 har inga katalogposter, bara placerade tiomoduler). Version 2 (2026-12-12) lade till Studiesvenska (R08-A07) med fyra ämnesgrupper och 28 tiomoduler (`targetWordCount` 10). En planerad post har inga ord, texter eller övningar och kan aldrig startas.

`src/content/data/catalog/publishedMapping.json` – appens koppling till publicerade lektioner:
- `links`: verifierad 1:1 `catalogId` ⇔ `moduleId` med `verifiedBy` (0.4: de tre matlagningsmodulerna; 0.5: 105 kopplingar). Den publicerade lektionen ersätter då den planerade posten i ämnesgruppens meny.
- `compatibilityPlacements`: publicerad `m.*`-modul som visas i en katalogkategori utan att påstå ett `catalogId`; `overlapsCatalogIds` anger ämnesöverlapp (inte likvärdighet). Från 0.5 måste kategorin vara en ämnesgrupp (utan underkategorier).
- `mergedEntries` (1.9, etapp 6): katalogposter som aldrig får en egen lektion, eftersom orden lärs ut i en annan publicerad modul (`intoModuleId`) – Grundkursens tiomoduler. Posten behåller sitt ID men visas inte i menyerna eller sökningen, och får inte samtidigt ha en koppling.
- **Hänvisningar** (`src/content/data/moduleAliases.json`, 1.9): gamla modul-ID:n som gick upp i en tiomodul. Ett ID tas aldrig bort och återanvänds aldrig. Appen läser ett gammalt ID i en länk eller i Min kö som den nya modulen (`content/moduleAliases.ts`); sparade data skrivs inte om, så Dexie-versionen är oförändrad (4). Progression under ett gammalt ID ligger kvar, och orden har redan sina repetitionskort. Ett återanvänt ID (175 av Grundkursens tiomoduler) får en ny `contentVersion`, som vid andra innehållsändringar.

0.5 ändrar inte användardata (Dexie-versionen är oförändrad).

**Bilder (0.6) och animationer (0.12):** `src/content/data/images/wordVisuals.json` (hette `wordImages.json` före 0.12) – `{ senseId, kind: illustration|photo|animation, motif + animated? | file+credit | animationId+file+reviewStatus+fallbackMotif?, group, quiz, confusableWith?, symbol?, blindTest? }`, högst en visualisering per betydelse. `blindTest` (0.19.1) = `{ result: pass|synonym, round: <appversion>, hash, method?: open|match }` (method från kvalitetsplanen A5: `open` = ordet namngavs ur bilden ensam, krävs för bildövningsbilder; `match` = granskaren fick ordet och glosan och valde rätt bild bland modulens bilder, räcker för symbolbilder; saknas = open) – resultatet av ett oberoende blindtest; `hash` är ett FNV-1a-fingeravtryck av den renderade illustrationens affischbild (utan rörelse, se `posterOf`) (eller scenens JSON för animationer och ansikten) som testades. Symboler och adjektivbilder i moduler måste ha ett giltigt `blindTest` (se `src/content/blindTest.ts`). En `animation` pekar på `public/anim/scenes/<file>.json` (rå scen från Animation_tool-; `file` är ett ASCII-säkert namn, `animationId` kan innehålla å/ä/ö); `fallbackMotif` är kodillustrationen som visas om scenen inte kan laddas. Från 0.13 kommer scenerna antingen från Animation_tool- eller från `scripts/scenes/*.scenes.ts` (samma format, `template: "body"`, `pedagogy.reviewStatus: "ai-draft"`); illustrationsmotiv för *Kroppen & sinnena* har prefixet `kropp.` (`src/ui/wordArt/bodyMotifs.ts`). Från 0.14 finns också `familj.`, `fest.` och `vän.` för *Relationer & familj* och `mat.` för maten i *Vardag & hem*. Prefixet styr vilken lat del som laddas (ADR 39). Från 0.13.1 finns `kind: "face"` (`reviewStatus`, valfri `fallbackMotif`): ansiktsscenen ligger i `src/content/data/faces/faces.json` under samma `senseId` – `{ durationMs, posterMs, overlays?: [{id, kind, x, y, text?, s?, flip?}], keys: [{ t, e?, <parameter>: tal, 'o:<id>'|'x:<id>'|'y:<id>': tal }] }` (parametrarna i `src/ui/face/rig.ts`). Flera betydelser får dela motiv när orden är synonymer (t.ex. *rumpa*/*stjärt*, *urin*/*kiss*); de listar då varandra i `confusableWith`.

**Rörliga illustrationer (kvalitetsplanen A5):** `animated: true` på en illustration betyder att motivet innehåller CSS-rörelse (`moving()` i `src/ui/wordArt/kit.ts`). Grundläget är affischbilden; rörelsen spelas bara i ordintroduktionen och aldrig med "minska rörelse".

**Visualiseringsplan (0.12):** `src/content/data/images/visualPlan.json` – `{ plan: { [senseId]: { kind: animation|scene|symbol|text|none, by: heuristic|manual, status?: manual, waiver?: string } } }`. `status: manual` (A5) = två testomgångar underkända, bilden görs för hand i det manuella spåret; det är enda stället där ett saknat ord bokförs. `waiver` = skäl till att ordet får en stillbild fast planen säger animation. Ett modulord får aldrig ha `kind: none`. Anger vilken sorts bild varje betydelse ska få (handling → animation, konkret sak → scen, abstrakt ord/känsla/egenskap/idiom → symbolisk scen med japansk glosa som aldrig används i bildövningar, funktionsord → ingen). `text` (1.8) = textord: ett funktionsord eller fast uttryck (inte substantiv, verb eller adjektiv) som i stället för bild har en förklaring på svenska och japanska och minst två exempel; det får ingen bild. `heuristic` = AI-utkast från `npm run visuals:plan`; `manual` = granskad. Validatorn kräver en rad för varje modulord. Läses bara av verktyg (`content/visualPlan.ts`), inte av appen.

Båda filerna är innehåll, inte användardata; ingen Dexie-version behövs. Innehåll, inte användardata. Nya `exerciseType`-värden i svarshistoriken: `image_choice`, `image_pick` (fältet är redan en fri sträng i schema och säkerhetskopia, så ingen migrering behövs). Illustrationerna är kod (`src/ui/art/`) och lagras inte.

`catalogId` (planering) och `moduleId` (publicerad lektion) är olika identiteter. Användardata refererar alltid `moduleId`/`senseId`, aldrig `catalogId`.

## Användardata (IndexedDB `swechan`, Dexie-version 7)

| Tabell | Nyckel | Innehåll |
|---|---|---|
| `meta` | `key` | `settings`, `streak` (StreakState), `placement`, `installDate`, `restorePoint`, `personalLearn`, `onboarded`, `pronunciations` (1.0: egna uttal, `{ skrivet ord i gemener: uttal }`), `acceptedAnswers` (1.1: svar godkända med "Jag hade rätt", `{ "<övningstyp>|<senseId>|<rätt form>": [svar] }`) |
| `cards` | `id` = `senseId` | Från version 3 (1.3) **ett repetitionskort per betydelse**: `track` (`active` skrivs och böjs, `passive` förstås), `due`, `createdDate`, algoritmtillstånd `sched`, bevis per färdighet `skills` (`text`, `listen`, `write`, `inflect`, var och en `{ ok?, miss? }` = tid för senaste rätt/fel), de fem senaste betygen `recent`, antal riktiga repetitioner `reviews`, senaste övningstyp `lastType` och färdighet `lastSkill`. Index: `id, senseId, due, createdDate`. Före version 3: ett kort per betydelse och dimension (`senseId|dimension`) |
| `reviewEvents` | auto-id | Varje svar: senseId, dimension, övningstyp, fas (`learn/review/extra`), korrekt, antal försök, betyg, tid, studiedatum, nästa förfallotid, ev. sammanblandad betydelse; från 1.0 även `ms` (svarstid i flervalsfrågor), `hinted` (ledtråd använd) och `retry` (omprov som inte ändrade schemat); från 1.1 även `implied` (betydelsekortet klarades genom en rätt stavning, räknas inte i statistiken; skrivs inte längre från 1.3); från 1.3 även mätpunkterna `skill` (färdigheten som testades), `predicted` (FSRS förutsagda sannolikhet att minnas), `stabilityBefore`, `difficultyBefore`, `elapsedDays` och `probe` (ordet fanns redan och prövades först i en ny modul) |
| `moduleProgress` | `moduleId` | Status, stegstatus, steg-1-plan + position + resultat, läsningens svar. Planens övningar kan ha `retry` (kommer igen efter fel eller "Öva igen") och `partners` (övriga ord i dra-till-betydelse, 1.0). Från 1.6 valfritt `learnParts` = `{ parts: senseId[][], index, doneDates: studiedatum[] }` för en modul med fler än tio nya ord, som lärs in en del om dagen; saknas = en del. Samtalssteget sparas fortfarande men räknas inte för att modulen ska vara klar. Från version 6 (etapp 11) valfritt `recommended`: modulen gjordes som dagens rekommenderade modul; `false` = fri studie eller Min kö, som varken flyttar turen mellan systemen eller fokusmönstret; saknas = rekommenderad |
| `dailySessions` | `date` | Dagens frysta repetitionsplan, index, klar-tider, avklarade moduler, extrarepetitioner; från version 2 även omprovskön `retryPlan` och `retryIndex`; från 1.6 valfritt `learnPartsDone` (moduler där en dagsdel av steg 1 blev klar, räknar dagen som en modul); från 2026-12-19 valfritt `testsDone` (kapitelprov som gjordes den dagen, räknar dagen som en modul) |
| `savedWords` | `senseId` | Sparade ord, kö för inlärning utanför modul, `learnedAt` |
| `textReviews` | `date` (index `moduleId`) | Från version 4 (1.6): dagens textrepetition – `moduleId`, de tre frågorna `questionIds`, position `index`, svaren `answers`, de svåra orden i texten när den valdes `hardEntryIds`, `chosenAt`, `completedAt`. Ändrar aldrig repetitionsschemat |
| `readTexts` | `moduleId` | Från version 4 (1.6): uppslagsorden (`entryIds`) i en modultext, sparade när texten läses, och `contentVersion`. Används för textrepetitionens vikter |
| `rewards` | `id` (index `kind`) | Från version 5 (1.11): öppnade kistor (`chapter:<n>`, efter var tionde klara modul) och pokaler (`course:<kurs-id>`), så att ingen öppnas två gånger. `kind`, `number`, för pokaler `courseId` och `systemId`, `openedAt`, `seeded` (registrerad utan att visas), kapitlets `moduleIds`, siffrorna `words`, `streak` och `days` när den öppnades, Uraras stund `moment` och `talkDoneAt` (det frivilliga samtalet om kapitlets ord, räknas inte in i något) |
| `wordLists` | `id` (index `updatedAt`) | Från version 7 (1.17 del 3): *Mina listor*, ordlistor sparade i ordboken med "Välj ord". `name` (högst 40 tecken), `senseIds` i vald ordning, `createdAt`, `updatedAt`, `lastPracticedAt`. Att ta bort en lista ändrar inget i repetitionen |

Ingen persondata utöver inlärningsdata lagras (inga namn, ingen e-post, ingen spårning).

### Härledda värden (lagras inte)
- **Kunskapsnivå per ord** (`learning/knowledge.ts`) beräknas från 1.3 ur ordets kort (`skills`, stabilitet, skapad).
- **Svåra ord** beräknas från 1.3 ur korten (`isProblem` eller minst två glömskor); **sammanblandade ordpar** ur `reviewEvents`.
- **Statistik** (`stats/stats.ts`).

### Inställningar (meta `settings`)
Utöver tidigare fält finns från 1.0 `sound` (ljudeffekter), `haptics` (vibration), `audioLag` (ljudfördröjning 0–300 ms) och `jaInstruction` (instruktion på japanska), från 1.4.3 `avatarJonathan` och `avatarUrara`, från 1.5 `theme` (`system | light | dark`) från 1.11 `focusTrack` (inriktningen; ersatt i version 6) och från 1.14 (etapp 11) `focusPath` (stigen i fokus: `stem`, `humaniora`, `samhalle` eller `null`) och `focusPathSince` (ms när fokus valdes; fokusmönstret räknas därifrån). Saknade fält får standardvärden när inställningarna läses, så ingen migrering behövs.

### Meta-nycklar från 1.5
Alla är valfria, saknas de används standardvärdet, och de följer med säkerhetskopian (hela `meta` exporteras). Ingen ny databasversion.
- `lastBackupAt` (ms): senaste sparade säkerhetskopia. Påminnelsen visas 60 dagar efter den (eller efter `installDate`).
- `moduleQueue` (`string[]`, modul-id, högst 20): *Min kö*. Färdiga moduler hoppas över.
- `excludedWords` (`{ senseId, at, card? }[]`): ord som inte studeras. `card` är det borttagna repetitionskortet, så att Ångra ger tillbaka schema och historik.
- `errorReports` (`{ senseId, kind, note?, at }[]`): "Rapportera fel".
- `recentLookups` (`string[]`, post-id, högst 10, nyast först): senaste uppslag i ordboken.
- 1.18: `records` (personliga rekord efter repetitionen), `wordNotes` (`{ senseId: { text, at } }`, egna anteckningar), `chapterTests` (`{ kapitel: { at, right, total, skills } }`, bästa kapitelprovet), `quickBest` (rekord i snabbrundan), `bonusWeek` (måndagen i veckan då bonusfrågan besvarades), `vacation` (`{ from, until, setAt, spread? }`, semesterläget; `spread` när orden har spridits), `reportsRemindedAt` (`{ at, count }`, senaste påminnelsen om felrapporterna). Inställningarna får `textSv`, `textJa` och `textRuby` (0,9–1,3, standard 1).
- 2026-12-19 (kapitelprov per underämne): `subjectTests` (`{ "R06-A03.1": { best, last, attempts } }`, där ett resultat är `{ at, right, total, pct, grade, words, text?, missed }` och `grade` är A–F) och `testReminders` (`{ kapitel: studiedag }`, senaste mjuka påminnelsen). `chapterTests` gäller från och med nu övningsprovet vid kistan.
- 1.21: `missingWords` (text, ett ord per rad, högst 2 000 tecken: ord som saknas i ordboken) och `missingSent` (`{ words }`, orden som kopierats med *Kopiera och radera* och väntar på att komma in i ordboken; högst 200). Ingen ny databasversion. Listan *Ord jag vill kunna* är raden `list.wanted` i `wordLists`; den skapas när den behövs och kan inte döpas om eller tas bort. `wordPractice` har fältet `wanted` när omgången startades utan egen lista. Ett pågående val i *Välj*-läget sparas i `localStorage` (`swechan.wordSelection`) och ingår inte i säkerhetskopian.
- `wordPractice` (1.17 del 3): en påbörjad "Öva på valda ord": alla valda `senseIds`, `listId`, `phase` (`learn | review`), de nya orden i omgången `learnIds` med inlärningspasset `learn`, repetitionens `reviewIds`, `freshIds` (inlärda i omgången: övas utan att schemat ändras), `index`, `retries`, `rIndex`. Tas bort när omgången är klar.
- 1.19: `tour` (`{ step, active, doneAt?, skipped?, tips?, again? }`, var rundturen är, vilka förstagångstips som har visats och `again` när rundturen visas på nytt). Ingen ny databasversion: `meta` är en nyckel–värde-tabell. `settings.haptics` finns kvar i sparade inställningar men används inte (vibrationen togs bort i 1.18.11).
- 1.20.1: `tutorial` (`{ phase, learn, seen, doneAt?, replay? }`: var tutorialmodulen är, dess övningsläge, vilka pauser som har visats, och `doneAt` första gången den gjordes klart; en senare genomgång är en repris utan kort och svit) och `tour.paused` (resten av rundturen väntar till nästa start). Ingen ny databasversion och inte med i säkerhetskopian, som `tour`.

### Studiedag
Studiedagen börjar kl. 03.00 lokal tid (`sessionConfig.dayStartHour`; 04.00 i 1.0–1.17, 03.00 från 1.18). Ett pass kl. 01 räknas till föregående dag, både för dagens pass, streak och "kommer igen i morgon".

### Migrering
- Version 2 (1.0): `dailySessions` får `retryPlan: []` och `retryIndex: 0`. Inga index ändras. Säkerhetskopior från version 1 uppgraderas på samma sätt i `migrateBackup()`.
- Version 3 (1.3): korten slås ihop till ett per betydelse (`storage/migrateV3.ts`, samma rena funktion i databasuppgraderingen och i `migrateBackup()`). Schemat tas från stavningskortet om det finns, annars betydelsekortet; förfallotiden är den tidigaste av de gamla korten; `track` är `active` om ordet hade ett stavnings- eller böjningskort; `skills`, `recent`, `reviews` och `lastType` byggs ur svarshistoriken (inlärningssvar och omprov räknas inte). Dagens plan och omprovskö får de nya id:na utan dubbletter, och positionen följer med. Indexet `dimension` tas bort. Säkerhetskopior från version 2 uppgraderas på samma sätt.
- `localStorage` `swechan.offlineModules.<version>` (enhetsdata, ingen progression): vilka lektioner som har laddats på enheten. Från 1.2 skrivs den högst en gång per sekund.
- `localStorage` `swechan.theme`, `swechan.homeStig`, `swechan.hopSeen` (1.16, enhetsdata, ingen progression och inte med i säkerhetskopian): temat som startbilden ritas i, vilken stig startsidan visar (Vardagssvenska eller Grundsvenska) och vilken modul Urara senast hoppade från. Saknas de används systemets tema, Vardagssvenska och hoppet spelas en gång till.
- Fler enhetsnycklar (ingen progression, inte med i säkerhetskopian). `localStorage`: `swechan.greeted` (dagen Jonathan senast hälsade), `swechan.measure` (mätrapportens mätvärden), `swechan.uniPage` (senast visade sida i Universitet), `swechan.freezeHeard` (dagen freeze-ljudet senast spelades), `swechan.avatar.<nyckel>` (vilka figurstunder som har visats) och `swechan.dev` (1.19: `1` när utvecklarverktygen är påslagna med sju tryck på versionsraden). `sessionStorage`: `swechan.missed` (orden till "Öva de orden du missade") och `swechan:noListen` (hörövningarna avstängda för passet).
- "Nollställ all progression" i Utvecklarverktyg behåller från 1.19 även `wordNotes` och tabellen `wordLists`.
- Egna uttal (`pronunciations`) och godkända svar (`acceptedAnswers`, 1.1) följer med säkerhetskopian och finns kvar när utvecklarverktyget nollställer framstegen. 1.1 kräver ingen ny databasversion: nyckeln och fältet är valfria.
- Version 4 (1.6): nya tabeller `textReviews` och `readTexts`; inget befintligt ändras. Säkerhetskopior från version 3 får tomma tabeller i `migrateBackup()`. Förvalet för repetitionens tak är 250 (högst 250); ett sparat värde står kvar.
- Version 5 (1.11): ny tabell `rewards`. Kapitel som redan var klara (tio klara moduler i den ordning de blev klara) registreras som öppnade med `seeded: true`, så att ingen får en rad gamla kistor. Säkerhetskopior från version 4 får samma registrering i `migrateBackup()`. Kursernas pokaler registreras inte i förväg: en kurs som redan är klar ger sin pokal.
- Version 6 (1.14, etapp 11): inga nya index. Inställningen `focusTrack` blir `focusPath` (natur, matematik, teknik → `stem`; historia → `humaniora`; samhällsvetenskap, studier → `samhalle`) med `focusPathSince` = tidpunkten för uppgraderingen (`migrateFocusSettings` i `storage/db.ts`). Säkerhetskopior från version 5 uppgraderas på samma sätt i `migrateBackup()`. Avklarade moduler får inget fält: saknat `recommended` räknas som rekommenderad.
- Version 7 (1.17 del 3): ny tabell `wordLists` (Mina listor). Inget befintligt ändras. Säkerhetskopior från version 6 får en tom `wordLists` i `migrateBackup()`.
- Schemaändring: lägg till `this.version(n).stores({...}).upgrade(tx => ...)` i `storage/db.ts`, öka `DATA_VERSION`.
- Säkerhetskopior har `backupVersion`; `migrateBackup()` i `storage/backup.ts` uppgraderar äldre format. Filer från en *nyare* version avvisas.
- Import: hela filen valideras med Zod först; nuvarande data sparas som `restorePoint`; ersättning sker i en enda transaktion (allt eller inget).

## Säkerhetskopia (JSON)

```json
{
  "format": "swechan-backup",
  "backupVersion": 2,
  "appVersion": "0.1.0",
  "exportedAt": "2026-11-04T10:00:00.000Z",
  "data": { "meta": [], "cards": [], "reviewEvents": [], "moduleProgress": [], "dailySessions": [], "savedWords": [], "textReviews": [], "readTexts": [], "rewards": [], "wordLists": [] }
}
```
