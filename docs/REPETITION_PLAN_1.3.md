# Repetitionsmotorn: plan för hur den ska byggas

2026-12-10. Skriven av Claude (Fable, hög ansträngningsnivå) på produktägarens beställning. Underlag: Swechan 1.2 (`main`, 62631772), japanska appen 0.15 (`main`, 081521b), rapporten "Vad Swechan bör ta efter från japanska appen", `plans/pedagogik-1.1.md` och `plans/prestandaplan-1.2.md`. Ingen kod är ändrad. Uppdaterad samma dag med produktägarens svar på frågorna i avsnitt 9. Siffrorna om arbetsbörda kommer från simuleringar som jag har kört mot den verkliga modulföljden. Metoden och begränsningarna står i bilaga A, och skripten ligger i `plans/repetitionsmotor-sim/`.

## 1. Sammanfattning

**Slutsats:** algoritmen (FSRS) är rätt och ska ligga kvar. Det som måste byggas om är vad som schemaläggs. I dag får ett ord upp till tre repetitionskort (betydelse, stavning, böjning). Med en modul om dagen kräver det ungefär 340 repetitioner per dag efter ett år. Taket är 25 till 75. Ingen ordningsregel kan lösa det: efter ett år är då 72 till 92 procent av alla kort förfallna.

Planen har fem bärande delar:

1. **Ett repetitionskort per betydelse, där färdigheterna turas om.** Så gör japanska appen. Behovet efter ett år sjunker från cirka 340 till cirka 125 repetitioner per dag (cirka 105 med minnesmålet 85 procent). Lyssna, förstå, skriva och böja prövas i tur och ordning på samma kort, och ordet räknas som aktivt behärskat först när varje färdighet är bevisad.
2. **Tät start och ärliga besked.** Kortet skapas när steg 1 är klart, första repetitionen kommer alltid nästa dag, den andra inom fyra dagar efter det, och ett glömt ord kommer igen nästa dag. Det kostar några procent i arbetsbörda. "Kommer igen om 4 dagar" gäller då hela ordet, inte ett av tre kort.
3. **Böjning som mönster, inte som 16 000 egna kort.** Tio böjningsmönster täcker ungefär tre fjärdedelar av alla böjbara ord. Böjningen prövas i skrivövningen (ordet ska skrivas i rätt form utan att grundformen visas), oftare för oregelbundna ord och för mönster som går dåligt.
4. **Kapaciteten syns i förväg.** Appen räknar ut hur många repetitioner den nuvarande takten kräver och visar det mot taket. Den ändrar aldrig takten själv.
5. **Motorn går att bedöma utan Urara.** En simulator i repot kör den riktiga urvals- och betygskoden över ett eller två simulerade år, och varje svar loggas så att minnesmodellen kan stämmas av mot verkligheten och ställas in efter henne.

**Tidigare beslut som står kvar:** fel på första försöket ger *Again*, äldst förfallna först vid skuld (simuleringen bekräftar att det är den bästa av de ordningar jag prövat), taket 10 till 75 med 25 som standard, en/ett-övningen med fyra ord, omprov tills rätt, Ångra och "Jag hade rätt", studiedag från 04.00.

**Det viktigaste förbehållet:** talen är bästa fall. De antar att Urara minns precis som FSRS standardmodell säger, också i skrivövningar. Om skrivandet är tio procentenheter svårare än modellen tror blir behovet ungefär 200 repetitioner per dag i stället för 125 (bilaga A). Planen har två saker som håller nere den risken: skrivprov varannan repetition i stället för varje, och en kalibrering mot hennes verkliga svar. En tredje, ett mildare betyg för svar som är nästan rätt, har produktägaren avböjt, eftersom stavningen ska sitta (5.3).

**Beslut 10 december** (avsnitt 9): motorn byggs om till ett kort per betydelse. Dagen räknas när repetitionen och modulens ordsteg och lässteg är klara, och samtalet blir frivilligt. Nästan rätt i en skrivövning ger fortfarande *Again*, och ordet ska skrivas rätt innan passet är slut. Dagens repetition är det som förfallit, högst taket och lägst 10, och fylls inte längre upp till det valda antalet. Alla fyra frågorna är därmed besvarade, och planen är underlag för version 1.3.

**Varför nu:** utvecklingsläget nollställer fortfarande progressionen vid varje version. Det här är det sista tillfället då kortmodellen kan bytas utan att riktig användardata behöver flyttas.

## 2. Målbilden och vad den kräver av motorn

Målbilden så som den står i repot:

- **`README.md`:** Swechan ska bygga ett stort svenskt ordförråd för en japansktalande användare. Varje dag består av repetition av tidigare ord och en ny modul med 15 till 20 ord i tre steg.
- **`PEDAGOGY.md`:** aktiv framplockning, utspridd repetition, separata aspekter av ordkunskap (form, betydelse, användning; förstå och själv använda), ord i sammanhang. Fyra kunskapsnivåer, där "långsiktigt befäst" är den högsta. Appen påstår aldrig att ett ord är permanent inlärt, och den ändrar aldrig takten utan användarens godkännande.
- **`SWECHAN_0_4_CLAUDE_HANDOFF.md` avsnitt 6:** varje ord ska kunna tränas på betydelse, stavning och böjning, läsas i sammanhang och användas i samtal. Dagen räknas först när både repetitionen och modulen är klara.
- **`ARCHITECTURE.md`:** local-first utan server, bevara användardata, konfiguration före hårdkodning, inga knappar utan funktion, tester för allt som rör repetitionen.
- **Produktägarens besked 9 december:** appen görs för en användare, Urara, som inte kan prova den under utvecklingen.

Av det följer sex krav på motorn. Planen prövas mot dem.

| # | Krav | Innebörd |
|---|---|---|
| K1 | Orden ska fastna | Varje inlärt ord ska nå och hålla sig på "långsiktigt befäst" med så få repetitioner som möjligt. |
| K2 | Bördan ska rymmas | Det motorn kräver per dag ska rymmas i det tak användaren valt. När det inte gör det ska appen säga det i förväg. |
| K3 | Bevis, inte igenkänning | Ett ord räknas som kunnat först när det plockats fram på ett sätt som inte går att gissa, i varje färdighet som gäller för ordet. |
| K4 | Ärligt och förutsägbart | Appen säger när ordet kommer igen och varför, och ändrar aldrig takten själv. |
| K5 | Tåligt | Missade dagar, tidszonsbyte, rättat innehåll, säkerhetskopior, flera års data och tiotusentals kort. |
| K6 | Bedömbart utan användaren | Varje regel har ett test, och varje ändring av reglerna kan prövas i simulering innan den släpps. |

## 3. Nuläget i siffror

### 3.1 Innehållet

| Mått | Värde |
|---|---:|
| Moduler | 2 021 |
| Ordplatser i modulerna | 33 286 (16,5 per modul) |
| Unika betydelser bland dem | 20 685 |
| Ordplatser som är ett ord från en tidigare modul | 12 601 (38 %) |
| Repetitionskort om allt lärs in med dagens modell | 54 437 (2,6 per betydelse) |
| varav betydelse / stavning / böjning | 20 685 / 17 337 / 16 415 |
| Nya kort per modul, de första 365 modulerna | 39 |
| Nya betydelser per modul, de första 365 modulerna | 15 |
| Nya betydelser per modul efter modul 1 000 | cirka 8 |

