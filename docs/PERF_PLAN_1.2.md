# Prestandaplan för 1.2 – instruktion till Claude

**Status: genomförd i 1.2 (2026-12-10), se `changelog/2026-12-10-1.2-prestanda.md`.** **Skriven 2026-12-10 av Claude till Claude**, efter produktägarens beställning: "Appen är full med lagg och fördröjningar. Det kan ta tid för bilder att ladda, om jag trycker på 'ordbok' tar det flera sekunder innan den öppnar. Samma sak när jag lämnar den. Jag vill att du hittar alla sådana fel i mjukvaran." Läs hela filen innan du ändrar kod. Gör etapperna i ordning, en etapp per commit, och mät före och efter varje etapp.

## 0. Hur du mäter (gör det först och efter varje etapp)

```bash
npm run build
npm run perf:app            # hela appen → docs/perf-app.md (4× strypt processor, iPhone 13-emulering)
npm run perf:app -- --skip-dict   # utan ordboksstegen (snabbare, när du arbetar med annat)
npm run perf                # övningsflödet (svar → återkoppling, Fortsätt → nästa) → docs/perf.md
```

- `scripts/perf-app.mjs` mäter varje steg från tryck till att resultatet **syns** och en bildruta har ritats, och räknar långa uppgifter (> 50 ms) per steg. Det mäter inte bara första DOM-ändringen, som `perf.mjs` gör.
- Baslinjen före 1.2 ligger i `docs/perf-app.baseline.json` och i tabellen nedan. Jämför alltid mot den.
- Startens processortid och minne: kör en CPU-profil (Chrome DevTools-protokollet, `Profiler.start` före `page.goto`, se avsnitt 6) och läs `performance.memory.usedJSHeapSize` tio sekunder efter hemskärmen.
- Det här är Chromium med strypt processor, inte en iPhone. 4× strypning motsvarar ungefär en äldre iPhone. Skriv aldrig att något är "snabbt på iPhone" utan test på telefon.

## 1. Baslinje 2026-12-10 (1.1.0, 4× strypt processor)

| Steg | Tid | Kommentar |
|---|---:|---|
| Kallstart, första skärmen (tom cache, 4G) | 4,6–4,9 s | 15,6 MB JavaScript laddas direkt (2,9 MB gzip) |
| Varm start, hemskärmen klar | 1,4–1,7 s | |
| **Efter starten: förladdning i bakgrunden** | **~16 s processortid, längsta block 3 s, 270 MB minne** | laddar alla 2 021 lektioner och alla 49 ordboksdelar (32 MB JS) |
| **Hem → Ordbok, första gången** | **29 s** | 19 682 rader ritas, sorteras med `localeCompare` |
| Hem → Ordbok, andra gången | 16–17 s | samma lista byggs om varje gång |
| **Ordbok → Hem (lämna)** | **5,7–7 s** | 19 682 rader tas bort ur DOM i ett block |
| Ordbok → Kurser (lämna) | 5,3–6,5 s | samma |
| Ordbok, första bokstaven i sökningen | 6,9–7,9 s | sökindexet byggs i det ögonblicket |
| Ordbok, följande bokstäver | 60–130 ms | ok |
| Öppna ordpost | 140–170 ms | ok |
| Ordpost → tillbaka till sökningen | 13–16 s | hela listan ritas igen |
| **Öppna modul medan förladdningen pågår** | **6,4 s** | huvudtråden är upptagen av förladdningen |
| Öppna modul när förladdningen är klar | 110 ms | ok |
| Starta Lär dig orden → första ordkortet med bild | 0,35–1,85 s | 1,6 s blockerande uppgift när förladdningen pågår |
| Fortsätt → nästa fråga/ordkort med bild | 45–80 ms | ok |
| Ordboksbladet i passet: öppna/stänga | 20–55 ms | ok (ingen lista) |
| Flikar Kurser, Repetition, Statistik, Inställningar | 13–190 ms | ok |

**Slutsats:** övningarna själva är snabba. Laggen kommer från fyra ställen: (A) förladdningen efter starten, (B) ordbokens lista med alla ord, (C) sökindexet som byggs vid första bokstaven och (D) för mycket data och validering vid starten. Bilderna är snabba när huvudtråden är ledig; de upplevs som långsamma för att (A) blockerar tråden.

