# Roadmap

## v0.1 – Stabil grund (denna version)
Fungerande huvudflöde: daglig session, tre-stegsmoduler, FSRS-repetition med separata kunskapsdimensioner, streak + freezes, ordbok (även under övning), synonymjämförelse, sparade ord, nivåtest, statistik, export/import, PWA, 3 moduler.

## v0.2 – Pedagogiskt innehåll som bygger på det kända (klar)
Kontrollerat ordförråd med automatisk kontroll, inlärningskedjor med två grundmoduler, tydliga betydelser, uppslagbara ord i förklaringar, omskrivet innehåll (5 moduler).

## v0.3 – Mänsklig granskning, iPhone-finputs och fler kedjor
- Mänsklig granskning av allt innehåll (japanska glosor, läsningar, exempel, fakta) → `quality.status: reviewed`.
- Synlig "kunskapsväg" i Utforska (vilka moduler låser upp vilka).
- Fler moduler i kedjor (t.ex. *Kroppen* → *Medicin*; *Känslor* → *Relationer*; *Samhälle* → *Politik*).
- Japanska glosor för grundordförrådet, så att även grundord kan slås upp i texter.
- Kontroll som jämför förklaringar mot användarens *faktiska* inlärda ord (inte bara modulens förkunskaper).
- Inställning för fast tidszon i UI; ljudeffekter kopplade till händelsebussen (med av/på).

## v0.4 – Skalning av innehåll (klar)
- Produktägarens planeringskatalog (344 kategorier, 2 016 planerade moduler) i Kurser, högst åtta val per skärm, global sökning.
- Modulindex + lazy-laddade lektionskroppar, offlineförladdning.
- CLI för innehållsproduktion: `catalog:validate`, `module:new`, `module:validate`, `content:report`.
- Tre nya moduler i en kedja (grönsaker → skära → koka), de första 1:1-kopplade till katalogen.

## v0.5 – Innehåll i stor skala och bilder (klar)
- 102 nya moduler: Mat & måltider och Hem & boende helt publicerade, Kläder & personlig stil till hälften.
- Bilder i stilen "Platt" för områden och alla publicerade moduler.
- Rättat: svaret syntes i frågan; äldre moduler i fel överkategori.

## v0.6 – Bilder på orden (pilot klar)
- Bild per betydelse i Vardagskläder, bildövningar med förväxlingsfria alternativ, foton där yta/tillstånd avgör.

## v0.7 – Innehåll: kläder, tid och handel (klar)
- 105 nya moduler: Kläder & personlig stil, Tid & vardagsrutiner och Handel & vardagstjänster helt publicerade (215 moduler totalt).
- Repetitionen tål kort för borttagna betydelser.

## v0.8 – Förklaringar och Resor & lokaltrafik (klar)
- Svåra ord (B2+) har förklaringar som visas i introduktionen och ordboken; regeln valideras.
- 42 nya moduler: *Resor & lokaltrafik* helt publicerat, och därmed hela *Vardag & hem* (257 moduler totalt).

## v0.9 – Kroppen & sinnena (klar)
- 42 nya moduler: *Människan & hälsa → Kroppen & sinnena* helt publicerat (299 moduler totalt).

## v0.10 – Hälsa & sjukvård (klar)
- 42 nya moduler: *Människan & hälsa → Hälsa & sjukvård* helt publicerat (341 moduler totalt).

## v0.11 – Känslor & psykologi (klar)
- 42 nya moduler: *Människan & hälsa → Känslor & psykologi* helt publicerat (383 moduler totalt).

## v0.12 – Animationer: grunden (klar)
- Spelaren från Animation_tool-, registret `wordVisuals.json`, animation i introduktionen och posterbild i bildövningar, offline per modul, visualiseringsplan för alla betydelser.

## v0.13 – Pilot: Kroppen & sinnena helt visualiserat (klar)
- Alla 631 modulord i *Kroppen & sinnena* har en bild: 374 kodillustrationer (kroppsdelar, organ, diagram, hjälpmedel, symboler) och 257 animationer (243 nya scener skrivna som data i `scripts/scenes`).
- Kvar: stickprov av produktägaren, flytta scenerna och kroppsdelsmallarna till Animation_tool- när en session har pushbehörighet där, dela `render`-delen per överämne.

