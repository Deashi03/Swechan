# Kurserna efter den första (etapp 10) – instruktion för en agent

Du skriver om en del av en kurs: ett antal **tiomoduler** i ett spår. Kurserna, med prefix och mapp:

| Kurs | System | Prefix | Mapp och byggare | Dagar i systemet |
| --- | --- | --- | --- | --- |
| Fortsättning | Universitetsord | `fo` | `tools/production/fortsattning/`, `from fo import *`, `fo(...)` | 275–548 |
| Fördjupning | Universitetsord | `fd` | `tools/production/fordjupning/`, `from fd import *`, `fd(...)` | 549–1 089 |
| Vardag 2 | Vardagssvenska | `v2` | `tools/production/vardag2/`, `from v2 import *`, `v2(...)` | 275–548 |
| Vardag 3 | Vardagssvenska | `v3` | `tools/production/vardag3/`, `from v3 import *`, `v3(...)` | 549–822 |
| Vardag 4 | Vardagssvenska | `v4` | `tools/production/vardag4/`, `from v4 import *`, `v4(...)` | 823–1 035 |

Uppdraget säger vilken kurs, vilket spår och vilka nummer (n). Läs den här filen, ett exempel i samma system (Universitetsord:
`tools/production/grundkurs/mat/gk005_heltal-och-naturliga-tal.py`; Vardagssvenska:
`tools/production/vardag1/hem/vd001_rummen-hemma-och-stadning.py`; samma byggsätt, du anropar kursens byggare)
och avsnitten *Språk* och *Förklaringar* i `docs/PRODUCTION_BRIEF.md` (bara de). Läs inte CHANGELOG.md, inte planen och
inte andra spårs skript.

## Bakgrund i tre meningar
Appen har två system som turas om varannan dag: Vardagssvenska och Universitetsord. Den första kursen i varje system
(Grundkurs, Vardag 1) är klar; nu skrivs resten (tabellen ovan). Omskärningen är **gjord och fryst**
(`tools/production/<kurs>/units.json`): varje tiomodul har exakt tio bestämda ord i bestämd ordning, och ordningen på
vägen ligger fast. Din uppgift är att varje tiomodul blir läsbar för den som följer vägen: **noll okända ordformer** i
allt som modulen visar.

## Regeln som kontrolleras
En text i modulen får bara använda grundordförrådet, ord som lärs ut **tidigare på vägen** (i båda systemen: de tidigare
kurserna och det som kommer före i den egna kursen) och modulens egna ord (ett ords definition och
exempel får använda ordet självt och orden före det i modulen; lästexten och frågorna får använda alla tio).
Kontrollen: `npm run -s path:check -- --<prefix> <n>`, till exempel `--fo 12` eller `--v3 40` (eller modul-ID;
flera: `--fo 3-7`). Den visar varje
text med okända ordformer. Siffran ska bli **0** för varje modul du lämnar ifrån dig.

Det som räknas: lästextens rubrik och stycken, frågor, alternativ och frågeförklaringar, och för vart och ett av de tio
orden: `defSv`, exemplen, `explanation`, `usageNote`, `frame` – och **de andra betydelserna av samma uppslagsord**
(definition och exempel), som visas på ordkortet. Samtalsuppgiften och allt japanskt kontrolleras inte mot ordförrådet.

Den som kommer hit har lärt sig minst 5 500 ord (i de sista kurserna över 10 000), så det finns mer att luta sig mot
än i den första kursen. Pröva ändå
varje ord som inte är ett grundord.

## Arbetsgång per tiomodul (i ordning, n stigande)
0. **Fortsätt där det är gjort.** Finns det redan ett skript `<prefix>NNN_*.py` för ett av dina n (git log visar
   "<kurs> <n>: …"), hoppa över det n. Ligger det ändrade filer kvar som inte är committade, börja med `git status`
   och avsluta eller kasta det arbetet.
1. `python3 tools/production/kurs2/show.py <prefix> <n>` visar enheten och de tio orden med allt som kontrolleras.
   `npm run -s path:check -- --<prefix> <n>` visar de okända ordformerna just nu (texten är ännu ett utkast
   från en gammal modul).
2. **Orden.** Rätta varje okänd ordform i ordens texter med `fix('<senseId>', fält=…)` överst i skriptet:
   - Skriv om meningen med enklare ord. Behåll betydelsen, nivån och kvaliteten (förklaringen förklarar fortfarande
     praktisk användning och skillnaden mot grannord, B2+ har minst två exempel, en förklaring är minst 60 tecken).
   - Ändra det japanska i samma `fix` så att svenska och japanska säger samma sak (`examples` är hela listan med
     `{'sv','ja'}`, `explanation`/`usageNote` är `{'sv','ja'}`). Furigana på varje kanji.
   - Byt aldrig ord i enheten, ändra aldrig `ja`/`level`/bilder, ta aldrig bort en betydelse.
   - En okänd form kan också försvinna om ordet byts mot en annan böjning som redan är känd – men kontrollera alltid.
