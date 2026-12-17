# Etapp 11: universitetsstigar med fokus

Produktägaren beslutade detta 16 december 2026 i tråden "Planera två separata ämnesspår". Etappen kommer efter etapp 10 och bygger på det som etapp 5–10 har levererat. Den ersätter inriktningen från etapp 8 (`settings.focusTrack`, där ämnet fick hälften av universitetsdagarna). Allt annat från etapp 1–10 gäller fortfarande.

Underlag: rapporten "Två separata spår: Vardagssvenska och Universitetssvenska" (https://claude.ai/artifact/Vmam1reBwCmQjgw9YiMcVS). Där står förslaget som produktägaren valde bort, och längst ner i tråden står granskningen av den här modellen. Siffrorna nedan är simuleringar med appens ordförrådskontroll på grenen för etapp 9 (`walkPath`, dagens frysta ordning).

## Modellen i korthet

- **Vardagssvenska är en stig**, som i dag.
- **Universitetssvenska är flera grova stigar.** Ett tryck på universitetskortet visar stigarna att välja mellan: **STEM**, **Humaniora** och **Samhälle**. Studiesvenska är en egen kort stig utanför dem.
- **Varje dag är en modul (med läsning) och repetitionerna.** Den rekommenderade modulen finns kvar. Vardag och universitet turas om varannan, som i dag.
- **Fokus gäller bara universitetet.** Hon kan välja en stig i fokus. Två av tre universitetsmoduler är då nästa modul i fokusstigen, och den tredje är den modul som rekommenderas naturligt, alltså nästa modul som inte är gjord i dagens ordning utan fokus. Utan fokus är vägen exakt dagens.
- **Studiesvenska är kort och tät.** Modulerna har ungefär fem ord, fler exempel och fler repetitioner. Stigen kommer var tredje universitetsdag oavsett fokus och tar slut när orden är inlärda.
- **Fri studie är tillåten.** Hon kan göra vilken modul som helst. Appen visar när ordningen bryts och vilka ord i modulen hon inte har övat.
- **Stigarna får bli klara i olika takt.** Blir det ett problem läggs fler moduler till senare.

## 1. Stigarna

Stigarna är grupper av de sex ämnesspåren i `systems.json`. Varje ämne behåller sin trappa och sin plats i dagens ordning.

| Stig | Ämnesspår och ämnen | Moduler i dag |
| --- | --- | --- |
| Studiesvenska | Studiesvenska (R08-A07) och *Ordklasser och satsdelar* | 29, blir cirka 57 (se avsnitt 3) |
| STEM | Matematik, Naturvetenskap, Teknik & data | 674 |
| Humaniora | Historia & filosofi, Språk & litteratur (R08-A01) | 304 |
| Samhälle | Samhällsvetenskap, Utbildning & lärande (R03-A04), Medier & samhällsdebatt (R03-A06) | 228 |

Antalet gäller universitetsordningen på grenen för etapp 9 (1 235 moduler) och ändras när etapp 10 är inlagd. Stigarna läggs in som en ny nivå i `systems.json` (`paths` med de ingående spåren), så att en stig går att ändra utan kod.

## 2. Ordningen och fokus

Varannan modul är vardag och varannan universitet, som i dag (`TrackPath.turn`). På en universitetsdag väljs modulen så här:

1. **Studiesvenska** var tredje universitetsdag, tills stigen är slut, med eller utan fokus (dagens rytm: dag 1 och var tredje universitetsdag).
2. **Med fokus** följer de andra universitetsdagarna mönstret *fokus, fokus, naturlig*. *Fokus* är nästa ogjorda modul i fokusstigen, i stigens egen ordning. *Naturlig* är nästa ogjorda modul i dagens universitetsordning, och den kan ligga i vilken stig som helst, även i fokusstigen.
3. **Utan fokus** är universitetsmodulen nästa ogjorda modul i dagens ordning. Då är vägen exakt som efter etapp 10.

Räknaren för mönstret räknar bara universitetsmoduler som gjordes som dagens rekommenderade modul. Fri studie flyttar varken turen mellan vardag och universitet eller räknaren (avsnitt 6). Byter hon fokus börjar mönstret om, och varje stig fortsätter där hon slutade.

Ungefär vad fokus ger på 1,5 år (274 universitetsmoduler, simulerat med *fokus, fokus, annan stig*, där annan stig turades jämnt; den naturliga modulen ger nästan samma fördelning):

| Fokus | Fokusstigen | Var och en av de andra | Fokusstigen klar vid universitetsmodul |
| --- | --- | --- | --- |
| Inget | som i dag | som i dag | – |
| STEM | 164 | cirka 40 | 1 039 |
| Humaniora | 164 | cirka 40 | 484 |
| Samhälle | 164 | cirka 40 | – |

Blir fokusstigen klar fortsätter universitetsdagarna i dagens ordning, som utan fokus.

## 3. Studiesvenska som en kort, tät stig

**Inlagt 17 december (etapp 11c del 1):** stigen heter **Grundsvenska** (produktägaren 17 december), med 56 femordsmoduler och en modul om dagen på var tredje universitetsdag. Se `changelog/2026-12-17-grundsvenska-femordsmoduler.md`.

- **Omskärning:** de 28 tiomodulerna blir ungefär 56 moduler med fem ord var. *Ordklasser och satsdelar* står kvar som den är. Orden och betydelserna är desamma; inga nya ordposter.
- **Mer övning per ord:** minst tre exempelmeningar per ord, och varje ord kommer två gånger i modulens övningar. Texten blir kortare (cirka 80–120 ord) och använder alla fem orden.
- **En dag med Studiesvenska** ger fem nya ord i stället för tio. Taket på tio nya ord om dagen står kvar.
- **Längd:** med var tredje universitetsdag tar 56 moduler ungefär 168 universitetsdagar, alltså 11 månader. I dag tar Studiesvenska cirka 5,5 månader. Vill produktägaren behålla tiden kan rytmen bli varannan universitetsdag i stället. Det är en inställning (`order.universitet.studiesvenskaEvery`), och standard är 3 tills produktägaren säger annat.
- **Regler:** kvalitetskontraktet och validatorn måste godta femordsmoduler i den här stigen (`targetWordCount` 5 i katalogen), och `CONTENT_GUIDELINES.md` och `CLAUDE.md` (regel 7, "15–20 ord") uppdateras därefter.
- **Stigen tar slut.** När alla moduler är gjorda försvinner den ur turordningen, och rutan under Kurser visar den som klar.

## 4. Texterna: "Rekommenderad före" och ett begränsat omsorgspass

Texterna är skrivna för vägen utan fokus. Med fokus kommer en modul tidigare än texten räknade med. Ett exempel: *Jordbrukets uppkomst* är i dag universitetsmodul 32 och använder *spannmål, korn, råg, mjöl* och *havre* från vardagsmodul 32, *Spannmål och gryn*. Med Humaniora i fokus kommer den universitetsdag 11, innan vardagsmodulen är gjord.

Simulerat för de första 274 universitetsmodulerna med fokus:

| Fokus | Okända ordformer | Moduler med okända ord |
| --- | --- | --- |
| Inget | 0 | 0 |
| STEM | 560 | 129 |
| Samhälle | 792 | 158 |
| Humaniora | 1 572 | 157 |

Två åtgärder, som produktägaren beslutade:

1. **"Rekommenderad före denna".** Modulens ark och modulsidan visar de moduler som lär ut de okända orden, med "Gör den här nu". Listan räknas fram i appen ur vägen hon faktiskt går (`content/newWords.ts` ger orden, var de lärs ut finns i ordningen). De streckade orden med japansk förklaring finns kvar.
2. **Omsorgspass bara där det behövs.** En text skrivs om när den med fokus skulle kräva *för många* moduler före sig. Gränsen är en inställning per kurs:

   | Kurs i stigen | En text skrivs om när den kräver fler än |
   | --- | --- |
   | Grundkurs | 2 moduler som inte är gjorda |
   | Fortsättning | 4 moduler |
   | Fördjupning | ingen gräns, inget omsorgspass |

   Räkningen görs för alla tre fokusval och utan fokus. Omskrivningen följer samma regler som omsorgspasset i etapp 6: samma betydelse, japanskan ändras med, och texten får inte bli sämre utan fokus. Stigen produktägaren väljer för Urara görs först.

`npm run tracks:order -- --focus` utökas så att den visar resultatet per stig: okända ordformer, moduler över gränsen och arbetslistan (`quality/backlog/forhandsord-fokus.json`). Måttet för vägen utan fokus (`quality/track-path.json`) gäller oförändrat, och ett nytt mått per stig och kurs får inte bli sämre efter omsorgspasset.

## 5. Kurser, belöningar och blandmoduler

- **Kurserna räknas per stig** (godkänt). Grundkurs, Fortsättning och Fördjupning finns i varje stig: *Grundkurs i STEM*, *Grundkurs i Humaniora*, *Grundkurs i Samhälle*. En modul hör till den kurs den har i dagens ordning (de första 274 universitetsmodulerna är Grundkurs och så vidare). Kursen är alltså en egenskap hos modulen, inte en plats i ordningen, och pokalen kommer när stigens moduler i kursen är gjorda.
- **Pokaler som redan är vunna** ("Grundkurs" från etapp 8) står kvar och visas som de är.
- **Kapitel och kistor** räknas som i dag, tio moduler per system.
- **Blandmoduler** fungerar som i etapp 9. En blandmodul kan vänta länge när det andra ämnesspåret ligger i en stig utanför fokus. Ett exempel: *Medeltida kungamakt* (Humaniora) kräver steg 46 i Samhällsvetenskap och öppnas med Humaniora i fokus först vid universitetsmodul 504. Låset hoppar över den tills den är öppen. Det är godkänt.

## 6. Fri studie

- Hon kan öppna och göra vilken modul som helst under Kurser eller på en stig, även långt fram, och även i en stig utan fokus.
- **Appen visar att ordningen bryts:** arket och modulsidan säger "Utanför ordningen" när modulen inte är dagens rekommenderade, och visar orden i modulens texter som hon inte har övat (förhandsorden från 1.7) och "Rekommenderad före denna".
- En modul som är gjord i förväg hoppas över när vägen kommer dit.
- Fri studie flyttar inte turen mellan vardag och universitet och inte fokusmönstret. Det kräver att en avklarad modul sparar om den gjordes som rekommenderad. Min kö fungerar som i dag.

## 7. Vyn

- **Startsidan:** Vardagssvenskans stig, rak och utan växling mellan sidorna. Överst står de två korten som i dag. Det blå kortet öppnar universitetsvyn.
- **Universitetsvyn:** Studiesvenska, STEM, Humaniora och Samhälle som kort med framsteg, nästa modul och kurs. En stjärna markerar fokus, och fokus väljs eller tas bort där. Ett tryck på en stig visar den stigen, rak och i stigens färg.
- **Dagens pass** under stigen är detsamma: en modul (orden och läsningen) och repetitionerna (orden och en tidigare text), i valfri ordning. Modulen är dagens rekommenderade, vilken stig den än kommer från, och knappen säger vart den leder.
- **Kurser:** systemen överst som i dag. Under Universitetssvenska står stigarna, med ämnena och kurserna i varje stig.

## 8. Data och tester

- `settings.focusTrack` (etapp 8, ett av sex spår) ersätts av `settings.focusPath`: `stem`, `humaniora`, `samhalle` eller inget. En ny `db.version(n)` med `upgrade()` gör om ett gammalt val till stigen som spåret hör till (natur, matematik, teknik → STEM; historia → Humaniora; samhällsvetenskap, studier → Samhälle).
- Avklarade moduler får ett fält för om de gjordes som dagens rekommenderade modul. Gamla poster räknas som rekommenderade.
- `migrateBackup` och `DATA_MODEL.md` uppdateras; en säkerhetskopia från före etapp 11 läses in utan förlust.
- Tester: valet av modul (varannan, Studiesvenska var tredje universitetsdag, *fokus, fokus, naturlig*, utan fokus identiskt med etapp 10), fri studie som inte flyttar turen, byte av fokus, kurser per stig och pokaler, uppgraderingen och säkerhetskopian. E2e: universitetsvyn, välja fokus, en modul utanför ordningen med "Rekommenderad före denna".

## Läget 17 december 2026

11a och 11b är inlagda i 1.14 (`changelog/2026-12-17-1.14-universitetsstigar.md`). Tre beslut som togs under bygget, och som produktägaren kan ändra:

- **Min kö räknas som fri studie.** En modul ur kön flyttar inte turen eller fokusmönstret, eftersom den inte är vägens egen modul för dagen. Kön fungerar i övrigt som förut.
- **Den naturliga modulen tas utanför Studiesvenska**, så att Studiesvenska bara kommer på sina egna dagar.
- **Startsidan** är kvar som stigen med två sidor. Den raka Vardagssvenska-stigen görs i 11c, eller tidigare om produktägaren vill. *Gjord i 11c (`changelog/2026-12-17-11c-startsidan.md`): startsidan visar bara Vardagssvenska, och på en universitetsdag väntar Urara vid nästa Vardagssvenska-modul.*

Siffrorna i avsnitt 4 är nu räknade med appens regel (*fokus, fokus, naturlig*) på ordningen efter etapp 10: STEM 321, Humaniora 1 142 och Samhälle 522 okända ordformer i de första 274 universitetsmodulerna, och 140 texter över gränsen.

**Omsorgspasset (11c, 17 december):** klart. Räknat med blandmodulernas lås som i appen var det 135 texter över gränsen; nu är det 0, och okända ordformer i de första 274 är STEM 286, Humaniora 819 och Samhälle 441. Måttet per stig och kurs står i `quality/track-focus.json` och kontrolleras i CI (`npm run tracks:order -- --focus --check`). Se `changelog/2026-12-17-11c-omsorgspasset.md`.

## 9. Arbetsordning

Etappen är stor och delas i tre sessioner, en åt gången enligt projektets regler:

1. **11a, stigar och ordning:** `paths` i `systems.json`, valet av modul med fokus, fri studie, datamodellen, tester. Ingen ny text.
2. **11b, vyn:** startsidan, universitetsvyn, Kurser, kurser per stig, "Utanför ordningen" och "Rekommenderad före denna".
3. **11c, innehåll:** Studiesvenska skuren i femordsmoduler, och omsorgspasset för texterna över gränsen, Grundkursen först och den valda stigen först.

## Öppna frågor

- **Studiesvenskans rytm:** var tredje universitetsdag (cirka 11 månader med femordsmoduler) eller varannan (cirka 7,5 månader). Standard är var tredje.
- **Vilken stig Urara väljer först**, om det är känt. Den stigens omsorgspass görs först.