## v0.14 – Relationer & familj börjar, Vardag & hem fylls på (klar)
- 10 nya moduler med bilder från början: hela *Familjemedlemmar* (7) och de tre första i *Vänskap*.
- Påfyllning av bilder: *Vardag & hem* ordning 101–107 (frukt, spannmål, baljväxter, nötter, kryddor, torrvaror, kött).
- Illustrationerna laddas per område.

## v0.15 – Relationer & familj fortsätter, Vardag & hem fylls på, tydligare japanska (klar)
- 11 nya moduler med bilder från början: resten av *Vänskap* (1014–1017) och hela *Kärlek & partnerskap* (1021–1027).
- Påfyllning av bilder: *Vardag & hem* ordning 108–113 (fågel och ägg, fisk och skaldjur, vegetariskt, mejeri, råvaror, förvaring).
- Gränssnitt: japansk text om ordet är stor och mörk med tydlig furigana (ADR 40).

## v0.16 – Bild → ord med japanska, Vardag & hem 114–131 (klar)
- Övningen *Vilket ord passar till bilden?* visar ordets japanska översättning, och en animation till ordet spelas en gång (ADR 41).
- Påfyllning av bilder: *Vardag & hem* 114–131 (matlagning, smaker, konsistens, färskhet, måltider, fika, restaurang), 250 bilder.

## v0.17 – Mat & dryck klart, Bostad och möbler (klar)
- Påfyllning av bilder: *Vardag & hem* 132–139 (nu har hela Mat & dryck, 101–139, bilder), 201–207 (bostad) och 208–214 (möbler och inredning), sammanlagt 323 bilder.

## v0.18 – Vardag & hem till 242, skor och accessoarer (klar)
- Påfyllning av bilder:
  - *Vardag & hem* 215–242: kök, badrum, städning och reparationer, hyra, bostadsrätt, grannar, felanmälan och flytt.
  - *Kläder & stil* 308–314: skor, mössor, halsdukar och vantar, väskor, smycken och tillbehör.
  - Sammanlagt 516 bilder.

## v0.19 – Kläder & stil klart, grundmodulerna 1–8 (klar)
- Påfyllning av bilder: *Kläder & stil* 315–342 (material, passform, klädvård, hår och hud) och grundmodulerna 1–8, sammanlagt 549 bilder.

## v0.19.1 – blindtest och styrsystem för bilder (klar)
- Alla symbol- och adjektivbilder blindtestade och rättade. Blindtest med fingeravtryck krävs nu för sådana bilder (test stoppar bygget).

## v0.20 – Tid & vardagsrutiner har bilder (klar)
- 628 bilder för 401–442, alla symbol- och adjektivbilder blindtestade.

## v0.21 – Handla & tjänster har bilder (klar)
- 592 nya bilder för 501–542, alla symbol- och adjektivbilder blindtestade.

## v0.22 – Resor & transport har bilder (klar)
- 632 nya bilder för 601–657, alla symbol- och adjektivbilder blindtestade.

## v0.23 – Hälsa & sjukvård har bilder (klar)
- 629 nya bilder för 801–857, alla symbol- och adjektivbilder blindtestade.

## v0.24 – Känslor & psykologi har bilder (klar)
- 627 nya bilder för 901–957, alla symbol- och adjektivbilder blindtestade.

## v0.25 – överämnena har bilder (klar)
- 48 illustrationer för katalogens överämnen i menyn.

## v0.26 – ämnesgrupperna har bilder (klar)
- 288 illustrationer för katalogens ämnesgrupper i menyn.

## v0.27 – modulbilder för tre rotområden (klar)
- 651 nya illustrationer: alla 756 katalogmoduler i Vardag & hem, Människan & hälsa och Samhälle har bild.

## v0.28 – alla katalogmoduler har bild (klar)
- 1 260 nya illustrationer för R04–R08. Alla 2 016 katalogmoduler har bild.

