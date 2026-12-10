# Pedagogik

Swechan är primärt ett **ordförrådsprogram** för en japansktalande vuxen. Grammatik behandlas bara i den mån den behövs för att förstå, böja och använda orden.

Nedan skiljs tydligt mellan **forskningsstödda principer** och **designval/experimentella funktioner**. Referenserna är översiktliga; de är inte en fullständig litteraturgenomgång.

## Forskningsstödda principer och hur de är implementerade

| Princip | Stöd (urval) | Implementation |
|---|---|---|
| **Aktiv framplockning** (retrieval practice) | Roediger & Karpicke (2006); Karpicke & Roediger (2008) | Nästan alla moment kräver att man plockar fram svaret (val, skrivning, böjning) i stället för att bara läsa. |
| **Utspridd repetition** (spacing) | Cepeda m.fl. (2006), metaanalys | FSRS schemalägger varje kort individuellt utifrån svarshistorik (`repetition/`). |
| **Separata aspekter av ordkunskap** (form, betydelse, användning; receptiv vs produktiv) | Nation (2013), *Learning Vocabulary in Another Language* | Separata kort för betydelse, stavning och böjning; aktiva vs passiva ord. |
| **Ord i meningsfulla sammanhang** | Nation (2013); Webb & Nation (2017) | Exempelmeningar, kontextövningar, sammanhängande lästext där alla målord förekommer. |
| **Hög textförståelse för läsning** (~95–98 % kända ord) | Laufer (1989); Hu & Nation (2000) | Automatisk kontroll (`vocabularyCheck.ts`): lästexter och frågor får bara innehålla grundord, förkunskapsord och modulens målord. |
| **Begränsat definitionsordförråd** | Inlärarordböcker som *Longman* och *Oxford Advanced Learner's* definierar med ~2 000–3 000 vanliga ord; en definition med okända ord hjälper inte | Definitioner får bara använda grundordförrådet och redan inlärda ord; ordningen i modulen är inlärningsordningen. |
| **Återkoppling som hjälper vidare** | Hattie & Timperley (2007); Shute (2008) | Fel svar → uppmuntran + ledtråd, *inte* direkt facit; andra felet → rätt svar + förklaring. Specifik återkoppling för å/ä/ö, fel böjningsform och stavfel. |
| **Explicit undervisning av ord + förklaring av begrepp** | Nation (2013) | Ordintroduktion med definition på svenska och japanska; begreppsord (`concept: true`) får fylligare förklaring. |
| **Modersmålsstöd för förståelse** | Nation (2013) om L1-glosor för betydelse | Japanska glosor och förklaringar med furigana; frivilliga japanska grammatiknoteringar om skillnader (genus, bestämd form, partikelverb …). |

## Inlärningskedjor (0.2)

Moduler kan bygga på varandra (`prerequisites`). En förkunskapsmodul lär ut de ord som en svårare modul behöver för sina förklaringar och texter (t.ex. *Material och ämnen* → *Atomer och molekyler*). Kedjan är en **rekommendation**: *Dagens modul* följer den, men alla moduler kan öppnas när som helst (spec 12.4). Ord från tidigare moduler som förekommer i förklaringar går att trycka på för uppslagning.

## Designval (rimliga men inte direkt bevisade i just denna form)

- **15–20 ord per modul och förlopp per del** (0.3.1): användaren upplevde 25 ord och "32/122" som demoraliserande. Kortare moduler och en stapel som bara visar den aktuella delen (~5 ord) gör framstegen tydligare utan att minska antalet repetitioner per ord.

- **Fråga direkt efter introduktionen** (1.0, från den japanska appen): varje ord introduceras och prövas genast, sedan kommer nästa ord. Efter en del med minst tre ord drar man orden till deras betydelse (övning, inte bevis: räknas inte i betyget). Därefter lyssning eller betydelse → ord, sammanhang eller hörförståelse av en mening, och sist böjning och nyans.
- **Fel övning kommer tillbaka tills den är rätt** (1.0), några frågor senare. Bara första svaret räknas, så omprov ändrar inte schemat. "Öva igen" i svarsrutan lägger tillbaka en rätt övning en gång.
- **Betyg från svarstid och ledtråd** (1.0, skärpt i 1.3): fel på första försöket → *Again* (även när andra försöket blev rätt och även när ett skrivet svar nästan var rätt, produktägaren 10 december: stavningen ska sitta), rätt men långsamt eller med ledtråd → *Hard*, annars *Good*. *Easy* finns inte längre i repetitionen; bara "Jag kan redan" i steg 1 ger *Easy* som första betyg. Gränserna per övningstyp (`PACE`) är rimliga uppskattningar, inte uppmätta.
- **Svit räknar bara rätt på första försöket** (beslut 2 december). Den ska belöna att man kan ordet, inte att man gissar sig fram.
- **Batchar om 5 ord i steg 1** med introduktion → igenkänning → kontext/produktion → form/nyans. Varierade övningstyper och omkastad ordning så att samma ord inte kommer två gånger i rad (inspirerat av forskning om varierad övning/interleaving, men effekten för just ordinlärning i detta format är inte fastställd).
- **Initialt FSRS-betyg från steg 1** (1.3): ordets svagaste resultat i steg 1 (första-försöket-rätt → *Good*, rätt efter ledtråd → *Hard*, fel → *Again*; inte övat → *Hard*), och *Easy* för "Jag kan redan". Kortet skapas när steg 1 är klart (S1), och första repetitionen är alltid nästa studiedag (S2).
- **Max 2 försök** innan facit visas (konfigurerbart i `learnConfig.maxAttempts`), samt alltid möjlighet att välja "Jag vet inte" (1.0: i kantmenyn i flervalsfrågor, bredvid Kontrollera i skrivövningar).
- **Tidig repetition** när färre än dagens mål är förfallna: FSRS får den verkliga förflutna tiden och ökar stabiliteten mindre än vid en repetition i tid (algoritmens egen hantering).
- **Ett kort per ord** (1.3, `docs/REPETITION_PLAN_1.3.md`): varje betydelse har ett schema, och färdigheterna turas om (`repetition/engine.ts`): en färdighet som missades senast testas igen; aldrig bevisade färdigheter i ordning (aktiva ord: skriva, lyssna, böja, förstå i text; passiva: text, lyssna); aktiva ord skrivs minst varannan repetition; annars den färdighet som bevisades för längst sedan. Böjning testas när ordet har minst 10 dagars stabilitet. Aldrig samma övningstyp två gånger i rad. Omprovet testar samma färdighet: ett felstavat ord skrivs igen tills det blir rätt, innan passet är slut.
- **Schemaregler runt FSRS** (1.3): S2 andra repetitionen senast fyra dagar efter den första; S3 ett glömt ord kommer nästa studiedag; S4 ett svårt ord (minst två *Again* bland de fem senaste eller minst fyra glömskor) hålls inom tre dagar tills det klarats tre gånger i rad, och ordkortet visas före omprovet.
- **Ord som redan finns** (1.3): ett ord i en ny modul som redan har ett kort prövas först, utan ordkort (skrivs om kortet är aktivt, annars förstås). Svaret räknas som en riktig repetition. Rätt: en kontextfråga och resten hoppas över. Fel: ordet presenteras som nytt.
- **Sammanblandade ord**: om samma par blandas ihop ≥2 gånger visas en jämförelse.
- **Konversation med ChatGPT**: prompten styr mot naturligt samtal, självkorrigering, prioriterade korrigeringar och tålamod med pauser – i linje med forskning om interaktion och korrigerande feedback, men själva upplägget är inte utvärderat.

