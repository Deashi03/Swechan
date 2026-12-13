# Kompissvenska och Småord & sambandsord (etapp 7) – instruktion för en agent

Du skriver en ämnesgrupp i ett av två **nya ämnen** i Vardagssvenska: Kompissvenska (R02-A07, 47 moduler) och
Småord & sambandsord (R02-A08, 18 moduler). Varje modul är en **tiomodul: exakt tio ord**. Läs, i den här ordningen:
denna fil, `docs/PRODUCTION_BRIEF.md` (hela; den beskriver ordposter, betydelser och bilder),
`tools/production/studiesvenska/sv01_definiera-och-beskriva.py` (byggsättet: posterna med DSL:en, lästexten, frågorna;
du anropar `kmod(...)` i stället för `module(...)`), `tools/production/kompis/km.py` och `quality/contract.json`.
Läs inte CHANGELOG.md och inte andra gruppers skript.

## Vad ämnena är
- **Kompissvenska**: hur svenskar pratar med vänner och kursare: hälsa, småord i samtalet, reagera, förstärka och svära,
  slang och chatt, studentliv (kår, korridor, fika, fest, dagen efter). Läsaren är en vuxen japansk student i Sverige.
- **Småord & sambandsord**: ord som binder ihop och nyanserar (*alltså, ju, väl, nog, ändå, fast, dessutom, i alla fall,
  medan, innan, däremot …*). De flesta är textord.
- Planen för alla 65 moduler: `tools/production/kompis/plan.json` (`modules[]`: subject, k, topic, slug, title, titleJa,
  words, day). `PLAN.md` beskriver valen. Ett ord är `{"w": "+lemma"}` (ny post, med `pos`, `level`, `ja`, `label`,
  ibland `sense` = vilken betydelse), `{"w": "+lemma#betydelse"}` (ny betydelse på en befintlig post) eller
  `{"w": "s.x.n"}` (befintlig betydelse som flyttas fram hit). `text: true` = textord.
- Titel, katalogpost, `recommendedOrder` och förkunskap sätts av `kmod` från `modules.json`. Ändra inte titeln.

## Regeln som kontrolleras (hård)
Allt modulen visar på svenska får bara använda grundordförrådet (`src/content/data/core/coreVocabulary.json`), ord som
lärs ut **tidigare på vägen** (båda systemen; modulens dag står i planen) och modulens egna ord (ett ords definition och
exempel får använda ordet självt och orden före det i modulen; lästexten och frågorna får använda alla tio).
Kontroll: `npm run -s path:check -- m.<slug>` → **0** okända ordformer. Det som räknas: lästextens rubrik och stycken,
frågor, alternativ och frågeförklaringar, och för vart och ett av de tio orden `defSv`, exemplen, `explanation`,
`usageNote`, `frame` – och **de andra betydelserna av samma uppslagsord**. Samtalsuppgiften och japanskan räknas inte.
Moduler i andra grupper av de nya ämnena finns inte i din arbetskopia: luta dig inte mot deras ord. Skriv enkelt från början.

## Arbetsgång per modul (k stigande i din grupp)
1. Kontrollera planens ord: `python3 tools/production/senses.py <lemma>` för varje `+lemma` (finns posten redan:
   återanvänd eller lägg till betydelsen med `add_sense`, och rapportera). För `s.x.n`: kontrollera att numret är rätt
   betydelse. Byt aldrig ut ett ord mot ett annat utan stark anledning; skriv anledningen i rapporten.
2. Skriv `tools/production/kompis/<ämne>/kmNN_<slug>.py` (ämne: `kompis` eller `smaord`; NN = k med två siffror):
   ```python
   import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
   from km import *
   E = [x('tja', 'interjection', 'A2', s(...), inv='SO'), ...]   # nya poster (n/v/a/x), inv='SO' (SAOL/SO)
   kmod('<slug>', titleJa, descSv, descJa, level, [ten senseIds], reading, conv, E, factSources=[...])
   ```
   Ändringar i befintliga betydelser görs i skriptet före `kmod` med `set_sense(...)`/`add_sense(...)` (idempotent).
3. **Orden.** Varje betydelse: `defSv`/`defJa`, minst ett exempel (B2 och textord: två, `ex2=`), en förklaring `expl=`
   (minst 60 tecken) som förklarar praktisk användning och skillnaden mot närmaste grannord. Talspråk, slang och
   svordomar får `reg='informal'` och `lab=` ("vardagligt", "slang", "svordom"), och en `note=` som säger när ordet
   passar och när det inte gör det (med vänner, inte i ett mejl till läraren). Inventera betydelser (K3/K4) enligt
   PRODUCTION_BRIEF.