## v0.29 – Människan & hälsa komplett, alla ord med bild (klar)
- 105 nya moduler (Relationer & familj T04–T06, Kommunikation, Livsfaser) med 1 430 nya ordbilder. Från 0.29 ska varje modulord ha bild, animation eller symbol.

## v0.30 – Politik & demokrati (klar)
- 42 nya moduler i Samhälle & institutioner → Politik & demokrati med 489 nya ordbilder. 20 ord saknar bild efter två blindtestomgångar.

## v0.31 – Juridik & rättsväsende (klar)
- 42 nya moduler i Samhälle & institutioner → Juridik & rättsväsende med 482 nya ordbilder. 45 ord saknar bild efter två blindtestomgångar.

## v0.32 – Ekonomi & arbetsliv (klar)
- 42 nya moduler i Samhälle & institutioner → Ekonomi & arbetsliv med 475 nya ordbilder. 25 ord saknar bild efter två blindtestomgångar.

## v0.33 – Utbildning & lärande (klar)
- 42 nya moduler i Samhälle & institutioner → Utbildning & lärande med 441 nya ordbilder. 26 ord saknar bild efter två blindtestomgångar.

## v0.34 – Städer & offentlig service (klar)
- 42 nya moduler i Samhälle & institutioner → Städer & offentlig service med 424 nya ordbilder. 9 ord saknar bild efter två blindtestomgångar.

## v0.35 – Medier & samhällsdebatt (klar)
- 42 nya moduler i Samhälle & institutioner → Medier & samhällsdebatt med 338 nya ordbilder. 25 ord saknar bild efter två blindtestomgångar. Hela Samhälle & institutioner (R03) är nu publicerat.

## v0.36 – Historiska epoker (klar)
- 42 nya moduler i Historia & humaniora → Historiska epoker med 445 nya ordbilder. 20 ord saknar bild efter två blindtestomgångar. Långa ord flödar inte längre ut ur ordkortet.

## v0.37 – Militärhistoria (klar)
- 42 nya moduler i Historia & humaniora → Militärhistoria med 452 nya ordbilder. 16 ord saknar bild efter två blindtestomgångar.

## v0.38 – Religion & idéhistoria (klar)
- 42 nya moduler i Historia & humaniora → Religion & idéhistoria med 381 nya ordbilder. 17 ord saknar bild efter två blindtestomgångar.

## v0.39 – Filosofi & etik (klar)
- 42 nya moduler i Historia & humaniora → Filosofi & etik med 304 nya ordbilder. 48 ord saknar bild efter två blindtestomgångar.

## v0.40 – Arkeologi & kulturarv (klar)
- 42 nya moduler i Historia & humaniora → Arkeologi & kulturarv med 385 nya ordbilder. 14 ord saknar bild efter två blindtestomgångar.

## v0.41 – Civilisationer & världsdelars historia (klar)
- 42 nya moduler i Historia & humaniora → Civilisationer & världsdelars historia med 253 nya ordbilder. 18 ord saknar bild efter två blindtestomgångar. Hela *Historia & humaniora* är nu publicerat; nästa rotområde är *Natur & geografi*.

## v0.42 – Landskap & geologi (klar)
- 42 nya moduler i Natur & geografi → Landskap & geologi med 370 nya ordbilder. 21 ord saknar bild efter två blindtestomgångar.

## v0.43 – Väder & klimat (klar)
- 42 nya moduler i Natur & geografi → Väder & klimat med 322 nya ordbilder. 30 ord saknar bild efter två blindtestomgångar.

## v0.44 – Djurvärlden (klar)
- 42 nya moduler i Natur & geografi → Djurvärlden med 506 nya ordbilder. 14 ord saknar bild efter två blindtestomgångar.

## v0.45 – Växter & svampar (klar)
- 42 nya moduler i Natur & geografi → Växter & svampar med 462 nya ordbilder. 13 ord saknar bild efter två blindtestomgångar.

## v0.46 – Ekologi & miljö (klar)
- 42 nya moduler i Natur & geografi → Ekologi & miljö med 272 nya ordbilder. 43 ord saknar bild efter två blindtestomgångar.

