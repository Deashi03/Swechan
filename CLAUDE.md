# Instruktioner för AI-sessioner i Swechan

## Vad du läser
- **Alltid:** `PROJECT_STATUS.md`. Den beskriver nuläget, nästa steg, öppna osäkerheter och regler att komma ihåg.
- **Vid ändringar i kod, datamodell eller lagring:** `ARCHITECTURE.md`.
- **Vid nytt innehåll (moduler, ord, bilder):** `CONTENT_GUIDELINES.md`, och före integration av ämnesgrupper `docs/PRODUCTION_NOTES.md`.
- **Under kvalitetsarbetet:** `docs/QUALITY_PLAN.md`. Ta nästa obockade etapp. Ingen ny modulproduktion förrän planen säger det.
- **Ändringslogg:** en fil per release eller etapp i `changelog/` (läs bara den du behöver), en rad per version i `docs/VERSION_HISTORY.md`. Varje sammanslagen uppdatering får ett eget versionsnummer (1.19.1 …); skriv aldrig *Osläppt*. `CHANGELOG.md` är ett arkiv: läs aldrig hela filen.
- **Agenter som skriver moduler och bilder:** läs bara `docs/PRODUCTION_BRIEF.md` och filerna för din egen ämnesgrupp.

## Regler
1. Följ "Regler för vidareutveckling" i `ARCHITECTURE.md`:
   - bevara användardata
   - ingen duplicering av ordposter
   - konfiguration före hårdkodning
   - inga knappar utan funktion
2. Ändringar i repetition, streak, daglig session, datamodell eller backup kräver tester.
   - Kör `npm run typecheck && npm test` före commit.
   - Kör `npm run build && npm run e2e` efter UI-ändringar i huvudflödet.
3. Nytt innehåll: följ `CONTENT_GUIDELINES.md` och kör `npm run validate:content`.
   - Nya moduler har `"standard": 2` och uppfyller kvalitetskontraktet `quality/contract.json` (bild eller animation på varje ord, inventerade betydelser, förklaringar och exempel för svåra ord, daterade fakta).
   - Kör `tools/production/check.sh m.<slug>` eller `npm run audit:content -- --check`: inget kvalitetsmått i `quality/metrics.json` får bli sämre. En avsiktlig försämring kräver `--allow-worse "<mått>: <skäl>"`.
   - `contentVersion` sätts av `npm run content:version`, aldrig för hand.
   - Symbol- och adjektivbilder kräver ett godkänt oberoende blindtest (symboler: matchningstest).
4. Ändrar du lagrade användardata:
   - lägg till en ny `db.version(n)` med `upgrade()`
   - uppdatera `migrateBackup` och `DATA_MODEL.md`
5. Uppdatera `PROJECT_STATUS.md`, lägg en rad överst i `docs/VERSION_HISTORY.md` och skriv en ny fil i `changelog/` (se `changelog/README.md`) efter varje betydelsefull etapp.
   - Texter i gränssnittet följer ordlistan i `CONTENT_GUIDELINES.md` (*Ordlista för gränssnittet*).
6. Användargränssnittet är på svenska. Japanska texter med kanji ska alltid ha furigana via `{漢字|かんじ}`-markering och renderas med `<Ja>`.
7. Katalogen `planning/catalog/swechan-catalog.v2.json` har 407 kategorier och 2 109 **planerade** moduler (version 2 från 2026-12-12: Studiesvenska, R08-A07, med 28 tiomoduler; etapp 6 lade till sex ämnesgrupper T07 för Grundkursens tiomoduler; etapp 7 Kompissvenska, R02-A07, och Småord & sambandsord, R02-A08, med 65 tiomoduler och 21 ämnesgrupper T07/T08 för Vardag 1; etapp 10 lade till 15 ämnesgrupper T07/T08 för Fortsättningens, Fördjupningens och Vardag 2–4:s tiomoduler; etapp 11c gjorde Studiesvenska till Grundsvenska med 56 femordsmoduler och delade dess fyra ämnesgrupper i åtta, T01–T08). Använd den verkliga filen, och syntetisk data bara i isolerade tester.
   - Planerade katalogposter hålls skilda från färdiga `Module`-lektioner.
   - Varje modul har 15–20 ord (tiomoduler i nya ämnen: exakt 10; Grundsvenska, R08-A07: exakt 5, `moduleWords` i stigen), och varje menyskärm högst åtta val.
   - Bevara alltid befintliga publicerade `m.*`- och `s.*`-ID:n.
8. Arbetsform för att spara användargränser:
   - Ta en etapp per session. När den är inlagd: uppdatera statusfilen, stanna och be produktägaren starta en ny session.
   - Kör högst tre ämnesgrupper parallellt.
   - Ge varje bild högst två blindtestomgångar. Därefter går ordet till det manuella spåret (`status: "manual"` i planen), aldrig till "ingen bild".
   - Kör rutinsteg med låg ansträngningsnivå.
   - Byt inte till en lättare modell för svensk eller japansk text eller för bilder utan att fråga produktägaren.
