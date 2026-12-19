# Projektstatus – nuläge

**Version:** 1.20.2 (2026-12-19) · **Senast uppdaterad:** 2026-12-19 · **Gren:** `main` (publiceras via GitHub Pages)

Läs den här filen först. Historik: `changelog/` (en fil per release eller etapp; läs bara den du behöver) och arkivet `CHANGELOG.md` (till och med 2026-11-18; läs aldrig hela).

## Vad som finns

- **Appen:** en PWA för japansktalande som lär sig svenska.
  - Varje dag: en *Dagens Swechan* med repetition (FSRS, de förfallna orden upp till taket, standard 25) och en ny modul (ord + läsning; samtalet är frivilligt från 1.3).
  - Modulerna har tre steg: ord, lästext och samtalsprompt.
  - Övrigt: streak med freezes, ordbok med sökning på svenska, japanska och kana, sparade och egna ord, nivåtest, export och import med återställningspunkt, och offlineläge.
  - Tre stigar under Kurser: Vardagssvenska, Grundsvenska och Universitet (STEM, Humaniora och Samhälle som svepbara sidor, med valfritt fokus). Appen rekommenderar en modul om dagen och stigarna turas om; högst tio nya ord om dagen (fem i Grundsvenska).
  - Fyra flikar: Hem (dagens modul och dagens repetition som två lika kort, veckan med sviten, Dagens ord), Kurser, Repetition och Ordbok. Statistik, Mina listor, Kapitel och pokaler, säkerhetskopia och Inställningar ligger på Uraras sida.
  - Övningarna har en gemensam ram med ljud, svit, Jonathan och Urara; repetitionen är ett kort per ord där färdigheterna turas om (FSRS).
  - Julklappen: på julafton är första skärmen ett paket med hälsning, följt av rundturen (kan visas igen från Inställningar).
  - **Introduktionen är under utveckling (1.20):** `introConfig.released = false` i `src/config/intro.ts` gör att paketet och rundturen visas vid VARJE start, vilken dag som helst, och att en svensk rad visas under den japanska i bubblorna. Sätt `released = true` först när produktägaren säger att appen ska göras redo för att ges; då visas introduktionen en gång och aldrig igen. Skripten (e2e, mätningar) stänger av läget med `localStorage swechan.intro = "off"`.
  - Utvecklarverktygen är dolda från 1.19: sju tryck på versionsraden längst ner i Inställningar visar eller döljer dem (`src/dev/devSwitch.ts`).
  - **Versionshistoriken** (en rad per version, nyast först) står i `docs/VERSION_HISTORY.md`, detaljerna i `changelog/`.
  - Arkitekturen beskrivs i `ARCHITECTURE.md`.
- **Innehåll:** 2 145 publicerade moduler från 1.13: 2 124 tiomoduler i sju kurser och Studiesvenska, och 21 äldre moduler sist i Fördjupning och Vardag 4. 2 338 publicerade moduler från 1.10 (Vardag 1: 209 tiomoduler, Kompissvenska 47 och Småord & sambandsord 18). 2 118 publicerade moduler i 1.9 (Grundkursen: 246 tiomoduler, 177 gamla moduler uppgick i dem). Före 1.9: 2 049 publicerade moduler: **hela katalogen** (R01–R08; 2 044 katalogposter i katalogen version 2 och fem ursprungliga moduler). Studiesvenska (R08-A07, 28 tiomoduler) kom i 1.8. Det sista överämnet, *Naturupplevelser & reseliv* (R08-A06), kom i 0.66. *Teknik & digital värld* (R07), hela *Kultur & fritid* (R08), och alla 36 överämnen i R01–R06 som lyfts i B6 är producerade enligt standard 2. Katalogen har 2 016 moduler i 344 kategorier, och ingen är längre bara planerad. B6 pågår parallellt i flera trådar (se Nästa steg).
- **Bilder:** cirka 20 700 ordbilder (0.66: 275 nya, 106 rörliga; 0.65: 379 nya, 113 rörliga; 0.64: 420 nya, 166 rörliga; 0.63: 304 nya, 60 rörliga; 0.62: 447 nya; B5: 100 handritade). Inga modulord saknar bild (B5 klar 2026-11-26). Symbol- och adjektivbilder har klarat ett oberoende blindtest.
- **Kvalitetssystemet (kvalitetsplanen A2–A7, 2026-11-19):**
  - `npm run audit:content -- --check` i CI: 23 kvalitetsmått för de befintliga modulerna får inte bli sämre (`quality/metrics.json`), och nya moduler måste uppfylla kontraktet (`quality/contract.json`, `"standard": 2`).
  - `contentVersion` sätts automatiskt (`npm run content:version`, kontrolleras i CI).
  - Laddtid: förladdade bilder, cache som överlever releaser, ordboken laddas lat (uppslagsdel vid start, fulla poster per ämnesgrupp), storleksspärr (`npm run bundle:report`). Bild efter "nästa" på cirka 30 ms i e2e.
  - Matchningstest för symbolbilder, manuellt bildspår i stället för "ingen bild", rörelse i motiv (`moving()`).
  - Betydelser: `order`, `level` och `inflection` per betydelse, `senseInventory` per post (`tools/production/senses.py`).