## v0.47 – Världsgeografi (klar)
- 42 nya moduler i Natur & geografi → Världsgeografi med 243 nya ordbilder. 8 ord saknar bild efter två blindtestomgångar. Hela Natur & geografi (R05) är nu publicerat.

## v0.48 – Matematikens grunder (klar)
- 42 nya moduler i Matematik & naturvetenskap → Matematikens grunder med 317 nya ordbilder. 46 ord saknar bild efter två blindtestomgångar.

## v0.49 – Avancerad matematik (klar)
- 42 nya moduler i Matematik & naturvetenskap → Avancerad matematik med 224 nya ordbilder. 41 ord saknar bild efter två blindtestomgångar.

## v0.50 – Fysik (klar)
- 42 nya moduler i Matematik & naturvetenskap → Fysik med 292 nya ordbilder. 32 ord saknar bild efter två blindtestomgångar.

## v0.51 – Kemi (klar)
- 42 nya moduler i Matematik & naturvetenskap → Kemi med 256 nya ordbilder. 27 ord saknar bild efter två blindtestomgångar.

## v0.52 – Biologi (klar)
- 42 nya moduler i Matematik & naturvetenskap → Biologi med 234 nya ordbilder. 11 ord saknar bild efter två blindtestomgångar.

## v0.53 – Astronomi & rymd (klar)
- 42 nya moduler i Matematik & naturvetenskap → Astronomi & rymd med 196 nya ordbilder. 8 ord saknar bild efter två blindtestomgångar. Hela *Matematik & naturvetenskap* är nu publicerad.

## v0.55 – Datorer & internet (klar)
- 42 nya moduler i Teknik & digital värld → Datorer & internet, de första enligt standard 2 (kvalitetskontraktet), med 263 nya ordbilder varav 83 rörliga. Alla modulord har bild.

## v0.56 – Programmering & artificiell intelligens (klar)
- 42 nya moduler i Teknik & digital värld → Programmering & artificiell intelligens enligt standard 2, med 269 nya ordbilder varav 47 rörliga. Alla modulord har bild; *programmering* är inte längre modulord.

## v0.57 – Elektronik & energi (klar)
- 42 nya moduler i Teknik & digital värld → Elektronik & energi enligt standard 2, med 260 nya ordbilder varav 88 rörliga. Alla 39 symbolbilder godkändes i första matchningstestet.

## v0.58 – Maskiner & tillverkning (klar)
- 42 nya moduler i Teknik & digital värld → Maskiner & tillverkning enligt standard 2, med 319 nya ordbilder varav 138 rörliga. 47 symbolbilder matchningstestade (en omritad, ett synonympar).

## v0.59 – Byggnad & infrastruktur (klar)
- 42 nya moduler i Teknik & digital värld → Byggnad & infrastruktur enligt standard 2, med 321 nya ordbilder varav 108 rörliga. 17 symbolbilder matchningstestade (två omritade).

## v0.60 – Transportteknik (klar)
- 42 nya moduler i Teknik & digital värld → Transportteknik enligt standard 2, med 377 nya ordbilder varav 241 rörliga. Hela Teknik & digital värld (R07) är publicerad.

## v0.61 – Språk & litteratur (klar)
- 42 nya moduler i Kultur & fritid → Språk & litteratur enligt standard 2, med 347 nya ordbilder varav 88 rörliga. 209 symbolbilder matchningstestade (fem godkända i manuella spåret, ett synonympar och två undantag efter produktägarens beslut).

## v0.62 – Musik & scenkonst (klar)
- 42 nya moduler i Kultur & fritid → Musik & scenkonst enligt standard 2, med 447 nya ordbilder varav 146 rörliga. 115 symbolbilder matchningstestade (ett synonympar efter produktägarens beslut). Kvalitetsplanen B5 avslutad i samma release: de sista 100 bildlösa orden har handritade bilder.

## v0.63 – Bildkonst & design (klar)
- 42 nya moduler i Kultur & fritid → Bildkonst & design enligt standard 2, med 304 nya ordbilder varav 60 rörliga. 89 symbolbilder matchningstestade (två godkända i manuella spåret).