### 3.2 Arbetsbördan

Simulerad användare som gör en modul om dagen, i modulernas rekommenderade ordning, och som minns precis så som FSRS antar (bästa fallet).

**Repetitioner som förfaller per dag när allt hinns med:**

| Upplägg | Dag 30 | Dag 90 | Dag 180 | Dag 365 | Dag 730 |
|---|---:|---:|---:|---:|---:|
| I dag: tre kort per ord, minnesmål 90 % | 77 | 156 | 205 | 338 | 338 |
| Ett kort per betydelse, 90 % | 39 | 70 | 96 | 127 | 134 |
| Ett kort per betydelse, 85 % | 35 | 63 | 79 | 105 | 109 |

**Läget efter ett år när taket gäller (äldst förfallna först):**

| Upplägg | Tak | Förfallna kort | Befästa kort |
|---|---:|---:|---:|
| I dag | 25 | 13 135 av 14 283 | 16 % |
| I dag | 75 | 10 352 av 14 283 | 46 % |
| Ett kort per betydelse, 90 % | 25 | 4 306 av 5 488 | 40 % |
| Ett kort per betydelse, 90 % | 75 | 1 364 av 5 488 | 82 % |
| Ett kort per betydelse, 85 % | 75 | 915 av 5 488 | 85 % |

"Befäst" betyder här stabilitet på minst 21 dagar och minst 80 procents beräknad chans att minnas ordet i dag. Raderna för ett kort per betydelse är körda med schemareglerna i 5.4. Utan tak blir 92 procent av korten befästa efter ett år.

**Slutsatser:**

- Dagens modell klarar ungefär en modul var fjärde dag med taket 75, och en modul var trettonde dag med taket 25. En modul om dagen går inte ihop, hur korten än ordnas.
- Ett kort per betydelse är den enskilt största åtgärden. Den minskar behovet med nästan två tredjedelar.
- Inte heller det räcker för en modul om dagen i längden. Med taket 75 håller det i ungefär tre månader med minnesmålet 90 procent och ungefär fem månader med 85 procent. Sedan växer skulden. Se avsnitt 5.9 om takten.

### 3.3 Övriga brister i dagens motor

| # | Brist | Var | Följd |
|---|---|---|---|
| B1 | Korten skapas först när modulens alla tre steg är klara. | `moduleService.completeStep` | Görs steg 1 i dag och samtalet i övermorgon börjar minnesklockan två dagar för sent. Görs samtalet aldrig kommer orden aldrig in i repetitionen. |
| B2 | Första repetitionen kommer efter två till tre dagar. | FSRS första intervall efter *Good* | Japanska appen tar första repetitionen dagen efter. Betyget i steg 1 sätts minuter efter att ordet visats och säger lite om vad som sitter i morgon. |
| B3 | 38 % av ordplatserna är ord som redan har kort. De övas i steg 1, men svaren påverkar inte schemat, och första frågan kommer direkt efter att ordet visats. | `addWordsToReview` (befintliga kort rörs inte), `buildLearnPlan` | En riktig framplockning efter veckor går förlorad som mätpunkt, och tid läggs på att presentera ord hon kanske kan. |
| B4 | Böjningsövningen visar grundformen. | `genInflection` (`prompt: lemmaLabel(e)`) | Böjningskortet prövar ett mönster, inte om ordet sitter. 30 % av alla kort går åt till det. Ett uppslagsord med två betydelser får två böjningskort som prövar samma sak. |
| B5 | "Kommer igen om 4 dagar" gäller ett av ordets kort. | `describeReviewNext` | Ett annat kort för samma ord kan komma i morgon. Beskedet stämmer inte med vad hon upplever. Det var just den sortens otydlighet som japanska appen rättade i 0.14. |
| B6 | Lyssning prövas bara när slumpen väljer en hörövning för betydelsekortet. En/ett prövas aldrig i repetitionen. | `exerciseTypeFor` | Att förstå ordet i tal är en egen färdighet. Det finns ingen garanti för att den prövas. |
| B7 | Varje rätt skrivet svar på ett inlärt kort ger *Easy*, utan tidsvillkor. | `ratingFor` | Med ett kort per betydelse skulle hälften av alla rätta svar bli *Easy* och intervallen växa för fort. |
| B8 | Dagens plan läser alla kort och hela svarshistoriken. | `liveCards`, `getDifficultCardIds`, `ReviewHub`, `pool` i `ReviewSession` | Går bra med hundratals kort. Med 20 000 kort och hundratusentals svar blir starten långsam. Japanska appen fick samma problem i 0.13. |
| B9 | Skulden syns först när den finns (varning vid 40). | `reviewLoad` | Appen kan inte säga vad den nuvarande takten leder till. |
| B10 | Minnesmodellen har standardvärden och stäms aldrig av. | `fsrsScheduler.ts` | Statistiken visar andel rätt, men inte om modellens förutsägelser stämmer för Urara. |
| B11 | Dagens repetition fylls alltid upp till det valda antalet med ord som inte förfallit. | `selectReviewCards` | Med taket 75 och 30 förfallna ord görs 45 repetitioner med litet värde varje dag. |

## 4. Lärdomar från japanska appen som styr designen

Produktägaren är nöjd med hur japanska appens repetition fungerar. Båda apparna kör FSRS, så skillnaden ligger i reglerna runt algoritmen. De här tar jag med:

| Lärdom | Så gör japanska appen | I den här planen |
|---|---|---|
| Ett ord, ett schema | Ett kort per ord. Repetitionerna turas om mellan skriva, lyssna och översätta. | Avsnitt 5.1 och 5.2. |
| Bevis per färdighet | Ordet är "Kan" först när lyssna, läsa och skriva har klarats vid en riktig repetition. Flerval räknas inte. | Avsnitt 5.2 och kunskapsnivåerna i 5.11. |
| Tät start | Fem övningar samma pass, sedan dagligen tills färdigheterna är bevisade. | Första repetitionen nästa dag, den andra inom fyra dagar, sedan FSRS (5.4). Daglig repetition tills allt är bevisat tas inte över, se 5.4. |
| Fel rättas genast och igen | Omprov i passet tills rätt, och ordet kommer i morgon. Bara första felet ändrar schemat. | Omprov finns. Nytt: ett glömt ord kommer alltid nästa dag (5.4). |
| Problemord | Två fel bland de fem senaste svaren ger daglig repetition tills tre rätt i rad. | Avsnitt 5.7, med gräns på tre dagar i stället för daglig. |
| Äldst först, slump inom dagen | Det som förföll en tidigare dag går först. Inom samma dag slumpas ordningen. | Avsnitt 5.5. |
| Avstånd mellan lika ord | Minst tre frågor mellan samma ord. Förväxlade ord och samma ämne hålls isär. | Finns sedan 1.0, behålls. |
| Extra övning rör inte schemat | Övning utöver det som förfallit ändrar ingenting. | Avsnitt 5.5: ingen utfyllnad över golvet. |
| Ärliga besked | "I morgon", aldrig timmar. Säger varför ordet kommer snart. | Finns. Blir sant på ordnivå med ett kort (5.1). |
| Långsam skrivning är inte dålig kunskap | Ingen tidsgräns i skrivövningar (rättat i 0.3). | Ingen tidsbaserad *Easy* (5.3). |
| Pedagogik får inte göra appen seg | Hela kön ordnades om efter varje svar (0.12), rättat och vaktat av test (0.13). Starten läser en dagssummering, inte alla svar. | Avsnitt 5.12. |
| Varje rättning får ett test | "I morgon" klockan 01.00, fältet som inte backar, kön som inte växer kvadratiskt. | Varje regel i avsnitt 5 har ett test i etapplanen. |