## 2. Orsakerna i koden

### A. Förladdningen laddar hela appen (största felet)

- `src/ui/app/useModuleBody.ts` → `prefetchModuleBodies()` körs från `App.tsx` vid start (`requestIdleCallback`, som i praktiken körs direkt).
- Den anropar `repo.ensureAll()` (alla 49 ordboksdelar, 32 MB JS, 7,9 MB gzip), `loadModuleBody()` för **alla 2 021 moduler** (2 023 nätverksanrop), och `import('../wordArt/render')`.
- Varje lektion valideras med Zod (`Module.parse` i `repository.ts:216`) och varje ordboksdel med `DictionaryFile.parse` (`repository.ts:190`): ~2,3 s i profilen. Kompilering av allt JS: ~5,7 s ("(program)").
- `markModuleOffline()` (`src/content/offlineModules.ts`) läser och skriver en växande JSON-lista i `localStorage` för varje modul: O(n²), ~400 ms synkron `setItem`.
- Minnet blir ~270 MB. iOS Safari kan döda eller ladda om en flik med så mycket minne, vilket ser ut som att appen "hänger" eller startar om.

### B. Ordbokens startsida ritar alla 19 682 ord

- `src/ui/screens/DictionaryScreen.tsx` rad 55–60: `[...repo.lexicon].sort((a, b) => a.lemma.localeCompare(b.lemma, 'sv')).map(...)` i varje rendering, med en `<Ja>` (furigana-ruby) per rad. Det blir över 100 000 DOM-noder.
- Sorteringen görs om vid varje rendering (även vid varje tangenttryck, eftersom `q` är state i samma komponent), och `localeCompare` utan återanvänd `Intl.Collator` är långsamt.
- När man lämnar sidan tas alla noder bort i ett block (5–7 s).
- `DictionaryScreen` får `key={entryId+tab}` i `App.tsx`, så tillbaka från en ordpost bygger om allt.

### C. Sökindexet byggs vid första bokstaven

- `src/dictionary/dictionaryService.ts` bygger `DictionaryIndex` först vid första sökningen: alla former (`allForms`), japanska termer och kana-läsningar (`toKanaReading`) för 19 682 poster, och sorterar alla nycklar. 7–8 s vid 4×.

### D. För mycket data och validering vid starten

- Startpaketet: `lexicon` 7,3 MB, `module-index` 3,3 MB, `visuals` 3,2 MB, `index` 1,35 MB, `content` 0,5 MB, `vendor` 0,36 MB, alla som `modulepreload` i `index.html`.
- `ModuleIndexFile.parse` (`repository.ts:124`), `WordImageFileSchema.parse` (`images.ts:62`) och övriga `*.parse` i konstruktorn validerar byggd, redan kontrollerad data med Zod vid varje start.

## 3. Mål för 1.2 (4× strypt processor, `npm run perf:app`)

| Steg | Mål |
|---|---|
| Hem → Ordbok, Ordbok → Hem, Ordbok → Kurser | < 150 ms |
| Ordbok, första bokstaven | < 150 ms |
| Ordpost → tillbaka | < 150 ms och samma scrollläge |
| Öppna modul (alltid, även direkt efter start) | < 300 ms |
| Första ordkortet med bild | < 400 ms |
| Ingen enskild uppgift under de första 30 s efter start | > 200 ms |
| Minne 10 s efter hemskärmen | < 120 MB |
| Varm start till hemskärm | < 1 s |
| Fortsätt → nästa, svar → återkoppling | oförändrat (< 100 ms median) |

## 4. Etapper (gör i denna ordning, mät efter varje)

### Etapp 1 – Förladdningen (A)

1. Ta bort förladdning av **alla** moduler och **alla** ordboksdelar från `prefetchModuleBodies()`. Ersätt med en **liten, prioriterad** förladdning:
   - dagens modul och nästa modul (det som `Home` visar), deras ordboksdelar och bilder;
   - modulerna som användaren har påbörjat;
   - ordboksdelarna för kort som förfaller i dag och i morgon (repetitionen ska fungera offline).