## Experimentella funktioner (motivation)

- **Streak, streak freeze och firande** är inspirerade av Duolingo. Forskningen om spelifiering i språkinlärning är blandad; streaks kan öka regelbundenhet men också skapa stress. Därför: inga skuldbeläggande meddelanden, freezes skyddar automatiskt, och missade dagar visas neutralt.
- **Avatar-reaktioner** är rent motiverande.

## Kunskapsnivåer (dokumenterade kriterier)

Implementerat i `src/learning/knowledge.ts`:

| Nivå | Kriterium |
|---|---|
| Introducerat | Ordet har mötts (det har ett kort, eller bara övningar i steg 1). |
| Förstått | Förstått i text eller tal i en repetition (en repetition är alltid en senare studiedag än inlärningen). 1.3: läses ur kortet. |
| Aktivt behärskat | Förstått + senaste skrivsvaret rätt i repetition, och senaste böjningssvaret rätt om böjningen har testats. |
| Långsiktigt befäst | Kortets FSRS-stabilitet ≥ 21 dagar **och** ett rätt svar i repetition minst 21 dagar efter att ordet kom in i repetitionen. |

Swechan påstår aldrig att ett ord är "permanent inlärt". Statistiken är kumulativ (ett aktivt behärskat ord räknas också som förstått och introducerat).

## Repetitionstakt och repetitionsskuld

25 nya ord per dag ger på sikt fler förfallna kort än 25 repetitioner per dag hinner med. Swechan:
- visar **repetitionsskuld** (förfallna kort som inte ryms i dagens obligatoriska repetition),
- repeterar från 1.3 **bara förfallna kort**: dagens antal är ett tak, inte ett mål. Fler förfallna än taket: äldst förfallna först, kort som förföll samma dag i dagens slumpordning. Ett golv på 10 kort fylls med de svagaste ännu inte förfallna korten,
- erbjuder **extra repetition** ("Repetera 10 till": nästa förfallna i samma ordning, eller de svagaste när inget mer är förfallet),
- räknar dagen som klar efter repetitionen och en modul med steg 1 (orden) och steg 2 (läsningen); samtalet är frivilligt (1.3, produktägaren 10 december),
- simuleras med `npm run sim:repetition` (`docs/repetition-sim.md`),
- visar en **rekommendation** när skulden passerar en tröskel (`sessionConfig.debtWarningThreshold`),
- **minskar aldrig** antalet nya ord eller ändrar takten utan användarens godkännande.

## Nivåtestet

15 frågor (A1–C1 × betydelse/stavning/böjning). Uppskattningen = högsta nivå i en obruten följd nerifrån med ≥ 2/3 rätt. Används för modulrekommendation, nivå i samtalsprompten och kortare introduktion av ord minst två nivåer under uppskattningen. Det är **ingen validerad CEFR-bedömning**, vilket också sägs i appen.

## Referenser
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed practice in verbal recall tasks. *Psychological Bulletin*, 132(3).
- Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1).
- Hu, M., & Nation, I. S. P. (2000). Unknown vocabulary density and reading comprehension. *Reading in a Foreign Language*, 13(1).
- Karpicke, J. D., & Roediger, H. L. (2008). The critical importance of retrieval for learning. *Science*, 319.
- Laufer, B. (1989). What percentage of text-lexis is essential for comprehension?
- Nation, I. S. P. (2013). *Learning Vocabulary in Another Language* (2nd ed.). Cambridge University Press.
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3).
- Shute, V. J. (2008). Focus on formative feedback. *Review of Educational Research*, 78(1).
- Webb, S., & Nation, P. (2017). *How Vocabulary Is Learned*. Oxford University Press.
- FSRS: open-spaced-repetition, https://github.com/open-spaced-repetition (ts-fsrs).