En sak gör japanska appen som Swechan inte bör ta över rakt av: tid som mått på passet (5 till 20 minuter). Produktägaren har nyss bestämt ett tak i antal, och det behålls.

## 5. Designen

### 5.1 Ett repetitionskort per betydelse

Varje betydelse (`senseId`) får ett enda repetitionskort med ett enda FSRS-tillstånd. Kortet har ett spår:

- **Aktivt ord:** ordet ska kunna förstås i text och tal, skrivas och (om det böjs) böjas.
- **Passivt ord:** ordet ska kunna förstås i text och tal.

Spåret kommer från modulens `active`-flagga. Är ordet aktivt i någon modul hon gjort är kortet aktivt.

På kortet sparas dessutom **bevis per färdighet**: när färdigheten senast klarades och senast missades vid en riktig repetition. Det är små fält på kortet, inte egna scheman.

**Varför ett kort och inte tre:**

1. *Bördan* (K2). Se avsnitt 3.2.
2. *Kunskapen hänger ihop.* Den som kan skriva ordet utifrån den japanska betydelsen känner också igen det i text. Det är redan principen bakom 1.1-regeln att rätt stavning klarar betydelsekortet (Laufer och Goldstein 2004). Tre oberoende scheman låtsas att de tre sakerna glöms var för sig.
3. *Beskedet blir sant* (K4). "Kommer igen om 4 dagar" gäller ordet.
4. *Motorn blir enklare.* Regeln "stavning klarar betydelsen", regeln "helst ett kort per ord och dag" och dubbla böjningskort för samma uppslagsord försvinner, eftersom problemen de löser inte längre finns.
5. *Det är beprövat.* Det är japanska appens modell, och den fungerar för produktägaren.

**Vad det kostar:** ett schema för flera färdigheter är grövre. Ett ord som känns igen lätt men är svårt att skriva får sitt schema av det svåraste. Det är avsiktligt: för ett aktivt ord är det skrivandet som ska sitta. Risken åt andra hållet (lätta övningar ger långa intervall, och sedan faller skrivprovet) hanteras av reglerna i 5.2 och mäts per färdighet i 5.10. Den är planens största osäkerhet och är känslighetsprövad i bilaga A.

**Alternativet** är att behålla tre kort och koppla ihop dem hårdare: rätt stavning klarar alltid betydelsen, ett böjningskort per uppslagsord som pensioneras när mönstret sitter. Jag uppskattar behovet till cirka 185 repetitioner per dag efter ett år (inte simulerat). Det är mindre arbete att bygga, men bördan blir 50 procent högre än med ett kort, repetitionen av aktiva ord blir nästan bara skrivövningar, och lyssningen får ingen garanterad plats. Det är också känsligare: ett schema där varje repetition är ett skrivprov kräver 23 repetitioner per ord det första året om skrivandet är tio procentenheter svårare än modellen tror, mot 14 när skrivprovet kommer varannan gång (bilaga A). Jag rekommenderar det inte.

### 5.2 Färdigheter och val av övning

| Färdighet | Övningar i repetitionen | Gäller |
|---|---|---|
| Förstå i text | ord → betydelse, betydelse → ord, bild, lucka i mening, nyans | alla ord |
| Förstå i tal | "Vilket ord hörde du?", "Vad betyder meningen?" | alla ord (läsövning när röst saknas eller "Kan inte lyssna nu" är på) |
| Skriva | japanska → skriv ordet | aktiva ord |
| Böja | japanska och en mening → skriv ordet i rätt form | aktiva ord som böjs (se 5.8) |

Övningen väljs av en ren funktion (`pickExercise`) utifrån kortet, bevisen och dagen. Reglerna, i prioritetsordning:

1. **En färdighet som missades förra gången prövas igen.** Hon ska inte kunna komma förbi ett fel genom att nästa repetition råkar bli en lättare övning.
2. **En färdighet som aldrig bevisats prövas först.** För ett nytt aktivt ord: skriva vid första repetitionen, lyssna vid den andra, sedan böja eller sammanhang. För ett passivt ord: text, sedan tal.
3. **Aktiva ord får skrivprov minst varannan repetition.** Det begränsar hur långt intervallet kan växa på lättare övningar innan skrivandet prövas igen. Tätheten är ett konfigurationsvärde (`writeEvery`, utgångsläge 2). Det är den regel som påverkar bördan mest om skrivandet visar sig svårare än modellen tror, så den ställs in vid kalibreringen (5.10).
4. **Annars den färdighet som bevisades för längst sedan.**
5. **Inom förstå i text gäller svårighetsstegen från 1.1:** igenkänning under 7 dagars stabilitet, omvänd riktning och sammanhang mellan 7 och 21, sammanhang och nyans över 21.
6. **Aldrig samma övningstyp två gånger i rad för samma ord.**

Valet är deterministiskt för kort och dag, som i dag, så att en omstart av appen visar samma övning.

**Omprovet prövar samma färdighet.** I dag väljs omprovets övning ur kortets egen typ, så ett stavningskort får alltid en skrivövning. Med ett kort per betydelse måste det bli en uttalad regel: ett ord som missades i en skrivövning får en skrivövning som omprov, och den kommer igen tills ordet är rätt skrivet. Ett felstavat ord lämnar alltså aldrig passet oskrivet (beslut 10 december). Dagen efter kommer ordet igen (S3 i 5.4), och då som skrivövning (regel 1).

Inte med i den här planen: diktamen (lyssna och skriv) och att skriva betydelsen på japanska. Båda passar in som nya övningar under samma färdigheter senare. Att rätta fri japansk text är osäkert utan en lista över godkända svar.

### 5.3 Från svar till betyg

| Svar | Betyg | Ändrat? |
|---|---|---|
| Fel på första försöket, även om andra försöket blev rätt | *Again* | Nej (beslut 10 december) |
| Rätt med ledtråd | *Hard* | Nej |
| Rätt men långsamt i flerval eller hörövning | *Hard* | Nej |
| Rätt på första försöket | *Good* | Nej |
| "Jag hade rätt" | *Good* | Nej |
| Nästan rätt i en skrivövning: ett enstaka skrivfel, fel på å, ä eller ö, eller rätt ord i fel form | *Again*, och omprov med skrivövning tills ordet är rätt skrivet | Nej (beslut 10 december) |
| Rätt skrivet på ett inlärt kort | *Good* (i dag *Easy*) | **Ändrat** |
| "Jag kan redan det här ordet" | *Easy* som första betyg | Ändrat (i dag *Good*) |