## v0.64 – Sport & träning (klar)
- 42 nya moduler i Kultur & fritid → Sport & träning enligt standard 2, med 420 nya ordbilder varav 166 rörliga. Gjord särskilt noggrant: oberoende språkgranskning av varje grupp, faktakontroll mot källorna och integratörens bildgranskning före matchningstest. 32 symbolbilder matchningstestade (två godkända i manuella spåret, fyra synonympar och ett undantag efter produktägarens beslut).

## v0.65 – Spel & hobbyer (klar)
- 42 nya moduler i Kultur & fritid → Spel & hobbyer enligt standard 2, med 379 nya ordbilder varav 113 rörliga. 84 symbolbilder matchningstestade (sex synonympar och tio undantag efter produktägarens beslut). Releasen innehåller B6-etappen Mat & dryck och sju omritade scener.

## v0.66 – Naturupplevelser & reseliv (klar)
- 42 nya moduler i Kultur & fritid → Naturupplevelser & reseliv enligt standard 2, med 275 nya ordbilder varav 106 rörliga. Hela planeringskatalogen (R01–R08) är nu publicerad. 41 symbolbilder matchningstestade (sju godkända i manuella spåret och sju undantag efter produktägarens beslut).

## v0.67 – Kvalitetslyftet (klar)
- Inga nya moduler. Alla 2 021 moduler har standard 2 och noll kontraktsfel efter B5–B7: betydelser inventerade, andra exempel, förklaringar, kollokationer, daterade fakta och bild på varje modulord.

## v1.0 – Övningsvy, ljud och pedagogik från japanska appen (klar)
- Rapportens elva etapper i en uppdatering: ljud och animationer, ny övningsram i tre zoner, svarsruta med exempel och schema, ordkort i delar, fråga direkt, lyssningsövningar med eget uttal, dra ord till betydelse, betyg från svarstid, omprov tills rätt och dygnsgräns 04:00.
- Kvar: "Studera inte det här ordet" (väntar på produktägarens beslut) och test på riktig iPhone.

## v1.1 – Böjningsvy, en/ett och skärpt repetition (klar)
- Böjningsvy i stället för grammatikrutor, en/ett i uppläsningen, övningen "en eller ett", Ångra och "Jag hade rätt".
- Fables förslag 1–5, 7 och 8: strängare betyg, Easy bara för skrivna svar, äldst först vid skuld, stavning klarar betydelsen, svårighetsstege, "Lär om ordet" och statistik över rätt på första försöket.

## v1.2 – Prestanda (klar)
- Förladdning bara av det som behövs, ordbokens bokstavslista, sökindex i bakgrunden, ingen Zod-validering i produktion, snabbare startdata, mätskriptet `npm run perf:app`.
- "att" framför verb och upp till 75 repetitioner per dag.

## v1.3 – Repetitionsmotorn E0–E3 (klar)
- Ett kort per ord med färdigheter som turas om, stavfel skrivs om tills de är rätt, schemaregler S1–S4, bara förfallna kort med golv 10, dagen räknas efter ord + läsning, ord som redan finns prövas först, mätpunkter och simulator (`docs/REPETITION_PLAN_1.3.md`).

## v1.3.1 – Lugnare övningar och testverktyg (klar)
- Svarsrutan över nederkanten, färre effekter, stillastående ordkort, "Simulera studier" och kortets tillstånd i ordboken (utvecklare).

## v1.4 – Avatarerna Jonathan och Urara (klar)
- Tretton animationer på sina platser enligt rapporten "Var avatarerna ska placeras i Swechan"; elva vilar tills de får en plats.

## v1.4.1 – Testgenvägar, ordklass och Urara på startsidan (klar)
- "Test: rätt"/"Test: fel" i frågorna (utvecklare), ordklassen under frågan, "att"/"en"/"ett" framför ett skrivet svar räknas inte som fel, och Urara i startsidans huvud.

## v1.4.3 – Ordkortet utan scroll och figurbrytare (klar)