4. **Lästexten**: ett samtal, ett chattflöde, ett meddelande eller en liten berättelse i Sverige, 120–200 ord i 4–6
   stycken, som använder **alla tio ord** naturligt, så som de faktiskt sägs. Personer: fria namn ur
   `quality/characters.json` (Kenji, Sara, Johan, Yuki, Jonas, Anna, Ali, Karin …); aldrig Aiko, Erik, Mia, Leo, Mei som
   främlingar. Fem frågor med `ch(...)`/`tf(...)` (rätt alternativ först), fokus `detail`, `usage`, `inference` (minst en
   av varje); `explanationSv` citerar en mening exakt ur texten. Samtalsuppgift med scenario och fyra frågor.
   `descSv`/`descJa`: vad eleven lär sig att göra eller säga, inte en uppräkning.
5. **Fula ord** (modulerna k45 *Fula ord att känna igen* och k47 *Fan, jävlar och helvete* i Kompissvenska):
   produktägaren vill att eleven ska **känna igen** dem. Alla ord i de två modulerna är **passiva** (suffix `*` i
   ordlistan: igenkänning, ingen skrivövning) utom *fy*, *herregud*, *jösses* och *svära*. Förklaringarna säger tydligt
   hur grovt ordet är (mild, ganska grov, grov) och vad man kan säga i stället. Lästexten visar orden i en realistisk
   situation (någon tappar telefonen, ett tåg är inställt) utan att rikta svordomar mot en person. Samma ton som en
   bra lärobok: saklig, inte moraliserande, inte uppskruvad.
6. **Textord** (`text: true`): ordklassen är inte substantiv, verb eller adjektiv (adverb, konjunktion, preposition,
   pronomen, interjektion eller fras enligt SAOL), `expl=` med funktionen och skillnaden mot grannordet, minst två
   exempel (`ex2=`), ingen bild. Registrera i `src/content/data/images/visualPlan.json` under `plan`:
   `"s.<nyckel>.<n>": {"kind": "text", "by": "manual"}`. Ett ord som egentligen är substantiv, verb eller adjektiv får
   en vanlig bild.
7. **Bilder** för alla andra modulord som saknar bild: följ PRODUCTION_BRIEF "Bilder". Egen fil
   `src/ui/wordArt/kompis<T>.ts` (T = din grupps bokstav, se uppdraget), exporten `KOMPIS<T>`, motivprefix `km<t>`,
   en rad i `GROUPS` i `render.ts`, spec via specgen. Abstrakta ord och egenskaper: symbolbild (`symbol: true`,
   `quiz: false`), en minischen där egenskapen dominerar. Verb: minst 60 % rör sig (K10, `moving(...)`, `"animated": true`).
   Ingen text i bilden som avslöjar ordet; svordomar får en pratbubbla med tecken som `#@!` (seriekonvention).
   Befintliga betydelser med bild behåller den. Granska själv med `wsheet.ts` + `snap.cjs` och **titta på PNG:n**.
   Kör inte `art:blind`; det gör integratören.
8. Kör skriptet med `python3 <skript>`, sedan tills allt är rent:
   - `npm run -s path:check -- m.<slug>` → 0
   - `node scripts/audit-content.mjs --module m.<slug>` → "uppfyller kontraktet"
   - `npm run -s module:validate -- m.<slug>` → inga fel för modulen (rader om katalogen eller blindtest: bortse)
   Kör aldrig `npm run tracks:order` och rör inte `order.json` för hand (`kmod` lägger in modulen på sin dag).
9. `git add -A && git commit -m "Kompis k<k>: <titel>"` efter varje modul. Avsluta meddelandet med en tom rad och
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` och
   `Claude-Session: https://claude.ai/code/session_01MuhnHLTte1yhM6r4YbXFVG`. Pusha inte.

## Språk och stil
- Svenska enligt SAOL/SO, naturlig och så som unga vuxna faktiskt talar och skriver (chatt får vara chatt: "asså",
  "typ", korta repliker), men alltid korrekt för det register den visar. Svenska citattecken ”…”, repliker med
  tankstreck (– Tja!), inga dubbla blanksteg.
- Japanska: naturlig, i motsvarande register (くだけた言い方 för vardagligt), furigana `{漢字|かんじ}` på varje kanji.
- Fakta (kåren, nationer, korridor, CSN, Systembolaget) ska vara riktiga och tidlösa; annars
  `factSources=[('påstående', 'källa', 'årligen'|'aldrig')]`.

## Rör inte
`plan.json`, `modules.json`, `units.json`, `order.json`, `systems.json`, katalogen, `src/`-kod utöver din wordArt-fil
och raden i `render.ts`, andra gruppers skript och moduler. Skriv bara i din egen arbetskopia (worktree).

## Rapport (ditt slutsvar, kort)
- modulerna i ordning: k, modul-ID, titel
- nya poster, nya betydelser, ändrade befintliga betydelser (även de som hör till andra moduler), utbytta ord och varför
- textord, bilder (symboler, animationer), passiva ord
- moduler som inte blev rena, testfel, språkliga eller faktamässiga osäkerheter