**Varför *Easy* tas bort ur repetitionen:** i dag ger varje rätt skrivet svar på ett inlärt kort *Easy*. Med ett kort per betydelse, där vartannat svar är skrivet, skulle hälften av alla rätta svar förlänga intervallet kraftigt. FSRS fungerar väl med bara *Again*, *Hard* och *Good*. Tid är ett dåligt mått för skrivna svar (japanska appens lärdom från 0.3), så det finns inget pålitligt sätt att skilja "lätt" från "rätt". Simulatorn får visa om en snävare *Easy*-regel lönar sig senare.

**Nästan rätt är fel** (beslut 10 december). Jag föreslog att ett enstaka skrivfel och rätt ord i fel form skulle ge *Hard* i stället för *Again*. Produktägaren sa nej: stavning är viktig på arbetsmarknaden, och ett felstavat ord ska repeteras innan passet är slut. Regeln från 1.1 står alltså kvar oförändrad för alla skrivna svar. Rättningen fortsätter att säga vad som var fel ("nästan, kolla å, ä och ö", "rätt ord, annan form"), och fel form ger som i dag ett extra försök i övningen utan att betyget ändras. Det som tillkommer är att omprovet alltid är en skrivövning (5.2). Kostnaden är att bördan blir känsligare om skrivandet är svårare än modellen tror. Det hanteras med tätheten för skrivprov och kalibreringen (5.10 och avsnitt 8).

**Om gissning i flerval:** en simulering där 25 procent av de glömda orden ändå får rätt genom gissning ger 93 procents verkligt minne i stället för 95, och 14 procent färre repetitioner. Felet rättar sig självt, eftersom ett bortgissat ord faller vid nästa prov. Gissning behöver alltså inget eget maskineri. Flervalets svaghet är att det prövar igenkänning och inte framplockning, och det löser regel 3 i 5.2.

### 5.4 Schemaregler runt FSRS

FSRS-6 via ts-fsrs ligger kvar bakom `Scheduler`-gränssnittet, med hela dagar och studiedag från 04.00. Runt det läggs fyra regler:

| Regel | Innebörd | Kostnad i simuleringen |
|---|---|---|
| S1. Kortet skapas när steg 1 är klart | Minnesklockan startar när orden lärts in. Att modulen blir klar är fortfarande det som räknas för dagen. | Ingen |
| S2. Första repetitionen kommer nästa studiedag, den andra senast fyra dagar efter den första | Gäller alla nya kort, också "Jag kan redan". Betyget från steg 1 sätter startvärdena, men den första riktiga mätpunkten är dagen efter. | Tillsammans med S3 upp till cirka 8 % fler repetitioner |
| S3. Ett glömt ord kommer igen nästa studiedag | Efter *Again* sätts nästa repetition till i morgon, även när FSRS föreslår längre. | Se S2 |
| S4. Problemord hålls korta | Se 5.7. | Ingen mätbar |

**Så ser starten ut** för ett ord som klaras varje gång, med minnesmålet 90 procent: repetition dag 1, dag 5, dag 28 och dag 117. Utan fyradagarsgränsen i S2 skulle den andra repetitionen komma dag 8 och den tredje dag 40. Med gränsen är skrivandet prövat dag 1 och lyssnandet senast dag 5 för ett aktivt ord, och det kostar ett par procent fler repetitioner det första året, vilket ligger inom simuleringens brus.

**Prövat men inte med:** japanska appens regel att ordet kommer varje dag tills alla färdigheter är bevisade. Ett tak på fyra dagar under de två eller tre första intervallen kostar 8 till 15 procent fler repetitioner det första året. Det är för dyrt för det den ger, eftersom den tredje färdigheten (böja eller sammanhang) ändå prövas vid den tredje repetitionen. Regeln finns som konfigurationsvärde och kan prövas i simulatorn.

**Minnesmålet** (`requestRetention`) är 90 procent i dag. 85 procent ger ungefär en femtedel färre repetitioner och ett genomsnittligt minne på 92 till 93 procent i stället för 95, men ungefär ett fel på sju repetitioner i stället för ett på tio. Intervallen blir också längre: den tredje repetitionen kommer dag 49 i stället för dag 28. 85 procent är dessutom tåligare om skrivandet är svårare än modellen tror (bilaga A). Jag föreslår ändå att 90 procent står kvar tills verkliga svar finns, eftersom fler fel per pass är en kostnad som inte syns i simuleringen, och att beslutet tas vid kalibreringen (5.10). De första tre månaderna ryms båda under taket 75.

### 5.5 Dagens urval

1. **Kandidater:** kort som förfaller senast i dag, hämtade via index på `due`. Kort som skapats i dag ingår aldrig, som nu.
2. **Fler förfallna än taket:** äldst förfallodag först. Inom samma förfallodag slumpas ordningen med dagens frö, så att ord som lärdes in tillsammans inte alltid kommer tillsammans.
3. **Färre förfallna än taket:** dagens repetition är det som förfallit. Under ett golv på 10 fylls den på med de svagaste orden som ännu inte förfallit, så att en dag alltid innehåller lite framplockning. (Beslut 10 december.)
4. **Ordningen i passet:** blandad och utspridd, som i dag (minst tre frågor mellan samma ord, förväxlade ord och samma ämne isär, bara de närmaste platserna ordnas).
5. **Planen fryses när dagen börjar,** som i dag, så att "7/25" överlever en omstart.
6. **"Repetera 10 till":** nästa tio i samma ordning. Finns ingen skuld erbjuds i stället övning i förväg på de svagaste orden.

**Om ordningen vid skuld:** det jag hittar på nätet är forumtrådar där FSRS-användare drar olika slutsatser, så jag simulerade Swechans egen situation. Antal befästa kort efter två år:

| Ordning | Lätt överlast (15 nya per dag, tak 75) | Tung överlast (38 nya per dag, tak 75) |
|---|---:|---:|
| Äldst förfallna först | 8 027 | 9 901 |
| Störst relativ försening först | 7 900 | 2 805 |
| Starkast minne först | 7 810 | 9 582 |
| Svagast minne först (regeln före 1.1) | inte körd | 2 675 |
| Halva dagen vikt åt första repetitioner, resten äldst först | 8 711 | inte körd |

Efter ett uppehåll på 14 dagar utan överlast (9 nya ord per dag, tak 75) spelar ordningen ingen roll: alla ordningar är ikapp inom ungefär två veckor. **Äldst först står kvar.** Att vika en del av dagen åt ords första repetition gav 8 procent fler befästa kort vid lätt överlast, så det blir ett uttalat experiment för simulatorn när motorn finns på plats, inte en del av första bygget.

### 5.6 Ord som återkommer i en ny modul

38 procent av ordplatserna är ord hon redan har kort för. För dem ändras steg 1:

1. Ordet **prövas först**, utan att ordkortet visas: skrivövning för ett aktivt ord, betydelse för ett passivt.
2. Svaret räknas som en **riktig repetition** av ordets kort, med den verkliga tiden sedan förra gången. FSRS hanterar både tidiga och sena repetitioner.
3. **Rätt:** ordet får en fråga till i modulens sammanhang och hoppar över resten. **Fel:** ordet presenteras och övas som ett nytt ord.