## v1.5 – Ordkortet, ljudsynk, glidande flikar, Statistik och valen ur rapporten (klar)
- Svenska och japanska på samma kort, ljud i takt, ⋯-knapp i stället för kantfliken, glidande flikar, Statistik som flik, progressionen behålls, dagen med repetition ELLER modul, prognos, säkerhetskopia var 60:e dag, Min kö, egen framsteg i Kurser, Studera inte, senaste uppslag, mörkt läge, diktamen, skriv i mening, en/ett, Träna paret, sammansatta ord, Rapportera fel och rättelserna ur felrapporten.

## v1.6 – Två system, högst tio nya ord om dagen och textrepetitionen (klar)
- Etapp 1–3 i `docs/TRACKS_PLAN.md`: Vardagssvenska och Universitetsord varannan dag, dagsdelar med högst tio nya ord, modulen klar efter texten, samtalet frivilligt, taket 250, och en tidigare text med tre frågor efter ordrepetitionen.

## v1.7 – Stigen med två sidor (klar)
- Etapp 4 i `docs/TRACKS_PLAN.md`: startsidan som en stig med Vardagssvenska till vänster och Universitetsord till höger, modulens ark med förhandsord och Min kö, och streckade ord som ännu inte är inlärda i texterna.

## v1.8 – Studiesvenska (klar)
- Etapp 5 i `docs/TRACKS_PLAN.md`: katalog v2 med Studiesvenska (R08-A07), 28 tiomoduler ur Akademisk ordlista med texter mot grundordförrådet, textord för funktionsord, och Studiesvenska först i Universitetsord.

## v1.9 – Grundkursen i Universitetsord (klar)
- Etapp 6 i `docs/TRACKS_PLAN.md`: 246 tiomoduler med egna texter, noll okända ordformer under de första 275 universitetsdagarna, ordförrådskontrollen längs vägen, hänvisningar för gamla modul-ID:n och sammanslagna katalogposter.

## v1.10 – Vardag 1 (klar)
- Etapp 7 i `docs/TRACKS_PLAN.md`: 209 tiomoduler i Vardag 1, Kompissvenska och Småord & sambandsord, noll okända ordformer under de första 274 vardagsdagarna och i Grundkursen.

## v1.11 – Kurser, inriktning och belöningar (klar)
- Etapp 8 i `docs/TRACKS_PLAN.md`: kurser i båda systemen, översikten under Kurser, inriktningen, kapitel med kistor och Uraras nya stunder, talövningen vid kistan och pokaler.

## v1.12 – Blandmoduler (klar)
- Etapp 9 i `docs/TRACKS_PLAN.md`: 211 genomlästa blandmoduler i Universitetsord med krav i det andra ämnesspåret, lås utanför vägen, bricka i två färger och ett ark med kraven.

## v1.13 – Resten av kurserna (klar)
- Etapp 10 i `docs/TRACKS_PLAN.md`: 1 576 tiomoduler i Fortsättning, Fördjupning och Vardag 2–4, noll okända ordformer på hela vägen, 559 gamla moduler som hänvisningar, 15 nya ämnesgrupper och blandmodulerna omräknade (136).

## v1.14 – Universitetsstigar med fokus, 11a och 11b (klar)
- `docs/TRACKS_PLAN_ETAPP11.md` avsnitt 1, 2, 4.1, 5, 6, 7 (utom startsidan) och 8: stigarna STEM, Humaniora, Samhälle och Studiesvenska, fokus som ger två av tre universitetsdagar, fri studie som inte flyttar turen, kurser och pokaler per stig, "Utanför ordningen" och "Rekommenderad före denna", Dexie-version 6.

## v1.15 – Etapp 11c, innehållet och startsidan (klar)
- `docs/TRACKS_PLAN_ETAPP11.md` avsnitt 3, 4.2 och 7: Grundsvenska i 56 femordsmoduler med fler exempel och två övningsomgångar, omsorgspasset (0 texter över gränsen i fokusstigarna) och startsidan som en rak Vardagssvenska-stig.

## v1.16 – UI, animationer och prestanda (klar)
Tre stigar (Vardagssvenska, Grundsvenska, Universitet), modulmenyn, Uraras hopp, ny ikon. Se `docs/VERSION_HISTORY.md`.