3. **Modulen.** Skriv `tools/production/<kursmapp>/<spår>/<prefix>NNN_<slug>.py` (spår som i units.json:
   Universitetsord `studier, samhallsvetenskap, historia, natur, matematik, teknik`, Vardagssvenska
   `hem, manniskan, samtal, samhalle, fritid`; NNN = n med tre siffror) som börjar med
   `import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))` och
   `from <prefix> import *` och anropar `<prefix>(n, slug, titleSv, titleJa, descSv, descJa, level, reading, conv, tags=[…])`
   (samma argument för alla kurser):
   - **Titel**: "ren" modul (show.py visar typen) – behåll den gamla titeln om den stämmer med orden. Annars en ny titel
     som säger vad de tio orden har gemensamt, i katalogens stil ("Kraft och massa", "Tacka och svara på tack"), högst
     cirka 40 tecken. **Titeln får inte vara densamma som en annan moduls titel**: många gamla moduler som orden kommer
     från står kvar längre fram på vägen, så `show.py` säger "OBS" när arbetstiteln redan används. Välj då en titel som
     skiljer sig. Bygget stoppar en titel som redan finns. `titleJa` med furigana. Arbetstitlar med "fortsättning" ska
     alltid bytas.
   - **slug**: modul-ID:t blir `m.<slug>` för moduler utan gammalt ID (show.py säger vilket). Små bokstäver a–z, siffror
     och bindestreck (å/ä → a, ö → o), gärna titeln. Har modulen ett gammalt ID används det oavsett slug (ange titelns
     slug ändå).
   - **descSv/descJa**: vad eleven lär sig att göra, säga eller förstå, inte en uppräkning av orden (spärren stoppar en
     uppräkning).
   - **level**: modulens nivå efter orden (Vardagssvenska: A2, B1 eller B2; Universitetsord: B1 eller B2, C1 om orden är det).
   - **Lästexten.** Den använder **alla tio ord** (någon böjningsform av varje), så att de syns i ett naturligt sammanhang.
     - *Fortsättning och Fördjupning*: en liten lärobokstext i ämnet, 180–260 ord i 4–6 stycken (Fördjupning gärna
       220–300), som
       förklarar begreppen med definition, exempel och jämförelse, i den genre hon ska läsa på universitetet.
       Personer är frivilliga; använd i så fall fria namn ur `quality/characters.json` (`role: "fri"`).
     - *Vardag 2–4*: en vardagstext i Sverige – en liten berättelse, ett samtal, ett meddelande, en anslagstavla eller ett
       mejl, 140–220 ord i 4–6 stycken. Personer: fria namn ur `quality/characters.json` (`role: "fri"`: Sara, Karin,
       Kenji, Johan, Yuki, Jonas, Anna …). Aiko, Erik, Mia, Leo och Mei är fasta figurer: använd dem bara enligt deras
       `note` (familjen Aiko och Erik med barnen Mia och Leo), aldrig som främlingar.
     - Fakta ska vara riktiga (svenska förhållanden); undvik priser, årtal och regler som kan ändras, annars
       `factSources=[('påstående', 'källa', 'årligen'|'aldrig')]`.
     - Gärna (inget krav): några ord som lärts ut tidigare på vägen i andra ämnen, så att orden kommer tillbaka.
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
   `python3 tools/production/kurs2/rename_new.py && npm run -s content:index` efter skriptet, så att ordningen och
   förkunskaperna pekar på det nya ID:t. Kör **aldrig** `npm run tracks:order`: ordningen är fryst.
5. `git add -A && git commit -m "<kursens namn> <n>: <titel>"` efter varje modul, så att inget går förlorat om
   du avbryts. Avsluta commit-meddelandet med en tom rad och raderna
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` och
   `Claude-Session: https://claude.ai/code/session_01MuhnHGjuT258dS7KTNrgz1`. Pusha inte.

## Språk och stil
- Svenska enligt SAOL/SO, naturlig och enkel, som man talar och skriver. Korta meningar, men inte barnsliga: läsaren är
  vuxen. Svenska citattecken ”…”, repliker med tankstreck (– Hej!), inga `..`, inga dubbla blanksteg, inga dubbla ord.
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