2. Kör förladdningen i små portioner med `requestIdleCallback` och **deadline** (`timeRemaining() > 8`), en modul eller ordboksdel per portion, aldrig medan ett pass pågår (`isFocusRoute`). Fallback utan `requestIdleCallback` (Safari har det inte före 18): `setTimeout(…, 200)` per portion.
3. Offlineläget: behåll löftet att "påbörjade moduler och repetitionen fungerar offline". Lägg en knapp i Inställningar, **"Ladda ner allt för offline"**, som gör den fulla nedladdningen i portioner med förloppsindikator. Den ersätter den dolda fulla förladdningen. Knappen måste fungera (regeln om knappar utan funktion).
4. `offlineModules.ts`: läs listan en gång till en `Set` i minnet och skriv högst en gång per sekund (debounce), eller flytta till meta-tabellen i IndexedDB. Ingen O(n²).
5. Hoppa över Zod-validering av lektioner och ordboksdelar i produktionsbygget (`import.meta.env.PROD`): de är validerade i CI (`validate:content`, tester). Behåll valideringen i dev och tester. Gör det med en hjälpfunktion `trusted(schema, data)` i `repository.ts` så att valet syns på ett ställe.
6. Test: förladdningen laddar bara de prioriterade modulerna (enhetstest med en låtsad `loadModuleBody`), "Ladda ner allt" laddar allt, och `markModuleOffline` skriver inte för varje anrop.
7. Mät: profilen efter start (mål: inget block > 200 ms, minne < 120 MB) och "Öppna modul direkt efter start".

### Etapp 2 – Ordbokens lista (B)

1. Startsidan i Ordbok visar **inte** alla ord. Visa i stället: sökfältet (fokuserat), sparade ord (kort lista), senast öppnade ord (ny, enkel lista i minnet eller meta) och en **bokstavsrad A–Ö**. En bokstav visar orden på den bokstaven i ett **virtuellt fönster** (bara synliga rader ritas, t.ex. 40 åt gången med en enkel egen fönsterkomponent baserad på scrollposition och fast radhöjd; inget nytt beroende).
2. Sorteringen görs **en gång** och sparas (modulvariabel), med `new Intl.Collator('sv')`. Bättre: sortera i bygget (`vite.config.ts`, lexikonplugin) så att `repo.lexicon` redan är i svensk ordning, och spara en bokstavsindex `{ 'a': [start, slut] }`.
3. Rad-komponenten blir `memo` och utan `<Ja>`-ruby i listan om det behövs för hastigheten (visa japanskan som enkel text utan furigana, `stripFurigana`), eftersom ruby kostar flest noder. Prova först med ruby och mät.
4. Ta bort `key={entryId+tab}`-omstarten i `App.tsx` för ordboken, eller spara sökordet och scrollläget i en modulvariabel så att "Tillbaka" från en ordpost återställer listan direkt.
5. Test: komponenttest att startsidan ritar högst ~60 rader, att bokstaven "k" visar ord på k, och att sökningen fungerar. Uppdatera e2e om den klickar i listan.
6. Mät: Hem → Ordbok, Ordbok → Hem, tillbaka från ordpost.

### Etapp 3 – Sökindexet (C)

1. Bygg sökindexet **i bygget** (vite-plugin som lexikonet): en sorterad nyckellista och postings som kompakta arrayer (index i `lexicon` i stället för strängar med `entryId`). Ladda det som en egen lat del när Ordbok eller ordboksbladet öppnas, och i bakgrunden en stund efter start.
2. Alternativ om bygget blir för stort: bygg indexet i en **Web Worker** vid första behov och svara på sökningar där; huvudtråden fryser aldrig. Välj det som mäts snabbast och minst; motivera i ARCHITECTURE.md.
3. Behåll `DictionaryIndex`-API:t (`search`, `lookupForm`) så att `SearchResults`, ordboksbladet och "tryck på ett ord" i lästexten fungerar oförändrat. `lookupForm` används i lästexten: kontrollera att den fortfarande är synkron där den behöver vara det, eller gör anropen asynkrona.
4. Test: samma träffar som i dag för ett urval sökord (svenska, böjningsform, japanska, kana); spara dagens resultat som facit innan du ändrar.
5. Mät: första bokstaven.

### Etapp 4 – Startpaketet (D)