- **Regler som stoppas av validering och tester:** kontrollerat ordförråd, furigana, förklaringar för B2-ord och svårare, 15–20 ord per modul, bild eller manuellt spår för varje modulord, blindtest för symbol- och adjektivbilder, kvalitetsspärren och kontraktet.
- **Progressionen behålls mellan versioner** från 1.5 (`devConfig.resetProgressOnUpdate = false`, produktägarens beslut 12 december). "Nollställ all progression" finns i Utvecklarverktyg och sparar en återställningspunkt (från 1.19 behålls egna listor och anteckningar). Utvecklarverktygen är dolda från 1.19 (sju tryck på versionsraden i Inställningar).

## Nästa steg

00. **Introduktionen (planen "Plan för introduktion och tutorial i Swechan", produktägaren 19 december: bygg den):** alla tre etapperna är inlagda: 1.20 (läget *visas vid varje start*, japanska bubblor, översikten), 1.20.1 (tutorialmodulen: `src/tour/tutorial.ts`, `src/ui/screens/Tutorial.tsx`, `src/ui/tour/Spotlight.tsx`) och 1.20.2 (akt 3 som åtta stationer i `src/tour/steps.ts`, sidan *Hjälp* i `src/ui/screens/Help.tsx`, paketets kort). **Kvar:** (1) produktägaren går igenom introduktionen och säger vad som ska ändras; den visas vid varje start tills han säger att appen ska göras redo för att ges, och då sätts `introConfig.released = true`; (2) bilder för *god jul* och *välkommen hem* (B6; utan bild visas deras bildfrågor inte); (3) hemskärmen på iPhone (B8, inte byggd, väntar på hans svar); (4) efter jul: bubblorna för *första gången något händer* (första repetitionen, missade dagen, kistan, kapitelprovet, blandmodulen, offline). Beslutsfrågorna B1–B8 står i plandokumentet och var obesvarade när etapperna byggdes, så rekommendationerna gäller; läs av svaren före nästa ändring. Utkast som produktägaren ska godkänna: svarsalternativen till första frågan, förklaringen till *Är du älskad?*, brevets japanska översättning och all japansk text i bubblorna.

0. **1.19 är slipningen** (dokumentet "Swechan: slipning efter de 50 senaste uppdateringarna", produktägarens beslut 19 december): varje sammanslagen uppdatering får från och med nu ett eget nummer (1.19.1, 1.19.2 …) och *Osläppt* används inte längre. Kvar från slipningen: scrollminnet i `App.tsx` (`paneScroll`) och `tabSlide.ts` (`scrollOf`) är fortfarande två mekanismer; en gemensam kräver test på iPhone. Ljudet i "Öva de orden du missade" och "Jämför ord" är inte provlyssnat på en telefon.
   - **1.17 är klar** (planen "Plan för Swechan 1.17", produktägarens beslut D1–D6 17 december): del 1–4 är inlagda. Kvar efter del 4: betydelserna som läsarna saknade (`quality/uncertainties.md`, "Rätt ord i texterna"), därefter `npm run links:annotate` enligt `docs/LINKS.md`. Testa Välj ord, Öva på valda ord och Mina listor på iPhone, och scrollningen i stigarna (1.17.1).
