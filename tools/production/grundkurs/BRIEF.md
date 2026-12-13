# Grundkursen i Universitetsord (etapp 6) – instruktion för en agent

Du skriver om en del av Grundkursen i Universitetsord: ett antal **tiomoduler** i ett spår. Läs den här filen, exemplet
`tools/production/grundkurs/mat/gk005_heltal-och-naturliga-tal.py` och avsnitten *Språk* och *Förklaringar* i
`docs/PRODUCTION_BRIEF.md` (bara de). Läs inte CHANGELOG.md, inte planen och inte andra spårs skript.

## Bakgrund i tre meningar
Appen har två system som turas om varannan dag, och Universitetsord börjar med Grundkursen: 28 moduler Studiesvenska
och 246 tiomoduler i sex ämnesspår. Omskärningen är **gjord och fryst** (`units.json`): varje tiomodul har exakt tio
bestämda ord i bestämd ordning, och ordningen på vägen (`src/content/data/tracks/order.json`) ligger fast. Din uppgift
är att varje tiomodul blir läsbar för den som följer vägen: **noll okända ordformer** i allt som modulen visar.

## Regeln som kontrolleras
En text i modulen får bara använda grundordförrådet, ord som lärs ut **tidigare på vägen** (i båda systemen) och modulens
egna ord (ett ords definition och exempel får använda ordet självt och orden före det i modulen; lästexten och frågorna
får använda alla tio). Kontrollen: `npm run -s path:check -- --units <n>` (eller modul-ID). Den visar varje text med
okända ordformer. Siffran ska bli **0** för varje modul du lämnar ifrån dig.

Det som räknas: lästextens rubrik och stycken, frågor, alternativ och frågeförklaringar, och för vart och ett av de tio
orden: `defSv`, exemplen, `explanation`, `usageNote`, `frame` – och **de andra betydelserna av samma uppslagsord**
(definition och exempel), som visas på ordkortet. Samtalsuppgiften och allt japanskt kontrolleras inte mot ordförrådet.

## Arbetsgång per tiomodul (i ordning, n stigande)
1. `python3 tools/production/grundkurs/show.py <n>` visar enheten och de tio orden med allt som kontrolleras.
   `npm run -s path:check -- --units <n>` visar de okända ordformerna just nu (texten är ännu den gamla modulens).
2. **Orden.** Rätta varje okänd ordform i ordens texter med `fix('<senseId>', fält=…)` överst i skriptet:
   - Skriv om meningen med enklare ord. Behåll betydelsen, nivån och kvaliteten (förklaringen förklarar fortfarande
     praktisk användning och skillnaden mot grannord, B2+ har minst två exempel, en förklaring är minst 60 tecken).
   - Ändra det japanska i samma `fix` så att svenska och japanska säger samma sak (`examples` är hela listan med
     `{'sv','ja'}`, `explanation`/`usageNote` är `{'sv','ja'}`). Furigana på varje kanji.
   - Byt aldrig ord i enheten, ändra aldrig `ja`/`level`/bilder, ta aldrig bort en betydelse.
   - En okänd form kan också försvinna om ordet byts mot en annan böjning som redan är känd – men kontrollera alltid.