Det gör schemat sannare, steg 1 kortare i senare moduler, och utnyttjar att ett prov före en genomgång i sig är bra för minnet.

### 5.7 Problemord och förväxlingar

- **Problemord:** minst två *Again* bland ordets fem senaste repetitioner, eller minst fyra bortfall totalt. De fem senaste utfallen sparas på kortet, så ingen historik behöver läsas.
- **Åtgärd:** ordkortet visas av sig självt före omprovet (i dag en knapp, "Lär om ordet"), med jämförelsen om ordet ingår i ett förväxlat par. Intervallet hålls på högst tre dagar tills ordet klarats tre gånger i rad. Färdigheten som fallerar prövas igen (regel 1 i 5.2).
- **Varför det lönar sig:** i simuleringen behöver ungefär hälften av orden bara fyra repetitioner det första året. Den tiondel av orden som glöms oftast står för ungefär en tredjedel av alla repetitioner. Det är där en ny presentation och en jämförelse gör nytta. Gränsen på tre dagar kostar ingenting mätbart i antal repetitioner.
- **Listan "Svåra ord"** i Repetition byggs från korten, inte från hela svarshistoriken.
- **Förväxlingar** sparas och hålls isär i passet som i dag.
- "Studera inte det här ordet" väntar enligt produktägarens beslut. Fältet på kortet förbereds inte nu.

### 5.8 Böjning och en/ett

**Böjning.** Av de 15 531 uppslagsord som har böjningskort följer ungefär tre fjärdedelar tio mönster (till exempel en-ord med plural på *-er*, *-ar* eller *-or*, ett-ord utan pluraländelse, verb på *-ar*, adjektiv med *-t* och *-a*). Det är en grov indelning efter ändelser, men den visar att böjning mest är mönsterkunskap. Att öva samma mönster på tusentals egna scheman är det minst lönsamma motorn gör i dag.

- I repetitionen blir böjningsövningen en variant av skrivövningen: den japanska betydelsen och en mening med lucka visas, och ordet skrivs i rätt form. Grundformen visas inte. Ett rätt svar bevisar då både skriva och böja.
- I steg 1 får övningen visa grundformen, som i dag. Där är den stöd, inte prov.
- **Hur ofta:** var tredje skrivövning som utgångsläge när ordet har minst tio dagars stabilitet. Oftare för oregelbundna ord (starka verb, omljudsplural, oregelbundna adjektiv) och för mönster där hennes senaste svar går dåligt. Mer sällan för mönster hon klarar minst nio gånger av tio. Mönstret räknas ut ur böjningstabellen, och utfallet per mönster summeras i dagssummeringen (5.11).
- **Betyg:** rätt ord i fel form ger *Again*, som alla fel i skrivna svar (5.3). Omprovet i passet kräver samma form, och böjningen prövas igen vid nästa repetition.

**En/ett** är ren utantillkunskap per ord och prövas inte i repetitionen i dag. Produktägarens övning med fyra ord läggs in i dagens repetition, ungefär en gång per tolv uppgifter, med fyra substantiv ur dagens plan. Den är träning och ändrar inte schemat, som i steg 1. Ett missat genus sparas på kortet, ordet går först till nästa en/ett-övning, och nästa skrivövning för ordet kräver artikeln.

### 5.9 Kapacitet, prognos och vad dagen kräver

**Hållbar takt med ett kort per betydelse** (två simulerade år, bästa fallet, hela tabellen står i bilaga A):

| Tak | Minnesmål 90 % | Minnesmål 85 % |
|---:|---|---|
| 25 | En modul var femte dag håller första året. Under det andra växer skulden långsamt. | En modul var femte dag. |
| 50 | En modul var tredje dag, nätt och jämnt. | En modul var tredje dag. Varannan dag håller ungefär ett år. |
| 75 | En modul var tredje dag. Varannan dag håller nätt och jämnt. En om dagen håller ungefär tre månader. | En modul varannan dag. En om dagen håller ungefär fem månader. |

Senare moduler har färre nya ord (cirka 8 per modul efter modul 1 000, mot 15 i början), så den hållbara takten stiger med tiden. Hur mycket har jag inte simulerat. Hela katalogen på 20 685 betydelser är ett bibliotek, inte en kurs med slutdatum: med en modul om dagen tar den fem och ett halvt år.

Tabellen visar att standardtaket 25 räcker till ungefär tre nya ord om dagen. Det är inget argument för att ändra standardvärdet, som produktägaren nyss bestämt, men det är skälet till att prognosen nedan behövs: skillnaden mellan takten och taket ska synas innan skulden finns.

**Prognos** (ren funktion, visas i Repetition):

- Kommande sju dagar: hur många ord som förfaller per dag. Det är känt ur korten.
- Trend: vad den senaste tidens takt (moduler per vecka de senaste 14 dagarna) leder till om en månad, beräknat med samma kod som simulatorn.
- Texten är saklig och utan skuld, till exempel: "Med din takt behövs ungefär 60 repetitioner om dagen om en månad. Ditt tak är 50." Därunder de val som finns: höja taket, eller göra modulen på fler dagar.
- Appen ändrar ingenting själv.

**Vad dagen kräver** (beslut 10 december). I dag räknas dagen först när repetitionen och en hel modul är klara. Nytt: dagen räknas när repetitionen och modulens **ordsteg och lässteg** är klara. Samtalet är inte nödvändigt.

- Samtalssteget finns kvar i modulen och visas som frivilligt. Det kan göras samma dag eller senare och låser ingenting.
- Modulen räknas som avklarad för dagen, för sviten och för vilken modul som rekommenderas härnäst när ord och läsning är klara. Ett genomfört samtal sparas som i dag och syns på modulen.
- Korten skapas redan efter ordsteget (S1 i 5.4), så repetitionen påverkas inte av om samtalet görs.
- `PEDAGOGY.md` och kontraktet i `SWECHAN_0_4_CLAUDE_HANDOFF.md` avsnitt 6 säger i dag att dagen kräver hela modulen. De uppdateras i samma etapp.

En följd att känna till: dagen kräver fortfarande ungefär 15 nya ord, så sviten driver takten en modul om dagen. Enligt tabellen ovan håller den takten i tre till fem månader med taket 75. Jag hade föreslagit att ett enda modulsteg skulle räcka, så att takten kunde sänkas utan att sviten bryts. Med det här beslutet är det prognosen som ska säga till i tid, och valen då är att höja taket eller att låta sviten vila en dag.

### 5.10 Mätning och kalibrering

Urara kan inte ge återkoppling under utvecklingen, så motorn måste kunna mäta sig själv.