1. **Kvalitetsplanen** (`docs/QUALITY_PLAN.md`, produktägarens beslut 2026-11-18): del A och B1–B4 är klara. *Datorer & internet* (0.55), *Programmering & artificiell intelligens* (0.56), *Elektronik & energi* (0.57), *Maskiner & tillverkning* (0.58), *Byggnad & infrastruktur* (0.59), *Transportteknik* (0.60) *Språk & litteratur* (0.61), *Musik & scenkonst* (0.62) *Bildkonst & design* (0.63), *Sport & träning* (0.64) och *Spel & hobbyer* (0.65) är producerade som `standard: 2`; hela R07 och R08-A01–A05 är klara. **B5 är klar** (2026-11-26). B6 har börjat: *Vardag & hem* (R01-A01, 42 moduler) har `standard: 2` sedan 2026-11-26. 0.64 *Sport & träning* är klar (2026-11-27, särskilt noggrant), och B6-etappen *Mat & dryck* (R01-A02, 42 moduler) har `standard: 2` sedan 2026-11-28. 0.65 *Spel & hobbyer* är klar (2026-11-28), och B6-etappen *Kläder & personlig stil* (R01-A03, 42 moduler) har `standard: 2` sedan 2026-11-28. 0.66 *Naturupplevelser & reseliv* är klar (2026-11-29): **all ny produktion i katalogen är gjord**. B6 gick 2026-12-02–03 över till parallellt arbete i flera trådar (produktägarens beslut: klart så snart som möjligt, Opus, varje tråd mergar sin PR när CI är grön). **B6 är klar 2026-12-09:** alla 36 överämnen i R01–R06 (2 016 katalogmoduler) har `standard: 2` och noll kontraktsfel; R04–R06 fick samtidigt B7-språkgranskning. De fem ursprungliga modulerna (m.hemmet-vardag, m.krig-forsvar, m.medeltida-borgar, m.atomer-molekyler, m.material-amnen) lyftes 2026-12-10 (produktägarens beslut), så **alla 2 021 moduler har `standard: 2`**. Spärrens mått för befintliga moduler (`quality/metrics.json`) gäller därmed inga moduler längre; kontraktet är nu den enda kvalitetskontrollen per modul. Kontrollera efter varje sammanslagning att inga moduler tappat `"standard": 2` (i #135 föll tre R03-A06-moduler bort och återställdes i efterhand). Köerna: `npm run audit:content -- --backlog`.
   - Resten av eftersläpningen (B6–B7) är nu huvudspåret, eftersom katalogen saknar fler nya överämnen. Hur ny produktion ska fortsätta (ny katalog eller fler moduler) är produktägarens beslut.
   - Beslut: matchningstest för symbolbilder, manuellt spår för bilder som underkänts två gånger (aldrig "ingen bild"), kort förklaring för abstrakta B1-ord.
   - Arbetet görs av Opus (produktägarens val).
2. Mänsklig granskning av språket: `quality/uncertainties.md`.
3. Test på fysisk iPhone: Safari/WebKit, riktig svensk röst och "Lägg till på hemskärmen". Inget av detta är testat ännu. Från 1.0 gäller det särskilt ljudeffekter (vibrationen togs bort i 1.18.11), automatisk uppläsning i hörövningar, att övningsramen ryms på skärmen med tangentbordet uppe, och dra-till-betydelse med fingret.
4. **Test av 1.16 på iPhone** (inget är mätt på en riktig telefon): mätaren i Utvecklarverktyg (kopiera rapporten efter en vanlig dag), Uraras hopp och dess ljud, modulmenyn, svepet mellan STEM, Humaniora och Samhälle, tillbaka-pilen, den nya ikonen på hemskärmen och "En ny version är nedladdad". Kvar ur planen: kallstarten (lexikon, modulindex och bildregister laddas hela första gången), gränser i CI för starttid och paketstorlek, landmärken på stigen, egen pokal för Grundsvenska.
   - Äldre: test av 1.5 på iPhone: ljudsynken (Utvecklarverktyg → Ljudsynk), flikarnas glidning, mörkt läge, delningsbladet för säkerhetskopian och diktamen med den svenska rösten.
5. **Etapp 11c är klar och släppt i 1.15** (`docs/TRACKS_PLAN_ETAPP11.md` avsnitt 3, 4.2 och 7): Grundsvenska i 56 femordsmoduler, omsorgspasset (`changelog/2026-12-17-11c-omsorgspasset.md`; spärren `npm run tracks:order -- --focus --check` med måttet `quality/track-focus.json` håller det så) och startsidan som en rak Vardagssvenska-stig. Ordningen utan fokus är fryst och har noll okända ordformer (`quality/track-path.json`); räkna inte om den med `npm run tracks:order`. Ändras texterna i Universitetsord räknas blandmodulerna om (`npm run tracks:mixed`). Öppna frågor: Grundsvenskans rytm (var tredje universitetsdag är standard, cirka 168 universitetsdagar med 56 moduler; varannan går också) och vilken stig Urara väljer först.
6. Repetitionsmotorn, resten (numret 1.6 gick till de två systemen): repetitionsbördan (minnesmål, tak, längre intervall – produktägaren 12 december: "Vi lämnar det problemet för en senare uppdatering") och böjning utan grundform. En/ett i repetitionen och prognosen kom i 1.5. Jämför mätpunkterna i svaren med simuleringen när det finns verkliga data.
7. Offline: från 1.2 sparas bara påbörjade moduler och orden som repeteras automatiskt; resten laddas när det behövs eller med "Ladda ner allt för offline". Testa offline på iPhone.

## Saknade bilder

Inga modulord väntar i det manuella bildspåret: B5 är klar (2026-11-26, de sista 100 orden i `manualMilArch.ts`, `manualNature.ts` och `manualScience.ts`; produktägaren beslutade om 15 ord som underkänts i sista omgången: nio synonympar och undantag för resten). Tidigare B5-etapper: Avancerad matematik och Filosofi & etik (2026-11-20), Juridik & rättsväsende, Ekologi & miljö, Fysik, Matematikens grunder, Väder & klimat, Kemi, Medier & samhällsdebatt, Ekonomi & arbetsliv, Utbildning & lärande, Landskap & geologi, Historiska epoker, Civilisationer, Politik & demokrati och Religion & idéhistoria (2026-11-21). Efter två underkända omgångar gäller produktägarens regel: synonympar (`conf.py`) eller undantag (`waived`), se produktionsbriefen. Produktägaren beslutade 2026-11-21 om de 22 ord som underkänts två gånger: synonympar eller undantag (`blindTest.result: "waived"`), se `quality/visual-manual-notes.md`. Kö: `npm run audit:content -- --backlog` → `quality/backlog/ord-utan-bild.json`. Förväxlingar från blindtesten: `quality/visual-manual-notes.md`.

## Öppna osäkerheter

Flyttade till `quality/uncertainties.md`. Kvalitetsmåtten per ämnesgrupp: `npm run audit:content -- --report` → `quality/report.md`.

## Kom ihåg

- **Arbetsform (produktägarens regler):**
  - En etapp per session. När en release eller ett överämne är inlagt: uppdatera den här filen, stanna och be produktägaren starta en ny session.
  - Högst tre ämnesgrupper skrivs parallellt. Nästa grupp startas först när en är inlagd i integrationsgrenen.
  - En bild får högst två blindtestomgångar, se `CONTENT_GUIDELINES.md` → *Blindtest*.
  - Rutinsteg körs med låg ansträngningsnivå: registrera blindtest, uppdatera changelog och status, köra tester och bygga.
  - Byt aldrig till en lättare modell för svensk eller japansk text eller för bilder utan att fråga produktägaren.
- **Release:**
  - Varje sammanslagen uppdatering får ett eget versionsnummer (1.19.1, 1.19.2 …; en större etapp 1.20). Skriv aldrig *Osläppt*.
  - versionsnummer i `package.json`, `package-lock.json` (rad 3 och 9) och `APP_VERSION` i `src/config/appConfig.ts`
  - `public/sw.js` ändras inte längre per release (kvalitetsplanen A3).
  - en ny fil i `changelog/` (se `changelog/README.md`), en rad överst i `docs/VERSION_HISTORY.md`, den här filen och `ROADMAP.md`
  - Kör `npm run typecheck && npm test && npm run validate:content && npm run audit:content -- --check && npm run build && npm run e2e`.
- **Git:** om `git status` visar opushade commits trots att pushen lyckades, jämför med `git ls-remote origin <gren>` och uppdatera spårningsreferensen.
- **Lärdomar ur produktionen** (0.38–0.66, B5–B6: integration av grupper, blindtest, agenter, testtidsgränser): flyttade till `docs/PRODUCTION_NOTES.md`. Läs dem före ny modul- eller bildproduktion.
- **Långa ord:** rubrikord med `.fit-word` i en `.fit-box` krymper så att ordets längsta del får plats (`components/fitWord.ts`). Använd samma mönster för nya ställen som visar ett ord i stor storlek.
- Regler för innehåll och bilder står i `CONTENT_GUIDELINES.md`, för kod i `ARCHITECTURE.md`, och produktionsarbetet i `docs/PRODUCTION_BRIEF.md`.