3. **Modulen.** Skriv `tools/production/grundkurs/<spår>/gkNNN_<slug>.py` (spår i små bokstäver: stu, sam, his, nat,
   mat, tek; NNN = n med tre siffror) som anropar `gk(n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=[…])`:
   - **Titel**: "ren" modul – behåll den gamla titeln om den stämmer med orden. Annars en ny titel som säger vad de tio
     orden har gemensamt, i katalogens stil ("Kraft och massa", "Städer i medeltidens Europa"), högst cirka 40 tecken,
     inte samma som en annan moduls titel. `titleJa` med furigana.
   - **slug**: modul-ID:t blir `m.<slug>` för moduler utan gammalt ID (show.py säger vilket). Små bokstäver a–z, siffror
     och bindestreck (å/ä → a, ö → o), gärna titeln. Har modulen ett gammalt ID används det oavsett slug (ange titelns slug ändå).
   - **descSv/descJa**: vad eleven lär sig, inte en uppräkning av orden (spärren stoppar en uppräkning).
   - **level**: B1, eller B2 om orden är tydligt svårare.
   - **Lästexten** är en liten lärobokstext i ämnet: 150–230 ord i 4–5 stycken, som förklarar begreppen med definition,
     exempel och jämförelse. Den använder **alla tio ord** (någon böjningsform av varje). Fakta ska vara riktiga; undvik
     årtal, siffror och regler som kan ändras, annars `factSources=[('påstående', 'källa', 'årligen'|'aldrig')]`.
     Personer är frivilliga; använd i så fall fria namn ur `quality/characters.json` (Kenji, Sara, Ali, Karin och
     andra med `role: "fri"`), aldrig Aiko, Erik, Mia, Leo eller Mei.
     Gärna (inget krav): några ord som lärts ut tidigare i andra ämnen, så att orden kommer tillbaka i nya sammanhang.
   - **Fem frågor** med `ch(...)` (fyra alternativ, det rätta först i listan) och `tf(...)`, fokus `detail`, `usage` eller
     `inference`, minst en av varje sort. `explanationSv` **citerar en mening exakt som den står i texten**
     (spärren kontrollerar det), `explanationJa` förklarar på japanska med furigana.
   - **Samtalet**: ett scenario och fyra frågor att prata om (frivilligt i appen, kontrolleras inte mot ordförrådet).
4. Kör skriptet med `python3 <skript>` och sedan, tills allt är rent:
   - `npm run -s path:check -- <modul-ID>` → 0 okända ordformer
   - `node scripts/audit-content.mjs --module <modul-ID>` → "uppfyller kontraktet"
   - `npm run -s module:validate -- <modul-ID>` → inga fel för modulen (rader om *katalog* får du bortse från: placeringen
     i katalogen görs av integratören).
   Kör skriptet igen efter varje ändring (det är idempotent). Får modulen ett nytt ID: kör
   `python3 tools/production/grundkurs/rename_new.py && npm run -s content:index` efter skriptet, så att ordningen och
   förkunskaperna pekar på det nya ID:t (annars visar module:validate falska fel). Kör **aldrig** `npm run tracks:order`:
   ordningen är fryst.
5. `git add -A && git commit -m "Grundkurs <n>: <titel>"` efter varje modul, så att inget går förlorat om du avbryts.
   Avsluta commit-meddelandet med en tom rad och raderna
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` och
   `Claude-Session: https://claude.ai/code/session_01MuhnHL4zVPR5hdnvoj3dYQ`. Pusha inte.

## Språk och stil
- Svenska enligt SAOL/SO, naturlig och enkel. Korta meningar, men inte barnsliga: läsaren är vuxen och ska läsa på
  universitetet. Svenska citattecken ”…”, inga `..`, inga dubbla blanksteg, inga dubbla ord.
- Japanska: naturlig, med furigana `{漢字|かんじ}` på varje kanji och rätt läsning i sammanhanget.
- Skriv enkelt från början, så blir kontrollen snabb: grundord (`src/content/data/core/coreVocabulary.json`) och de ord
  modulen själv lär ut. Ord som lärts tidigare på vägen går också, men pröva dem med path:check.

## Rör inte
`units.json`, `order.json`, `systems.json`, katalogen, `src/`-kod, andra spårs skript och andra tiomoduler än dina.
Skriv bara i din egen arbetskopia (worktree).

## Rapport (ditt slutsvar, kort)
- tiomodulerna i ordning: n, modul-ID, titel
- betydelser du ändrat med `fix` som hör till andra moduler än dina (som andra betydelser eller delade ord)
- moduler som inte blev rena (med de okända formerna och varför), och språkliga eller faktamässiga osäkerheter