- **I varje sparad repetition** läggs till: färdigheten, den beräknade chansen att minnas ordet just då, stabilitet och svårighet före svaret, och antal dagar sedan förra repetitionen. Med det kan hela schemat räknas om från loggen.
- **Statistik:** andel rätt på första försöket per färdighet och per mognad (under respektive över 21 dagars stabilitet), bredvid minnesmålet.
- **Kalibrering:** en liten tabell som jämför vad modellen förutsade med vad som hände, till exempel "ord med 85 till 90 procents beräknad chans: 81 procent rätt". Stämmer det inte är modellen fel inställd för henne.
- **Kontrollpunkt efter cirka 1 000 repetitioner:** produktägaren exporterar en säkerhetskopia. En Claude-session kör FSRS-optimeraren på svarsloggen och föreslår personliga parametrar och minnesmål. Parametrarna läggs in som konfiguration, och korten räknas om från loggen med `reschedule` i ts-fsrs. Vid omräkningen flyttas ingen förfallodag till tidigare än i morgon, och förfallodagarna sprids så att inte allt förfaller på en gång.
- **Om skrivandet ligger klart under minnesmålet** (mer än tio procentenheter) är schemat för glest för just den färdigheten. Då finns tre åtgärder, i den här ordningen: anpassa parametrarna efter hennes svar, så att schemat siktar på det hon faktiskt klarar; ändra tätheten för skrivprov (`writeEvery`); eller godta lägre träffsäkerhet i skrivandet för ord som är nya. Tätare skrivprov är den dyra vägen (bilaga A). Motorn gör inget av detta själv. Statistiken visar läget, och valet görs vid kontrollpunkten.

### 5.11 Datamodell och migrering

| Del | I dag | Nytt |
|---|---|---|
| `cards` | `senseId\|dimension`, upp till tre per betydelse | ett per betydelse (`id` = `senseId`), med spår, bevis per färdighet, de fem senaste utfallen, senaste övningstyp och missat genus |
| `reviewEvents` | dimension, övningstyp, betyg, tid | dessutom färdighet, beräknad minneschans, stabilitet och svårighet före svaret, dagar sedan förra. Gamla fält och gamla rader står kvar. |
| `dailySessions` | plan med kort-id | oförändrad form (id är nu `senseId`) |
| Ny tabell `dayStats` | finns inte | en rad per studiedag: antal repetitioner, rätt per färdighet, bortfall, nya ord, utfall per böjningsmönster |
| Säkerhetskopia | version 2 | version 3 med `migrateBackup` |

- **`db.version(3)` med `upgrade()`:** befintliga kort slås ihop per betydelse. Stavningskortets tillstånd används om det finns, annars betydelsekortets. Tidigaste förfallodag behålls. Bevisen fylls i från de senaste händelserna. Det testas med en fullständig 1.2-datamängd, på samma sätt som `release04.migration.test.ts`.
- **Kunskapsnivåerna** räknas från kortet i stället för från hela historiken:
  - *Introducerat:* ordet har ett kort.
  - *Förstått:* förstå i text eller tal har klarats vid en repetition minst en dag efter inlärningen. I dag räcker ett rätt svar minuter efter att ordet visats.
  - *Aktivt behärskat:* dessutom skriva, och böja om ordet böjs.
  - *Långsiktigt befäst:* stabilitet på minst 21 dagar och ett rätt svar minst 21 dagar efter inlärningen, som i dag.
- `DATA_MODEL.md`, `PEDAGOGY.md` och en ny ADR i `ARCHITECTURE.md` uppdateras i samma etapp.

### 5.12 Skala och prestanda

Mål, mätta med `npm run perf:app` på 4 gånger strypt processor och en databas med 20 000 kort och 300 000 svar:

| Steg | Mål |
|---|---|
| Bygga dagens plan | under 150 ms |
| Spara ett svar | under 50 ms |
| Öppna Repetition och Statistik | under 200 ms |

- Ingen läsning av hela `reviewEvents` på vägen till dagens plan, Repetition eller Statistik. De går på korten och `dayStats`.
- Dagens kandidater hämtas via index på `due`. Kontrollen att betydelsen finns kvar i innehållet görs bara för kandidaterna.
- Felalternativens ordförråd hämtas som nycklar, inte som hela kort.
- Ett test vaktar att urvalet växer linjärt (300, 4 000 och 20 000 kort), efter japanska appens test från 0.13.

### 5.13 Simulatorn

`src/repetition/sim/` (ren kod, importeras aldrig av appen) och `npm run sim:repetition`:

- Kör **appens egna funktioner** för urval, övningsval, betyg och schema över simulerade dagar, mot en låtsasanvändare vars minne följer FSRS med valbara avvikelser: gissning i flerval, olika svårighet per färdighet, missade dagar.
- Skriver en tabell till `docs/repetition-sim.md`: behov per dag, skuld, andel befästa och verkligt minne för några fasta scenarier.
- Några snabba scenarier körs som tester och vaktar reglerna, till exempel "en modul varannan dag med taket 75 ger ingen växande skuld under 180 dagar" och "efter 14 dagars uppehåll är skulden borta inom 21 dagar".
- Mina prototypskript i `plans/repetitionsmotor-sim/` är utgångspunkten. De simulerar bara schemat, inte appens kod.

## 6. Vad som inte ändras

- FSRS via ts-fsrs bakom `Scheduler`-gränssnittet, hela dagar, studiedag från 04.00.
- Fel på första försöket ger *Again*, också när svaret var nästan rätt. Ledtråd och långsamt flervalssvar ger *Hard*.
- Äldst förfallna först vid skuld. Taket 10 till 75, standard 25.
- Dagens plan fryses när dagen börjar. Ord som lärts i dag repeteras inte i dag.
- Omprov tills rätt utan att schemat ändras, "Öva igen", Ångra och "Jag hade rätt".
- Svarsrutan, övningsramen, ljud, svit och spridningen av frågor.
- En/ett-övningen med fyra ord i steg 1.
- Ordens och modulernas ID:n, säkerhetskopians innehåll (utökas, inget tas bort).
- Appen ändrar aldrig takten själv.

Tre regler från 1.1 går upp i den nya modellen: "stavning klarar betydelsen" behövs inte med ett kort, svårighetsstegen blir en del av övningsvalet, och "Lär om ordet" blir automatisk för problemord.

## 7. Etapper

Varje etapp ska gå att bedöma utan Urara: med tester, simulatorn och ett prov av produktägaren på telefonen. `npm run typecheck && npm test` före varje commit, och `npm run build && npm run e2e` efter ändringar i huvudflödet.

**Version 1.3: motorn**

| Etapp | Innehåll | Klart när |
|---|---|---|
| E0. Simulator och mätpunkter | `src/repetition/sim/`, `npm run sim:repetition`, de nya fälten i `reviewEvents` (inget index, ingen ny databasversion). Ingen ändring av beteendet. | Simulatorn återger dagens motor ungefär som tabellerna i 3.2. `docs/repetition-sim.md` finns. |
| E1. Ett kort per betydelse | `db.version(3)` med migrering och `migrateBackup`. Bevis per färdighet. `pickExercise` (5.2). Betygstabellen (5.3). Kunskapsnivåer och "Svåra ord" från korten. Besked på ordnivå. Statistik per färdighet. | Migreringstest med 1.2-data. Tester för varje regel i 5.2 och 5.3, bland annat att ett felstavat ord får skrivövning som omprov tills det är rätt. Simulatorn visar behovet i 3.2 (cirka 125 per dag efter ett år). e2e-flödet går igenom. |
| E2. Schemaregler och urval | S1 till S4 (5.4). Urval via index, slump inom förfallodag, golv i stället för utfyllnad (5.5). Problemord (5.7). | Test per regel, bland annat: kort skapas efter steg 1, första repetitionen dagen efter också klockan 01.00, glömt ord i morgon, problemord högst tre dagar. Andra repetitionen senast fyra dagar efter den första. Simulatorn: S2 och S3 kostar under 10 %. |
| E3. Återkommande ord | Prov före presentation, svaret räknas som repetition (5.6). | Test: ett ord med kort får en riktig repetition i steg 1 och hoppar över presentationen vid rätt svar. Steg 1 i en sen modul blir mätbart kortare. |