## v1.17 – Startsidan som dagens rutin, stigarna i Kurser, ordbokens listor (klar)
Fyra delar samt 1.17.1 och 1.17.2 (scrollning utan flimmer, tre universitetsstigar).

## v1.18 – Rättningar och godkända förslag i fem delar (klar)
Startsidan, övningarna, ordboken och läsningen, belöningarna, trygghet och data. Därefter 1.18.1–1.18.11: svepet i Universitet, varma flikar, flikbytet, Uraras sida och ordbokens verktyg.

## v1.20 – Introduktionen på japanska (byggd, under utveckling tills den släpps)
Planen "Plan för introduktion och tutorial i Swechan" (19 december): tre akter på japanska. 1.20: introduktionen visas vid varje start tills den släpps, bubblorna talar japanska, översikten i fyra steg. 1.20.1: tutorialmodulen med *god jul*, *jag älskar dig* och *välkommen hem*, brevet och pauserna i övningarna. 1.20.2: de åtta stationerna och sidan *Hjälp*. Kvar: bilder för de två nya orden, hemskärmen på iPhone (B8), bubblorna för *första gången något händer*, och att släppa introduktionen (`introConfig.released`) när produktägaren säger till. 1.20.8: ingen helskärmsmarkering och japanska under varje bildalternativ.

## v1.19 – Julklappen, kapitelprov på stigen och slipningen (klar)
Julhälsningen och rundturen, provstopp efter varje kapitel (innehållet kommer senare), och slipningen efter de 50 senaste uppdateringarna: dolda utvecklarverktyg, rättade texter, död kod borttagen och dokumentationen i ordning. Från 1.19 får varje sammanslagen uppdatering ett eget versionsnummer.

## v1.21 – Lär dig ett ord direkt (klar)
Dokumentet "Enskilda ord i Swechan: analys och 15 förslag" (30 december): *Lär dig ordet nu*, listan *Ord jag vill kunna*, kort i repetitionen när sista övningen är klar, *Ord som saknas* med *Kopiera och radera*. Kvar: en plats i appen för textövningarna till de saknade orden.

## v1.20.4 – Tryck och svep svarar direkt (klar)
Svaret och Fortsätt kommer i samma ögonblick som trycket, snabba tryck i följd tappas inte, och `npm run e2e:taps` mäter varje knapp i en emulerad telefon.

## v1.20.5 – Modulerna utan hack (klar)
Sex orsaker till väntan och hack i en modul är borta, och `npm run perf:module` mäter varje tryck i en hel modul i en emulerad telefon (`docs/perf-module.md`).

## v1.20.9 – Tillbaka utan loopar, Börja alltid på skärmen (klar)
Alla tillbaka-knappar följer två regler (ARCHITECTURE.md beslut 69), och modulmenyn och bladen hamnar alltid på skärmen ovanför flikraden (beslut 70).

## Senare: repetitionsmotorn, resten (hette tidigare 1.6, 1.5 och 1.4)
- Repetitionsbördan: minnesmål och längre intervall (produktägaren 12 december: skjuts till en senare uppdatering).
- Böjning utan grundform.

## Senare – två spår per release
- Nytt överämne (nästa enligt katalogen efter *Människan & hälsa*) som räknas som klart först när varje modulord har visualisering.
- Ett befintligt överämne fylls på med visualiseringar (Vardag & hem först).
- Mänsklig språkgranskning av AI-utkasten (status `reviewed`).
- Japanska katalogtitlar (översättning + granskning).
- Utökad validering (andel okända ord i lästext mot användarens nivå); morfologisk analys baserad på SALDO.

## Senare: personalisering
- FSRS-parameteroptimering per användare när tillräcklig historik finns.
- Rekommendationer baserade på kunskapsmodell och intressen.
- Fler övningstyper (t.ex. lyssna-och-skriv, kollokationer, ordbildning).

## Senare
- Inbyggd AI-konversation (ny `ConversationProvider`), ev. uttalsåterkoppling.
- Molnsynkronisering (valfri) och konto – arkitekturen är förberedd genom versionshanterad export och ID-baserade referenser.
- Personlig avatar med animationer och ljud (komponent och händelser finns redan).
- Grafiskt administratörsgränssnitt för innehåll.