1. Mät vad som verkligen behövs för hemskärmen. Ladda `visuals` (3,2 MB) först när en bild behövs (första passet eller ordboken), inte i `modulepreload`.
2. Minska `lexicon` (7,3 MB): korta fältnamn eller kolumnformat i bygget, ta bort fält som bara ordboken behöver till en separat lat del, och läs in med `JSON.parse` av en sträng (redan gjort) eller som `fetch` av en `.json`-fil (snabbare att tolka än JS).
3. Minska `module-index` (3,3 MB): bara det som Hem, Kurser och modulsidan visar; orden per modul kan laddas per kategori.
4. Ta bort Zod-validering av `moduleIndex`, `wordVisuals` och övriga startfiler i produktion (samma `trusted()` som i etapp 1).
5. Mät: kallstart (4G), varm start, minne.

### Etapp 5 – Bilder och övrigt

1. Kontrollera att `preloadVisuals` för hela modulen inte startar 20 parallella motivchunkar som konkurrerar med det första ordkortets bild: prioritera de tre första orden och ladda resten i idle-portioner.
2. Mät "Starta Lär dig orden → första ordkortet med bild" och bild efter "Nästa" (mål < 50 ms från cache).
3. Gå igenom `useLiveQuery` på Hem och i flikar: ingen fråga som läser alla `reviewEvents` eller alla kort vid varje rendering. Statistiken (`computeStats`) läser alla händelser; mät med en databas med 20 000 händelser (skapa testdata i perf-skriptet via devtools-meny eller `page.evaluate` mot IndexedDB) och flytta till en Worker eller cacha om den tar > 200 ms.
4. Mät repetitionen med 25 förfallna kort och "Dagens pass" (perf-skriptet saknar det i dag: lägg till ett steg som skapar kort via utvecklarverktyget och startar repetitionen).

## 5. Regler under arbetet

- **Användardata får aldrig påverkas.** Ingen ändring i IndexedDB-schemat behövs för etapperna ovan; flyttas `offlineModules` till meta är det enhetsdata, inte progression, men dokumentera det i `DATA_MODEL.md`.
- Offline: det som fungerar offline i dag för påbörjade moduler och repetitionen ska fortsätta göra det. Testa med `context.setOffline(true)` i e2e efter att ha öppnat en modul.
- Inga nya beroenden utan motivering (ingen virtualiseringsbiblioteket behövs; en egen fönsterkomponent på ~60 rader räcker).
- Kör `npm run typecheck && npm test` före varje commit, `npm run build && npm run e2e` efter UI-ändringar, och `npm run perf:app` efter varje etapp. Uppdatera `docs/perf-app.md` och tabellen i avsnitt 1 med före/efter.
- Dokumentera besluten som ADR i `ARCHITECTURE.md` (förladdning, ordbokslista, sökindex, validering i produktion).
- Version 1.2.0 och en ny fil i `changelog/` när allt är klart. Redan gjort på grenen och ska med i 1.2:
  - "att" framför verb (`spokenLemma`, produktägaren 2026-12-10). Nivåtestet ska **inte** ha Ångra.
  - Dagens repetition kan ställas upp till **max 75** (`sessionConfig.maxDailyReviewCount` 60 → 75, produktägaren 2026-12-10). Standardvärdet 25 står kvar. Kontrollera att inställningsskärmen och ReviewHub visar 75, och lägg till ett test för gränsen i `settings`.
  - Pedagogiktrådens övriga punkter (Again vid fel första försök, en/ett) finns redan i 1.1. Diktamen, bygg meningen och personliga FSRS-parametrar är inte beställda.

## 6. Profilera en enskild händelse

Kopiera mönstret från `scripts/perf-app.mjs` och lägg till en CPU-profil:

```js
const cdp = await context.newCDPSession(page);
await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
await cdp.send('Profiler.enable');
await cdp.send('Profiler.start');
// … gör steget …
const { profile } = await cdp.send('Profiler.stop');
// summera self time per callFrame.functionName + url:line (se docs/PERF_PLAN_1.2.md i historiken: probe3)
```

Bygg gärna med `build.minify: false` tillfälligt för läsbara funktionsnamn i profilen, men mät tider med vanligt bygge.