**Version 1.4: böjning, kapacitet och skala**

| Etapp | Innehåll | Klart när |
|---|---|---|
| E4. Böjning och en/ett | Böjning i skrivövningen utan grundform, mönsternyckel och mönsterstatistik, en/ett-övning i repetitionen (5.8). | Innehållstest: varje böjbart aktivt ord får en giltig övning utan grundform, och meningen avslöjar inte ordet. Tester för betyg och för hur ofta böjning väljs. |
| E5. Prognos och dagens krav | Prognosen i Repetition (5.9). Dagen räknas efter repetitionen, ordsteget och lässteget, och samtalet blir frivilligt. `PEDAGOGY.md` uppdateras. | Prognosen stämmer med simulatorn inom 15 % på 30 dagar. Streaktesterna täcker det nya kravet. |
| E6. Skala | `dayStats`, inga helläsningar av svarshistoriken, prestandasteg för repetitionen i `perf:app` (5.12). | Målen i 5.12 nås. Linjäritetstestet är grönt. |

**Efter verklig användning**

| Etapp | Innehåll | Klart när |
|---|---|---|
| E7. Kalibrering | Kalibreringstabellen i Statistik. Efter cirka 1 000 repetitioner: parametrar och minnesmål ur loggen, omräkning (5.10). | Förutsägelserna stämmer inom fem procentenheter i varje grupp. |

**Innan Urara börjar:** utvecklingsläget (`resetProgressOnUpdate`) måste stängas av, och det är produktägarens beslut. E1 bör vara släppt före det, så att kortmodellen aldrig behöver bytas med riktig data. E0 till E3 är ungefär tre till fem arbetssessioner och E4 till E6 ungefär tre till fyra. Det är en uppskattning: E1 är störst och rör många befintliga tester (`repetition.test.ts`, `v1.test.ts`, `v11.test.ts`, `moduleFlow.test.ts`, e2e).

## 8. Risker och det som inte är prövat

| Risk | Hantering |
|---|---|
| **Ett schema för flera färdigheter kan ge fler fel i skrivövningarna än minnesmålet säger.** Det är den största osäkerheten i planen. Om skrivandet är tio procentenheter svårare än modellen tror blir det 14 repetitioner per ord det första året i stället för 8,5, det vill säga ungefär 200 per dag i stället för 125 med en modul om dagen. | Regel 1 och 3 i 5.2, mätning per färdighet och åtgärderna i 5.10. Ett mildare betyg för nästan rätt hade dämpat risken, men det är avböjt (5.3), så tätheten för skrivprov och kalibreringen bär mer. Minnesmålet 85 procent är tåligare (10 repetitioner per ord i samma fall). Den hållbara takten i 5.9 blir i det fallet ungefär 40 procent lägre. |
| **Simuleringarna antar att Urara minns precis som FSRS standardmodell.** Verkligheten kan avvika åt båda håll. Talen visar storleksordningar och jämförelser, inte löften. | Kalibreringen i E7. Prognosen i appen bygger på hennes egna kort, inte på simuleringen. |
| Fler skrivövningar tar längre tid per repetition på en telefon. | Mät tiden per uppgift i passet. Taket räknas i antal, så dagen kan bli längre än i dag med samma tal. Jag har ingen mätning av hur lång tid en repetition tar för henne. |
| Migreringen slår ihop kort fel. | Utvecklingsläget är på, så ingen riktig data finns ännu. Migreringstest med 1.2-data och återställningspunkten finns kvar. |
| Böjning utan grundform gör meningar tvetydiga (flera ord passar). | Den japanska betydelsen visas alltid, och innehållstestet i E4 går igenom alla ord. |
| Minnesmålet är inte bestämt. | 90 procent tills data finns (5.4). |
| Inget är provat på en riktig iPhone. | Gäller som tidigare. Den här planen ändrar inte ljud, ram eller tangentbord. |

## 9. Frågor och beslut

Produktägaren svarade på frågorna 10 december.

1. **Ett repetitionskort per betydelse, där färdigheterna turas om (5.1 och 5.2): ja.**
2. **Vad dagen kräver (5.9): repetitionen, ordsteget och lässteget.** Samtalet är inte nödvändigt.
3. **Nästan rätt i en skrivövning ger *Hard* i stället för *Again*: nej.** Stavning är viktig på arbetsmarknaden, och ett felstavat ord ska repeteras innan passet är slut. Det gör det redan genom omprovet, och planen lägger till att omprovet alltid är en skrivövning (5.2 och 5.3).
4. **Dagens repetition är det som förfallit, högst taket och lägst 10, i stället för att alltid fyllas upp till det valda antalet (5.5): ja.** Produktägaren bad först om en förklaring och svarade ja efter exemplet nedan.

**Fråga 4 med ett exempel.** Säg att hon har valt 50 repetitioner per dag, och att 18 ord har förfallit i dag, alltså nått den dag då motorn räknar med att de behöver repeteras.

- *Som appen gör i dag:* passet blir 50 uppgifter. 18 är de förfallna orden, och 32 är ord som motorn tar i förväg, de svagaste av dem som inte förfallit än. Svaren på dem räknas som riktiga repetitioner.
- *Förslaget:* passet blir 18 uppgifter. Det valda antalet är ett tak, inte ett mål. Har färre än 10 ord förfallit fylls passet upp till 10, så att varje dag har lite repetition. Efter passet finns "Repetera 10 till" för den som vill fortsätta.

Skälen för förslaget: ord som repeteras i förväg ger lite nytta för minnet, eftersom de ännu sitter säkert, och med taket 75 blir det annars 75 uppgifter varje dag från första veckan. Skälen emot: ett pass som alltid är lika långt är lätt att planera sin dag efter, och extra repetition skadar inte. De dagar fler ord har förfallit än taket är passet lika långt i båda fallen.

Ett beslut väntar till senare: minnesmålet 90 eller 85 procent, vid kalibreringen (5.10).

## Bilaga A. Simuleringarna

**Metod.** Skripten i `plans/repetitionsmotor-sim/` använder ts-fsrs 5.2.1 (FSRS-6, standardparametrar), samma bibliotek och inställningar som appen (`enable_short_term: false`, hela dagar), utan slumpspridning av intervallen. Den simulerade användaren minns ett ord med exakt den sannolikhet FSRS beräknar, svarar *Good* när hon minns och *Again* annars, och gör alla sina repetitioner varje dag upp till taket. Nya kort får *Good* (75 %), *Hard* (15 %) eller *Again* (10 %) som första betyg. Antalet nya kort per dag är det verkliga antalet för modulerna i rekommenderad ordning (`seq.json`, framräknat ur `src/content/data` med `seq.py`). En körning per scenario, så enskilda tal har slumpbrus på några procent.

