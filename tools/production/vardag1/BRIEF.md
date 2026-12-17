# Vardag 1 i Vardagssvenska (etapp 7) – instruktion för en agent

Du skriver om en del av Vardag 1: ett antal **tiomoduler** i ett spår. Läs den här filen, exemplet
`tools/production/grundkurs/mat/gk005_heltal-och-naturliga-tal.py` (samma byggsätt; du anropar `vd(...)` i stället för
`gk(...)`) och avsnitten *Språk* och *Förklaringar* i `docs/PRODUCTION_BRIEF.md` (bara de). Läs inte CHANGELOG.md, inte
planen och inte andra spårs skript.

## Bakgrund i tre meningar
Appen har två system som turas om varannan dag: Vardagssvenska och Universitetsord. Vardag 1 är Vardagssvenskas första
274 dagar: 209 tiomoduler med befintliga ord och 65 moduler i två nya ämnen (skrivs av andra). Omskärningen är **gjord och
fryst** (`tools/production/vardag1/units.json`): varje tiomodul har exakt tio bestämda ord i bestämd ordning, och ordningen
på vägen ligger fast. Din uppgift är att varje tiomodul blir läsbar för den som följer vägen: **noll okända ordformer** i
allt som modulen visar.

## Regeln som kontrolleras
En text i modulen får bara använda grundordförrådet, ord som lärs ut **tidigare på vägen** (i båda systemen) och modulens
egna ord (ett ords definition och exempel får använda ordet självt och orden före det i modulen; lästexten och frågorna
får använda alla tio). Kontrollen: `npm run -s path:check -- --vunits <n>` (eller modul-ID). Den visar varje text med
okända ordformer. Siffran ska bli **0** för varje modul du lämnar ifrån dig.

Det som räknas: lästextens rubrik och stycken, frågor, alternativ och frågeförklaringar, och för vart och ett av de tio
orden: `defSv`, exemplen, `explanation`, `usageNote`, `frame` – och **de andra betydelserna av samma uppslagsord**
(definition och exempel), som visas på ordkortet. Samtalsuppgiften och allt japanskt kontrolleras inte mot ordförrådet.

De första modulerna på vägen har nästan inget att luta sig mot: dag 1 har bara grundordförrådet. Skriv därför enkelt
från början, särskilt i moduler med lågt n.

## Arbetsgång per tiomodul (i ordning, n stigande)
1. `python3 tools/production/vardag1/show.py <n>` visar enheten, dagen i Vardag 1 och de tio orden med allt som
   kontrolleras. `npm run -s path:check -- --vunits <n>` visar de okända ordformerna just nu (texten är ännu ett utkast
   från en gammal modul).
2. **Orden.** Rätta varje okänd ordform i ordens texter med `fix('<senseId>', fält=…)` överst i skriptet:
   - Skriv om meningen med enklare ord. Behåll betydelsen, nivån och kvaliteten (förklaringen förklarar fortfarande
     praktisk användning och skillnaden mot grannord, B2+ har minst två exempel, en förklaring är minst 60 tecken).
   - Ändra det japanska i samma `fix` så att svenska och japanska säger samma sak (`examples` är hela listan med
     `{'sv','ja'}`, `explanation`/`usageNote` är `{'sv','ja'}`). Furigana på varje kanji.
   - Byt aldrig ord i enheten, ändra aldrig `ja`/`level`/bilder, ta aldrig bort en betydelse.
   - En okänd form kan också försvinna om ordet byts mot en annan böjning som redan är känd – men kontrollera alltid.
3. **Modulen.** Skriv `tools/production/vardag1/<spår>/vdNNN_<slug>.py` (spår: hem, manniskan, samtal, samhalle,
   fritid; NNN = n med tre siffror) som börjar med
   `import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` och `from vd import *`
   och anropar `vd(n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=[…])`:
   - **Titel**: säger vad de tio orden har gemensamt, i katalogens stil ("Vanliga grönsaker", "Tacka och svara på tack"),
     högst cirka 40 tecken. **Titeln får inte vara densamma som en annan moduls titel**: de flesta gamla moduler som orden
     kommer från står kvar längre fram på vägen med sina övriga ord, så `show.py` säger "OBS" när arbetstiteln redan
     används. Välj då en titel som skiljer sig ("Grönsaker i affären" i stället för "Vanliga grönsaker"). `vd()` stoppar
     en titel som redan finns. `titleJa` med furigana. Arbetstitlar med "fortsättning" ska alltid bytas.
   - **slug**: modul-ID:t blir `m.<slug>` för moduler utan gammalt ID (show.py säger vilket). Små bokstäver a–z, siffror
     och bindestreck (å/ä → a, ö → o), gärna titeln. Har modulen ett gammalt ID används det oavsett slug.
   - **descSv/descJa**: vad eleven lär sig att göra eller säga, inte en uppräkning av orden (spärren stoppar en uppräkning).
   - **level**: modulens nivå efter orden (A1, A2, B1 eller B2).
   - **Lästexten** är en vardagstext i Sverige: en liten berättelse, ett samtal, ett meddelande, en anslagstavla eller ett
     mejl, 120–200 ord i 4–6 stycken (kortare för A1). Den använder **alla tio ord** (någon böjningsform av varje), så att
     de syns i ett naturligt sammanhang. Ord som `show.py` kallar *inflyttade* hör till ämnet men står där för att
     Universitetsord behöver dem tidigt: ge dem en naturlig plats i texten. Fakta ska vara riktiga (svenska förhållanden:
     Systembolaget, vårdcentralen, SL, kronor); undvik priser, årtal och regler som kan ändras, annars
     `factSources=[('påstående', 'källa', 'årligen'|'aldrig')]`.
     Personer: fria namn ur `quality/characters.json` (`role: "fri"`: Sara, Karin, Kenji, Johan, Yuki, Jonas, Anna …).
     Aiko, Erik, Mia, Leo och Mei är fasta figurer: använd dem bara enligt deras `note` (familjen Aiko och Erik med barnen
     Mia och Leo), aldrig som främlingar.
     Gärna (inget krav): några ord som lärts ut tidigare på vägen i andra ämnen, så att orden kommer tillbaka.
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
   `python3 tools/production/vardag1/rename_new.py && npm run -s content:index` efter skriptet, så att ordningen och
   förkunskaperna pekar på det nya ID:t. Kör **aldrig** `npm run tracks:order`: ordningen är fryst.
5. `git add -A && git commit -m "Vardag 1 <n>: <titel>"` efter varje modul, så att inget går förlorat om du avbryts.
   Avsluta commit-meddelandet med en tom rad och raderna
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` och
   `Claude-Session: https://claude.ai/code/session_01MuhnHLTte1yhM6r4YbXFVG`. Pusha inte.

## Språk och stil
- Svenska enligt SAOL/SO, naturlig och enkel, som man talar och skriver i vardagen. Korta meningar, men inte barnsliga:
  läsaren är vuxen. Svenska citattecken ”…”, repliker med tankstreck (– Hej!), inga `..`, inga dubbla blanksteg, inga
  dubbla ord.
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