**Vad som inte är simulerat:** appens egen kod (urval med spridning, övningsval, betyg från tid och ledtråd), omprov, ord som återkommer i en ny modul (5.6), missade enstaka dagar och betyget *Hard* i repetitionen. Flera färdigheter på ett kort är bara prövat med det enkla känslighetsprovet nedan. Alternativet med tre hopkopplade kort är uppskattat, inte simulerat.

**En sak att känna till om modellen:** FSRS-6 har en mycket flack glömskekurva i svansen. Ett kort som är hundra gånger försenat räknas fortfarande ha ungefär 50 procents chans. Därför använder jag "befästa kort" och antal förfallna som mått, inte modellens genomsnittliga minne, när läget är kraftigt överbelastat.

**Behov per nytt kort och dag** (repetitioner per dag för varje nytt kort per dag, när allt hinns med):

| Minnesmål | Dag 30 | Dag 90 | Dag 180 | Dag 365 | Dag 730 | Dag 1 095 | Genomsnittligt minne |
|---|---:|---:|---:|---:|---:|---:|---:|
| 90 % | 1,9 | 4,3 | 5,9 | 8,2 | 10,5 | 13,4 | 95 % |
| 85 % | 1,4 | 3,5 | 4,3 | 6,4 | 8,2 | 10,5 | 92 % |
| 80 % | 1,2 | 2,6 | 3,8 | 5,3 | 7,2 | 8,7 | 89 % |

**Takt och tak med ett kort per betydelse** (förfallna kort efter ett respektive två år, verklig modulföljd, schemareglerna S2 och S3 påslagna, `runG.cjs`):

| Tak | Minnesmål | Modul varje dag | Varannan dag | Var tredje dag | Var femte dag |
|---:|---|---:|---:|---:|---:|
| 25 | 90 % | 4 306 / 8 388 | 1 448 / 3 408 | 523 / 1 524 | 40 / 324 |
| 25 | 85 % | 4 032 / 7 897 | 1 220 / 2 995 | 300 / 1 189 | 17 / 62 |
| 50 | 90 % | 2 825 / 5 949 | 295 / 1 393 | 37 / 162 | 23 / 33 |
| 50 | 85 % | 2 318 / 4 951 | 97 / 757 | 31 / 55 | 32 / 50 |
| 75 | 90 % | 1 364 / 3 753 | 78 / 259 | 38 / 66 | 23 / 31 |
| 75 | 85 % | 915 / 2 500 | 68 / 71 | 32 / 65 | 32 / 37 |

Ett tal som ligger kvar på samma nivå mellan år ett och två betyder att takten är hållbar: det är då bara dagens egna repetitioner som väntar.

Med taket 75 och en modul om dagen är skulden 91 kort dag 90 och 427 kort dag 180 med minnesmålet 90 procent. Med 85 procent är den 116 kort dag 180 och 915 kort dag 365.

**Känslighet: om skrivandet är svårare än modellen tror.** Ett enkelt prov med 6 000 ord under ett år, utan tak. Vid skrivprov är chansen att svara rätt modellens beräknade chans minus ett avdrag. Vid övriga repetitioner är den modellens. Talen är repetitioner per ord det första året.

| Antagande | Minnesmål 90 % | Minnesmål 85 % |
|---|---:|---:|
| Skrivandet är som modellen tror | 8,5 | 6,7 |
| Skriva 5 enheter svårare, skrivprov varje gång / varannan / var tredje | 13,7 / 10,8 / 10,0 | 9,8 / 8,2 / 7,6 |
| Skriva 10 enheter svårare, skrivprov varje gång / varannan / var tredje | 22,7 / 13,9 / 12,0 | 14,9 / 10,1 / 8,7 |
| 10 enheter svårare, varannan, 30 % av skrivfelen är nästan rätt och ger *Hard* | 10,7 | 7,9 |
| 10 enheter svårare, varannan, 50 % av skrivfelen är nästan rätt och ger *Hard* | 9,1 | 6,7 |
| Problemord högst tre dagar (skrivandet som modellen tror) | 8,5 | inte körd |

Provet är grovt. Avdraget är detsamma oavsett hur länge sedan skrivandet prövades, vilket knappast stämmer, och jag vet inte hur stort avdraget är för Urara. Det provet visar är riktningen: bördan är känslig för hur svåra övningarna är jämfört med vad modellen tror, skrivprov varje gång är den dyraste lösningen, ett mildare betyg för nästan rätt och ett lägre minnesmål dämpar mest, och kalibreringen i E7 behövs. Det mildare betyget är avböjt (5.3). Raderna står kvar som underlag.

**Fördelningen mellan ord:** ungefär hälften av orden behöver bara fyra repetitioner det första året (tre med minnesmålet 85 procent). I genomsnitt glöms ett ord 0,9 gånger under året, och den tiondel av orden som glöms oftast står för ungefär 35 procent av alla repetitioner.

**Köra om:** `npm i ts-fsrs@5.2.1` i en tom mapp, kopiera skripten dit och kör `node runA.cjs` (behov och minnesmål), `runB.cjs` (tak, ordningar, gissning), `runC.cjs` (ordningar vid lätt överlast, uppehåll, tät start), `runD.cjs` (verklig modulföljd utan fyradagarsgränsen i S2), `runG.cjs` (verklig modulföljd med schemareglerna, tabellerna i 3.2 och ovan) samt `runE.cjs` och `runF.cjs` (känslighet).

## Bilaga B. Källor

- Swechan: `README.md`, `PEDAGOGY.md`, `ARCHITECTURE.md`, `DATA_MODEL.md`, `SWECHAN_0_4_CLAUDE_HANDOFF.md`, `src/repetition/`, `src/daily/dailySession.ts`, `src/learning/learnPlan.ts`, `src/learning/knowledge.ts`, `src/learning/exercises/generate.ts`, `src/modules/moduleService.ts`, `src/ui/screens/ReviewSession.tsx`, `src/config/appConfig.ts`, `changelog/2026-12-10-1.0-ovningarna.md`, `changelog/2026-12-10-1.1-bojning-och-pedagogik.md`.
- Japanska appen: `README.md`, `src/srs.ts`, `src/session.ts`, `src/types.ts`.
- Tidigare rapporter: "Vad Swechan bör ta efter från japanska appen" (9 december), `plans/pedagogik-1.1.md`, `plans/prestandaplan-1.2.md`.
- Laufer, B., & Goldstein, Z. (2004). Testing vocabulary knowledge: Size, strength, and computer adaptiveness. *Language Learning*, 54(3).
- Nation, I. S. P. (2013). *Learning Vocabulary in Another Language* (2 uppl.).
- Karpicke, J. D., & Roediger, H. L. (2008). The critical importance of retrieval for learning. *Science*, 319.
- FSRS och ts-fsrs: https://github.com/open-spaced-repetition
- Om ordning vid skuld (forumtrådar, inga entydiga resultat): https://forums.ankiweb.net/t/which-is-the-most-recommended-display-order-for-fsrs/65483
- Om arbetsbörda och minnesmål: https://forums.ankiweb.net/t/replace-cmrr-with-workload-vs-dr-graph-more/63234
