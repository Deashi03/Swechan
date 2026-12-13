# Kompissvenska och Småord & sambandsord (etapp 7) – instruktion för ordlistorna

Du gör **ordlistorna** för två nya ämnen i Vardagssvenska, inte modulerna själva. Resultatet är
`tools/production/kompis/plan.json` och en kort `tools/production/kompis/PLAN.md` som förklarar valen.

## Ämnena (produktägarens godkända plan)
- **Kompissvenska** (katalog R02-A07, 47 tiomoduler): språket mellan vänner som läroböcker hoppar över. Teman:
  - *Hälsa och hänga*: Tja och läget, Hänga med och hitta på, Säga ja, nej och kanske, Bli sen och ställa in, Tack för senast, Vi hörs (ord som saknas i dag: tja, läget, puss, sköt om dig, ha tid)
  - *Småord i samtalet*: Liksom och typ, Ju, väl och nog, Asså och ba, Jaha, jaså och nja, Hålla med och tveka, Byta ämne (liksom, asså, ba, i alla fall, du vet)
  - *Reagera och förstärka*: Vad kul och vad skönt, Vad jobbigt och vad synd, Jätte, skit och as, Grymt, sjukt och galet, Lugnt och ingen fara, Fula ord att känna igen (kul, härligt, shit, najs, skitsamma, stackare)
  - *Slang och chatt*: Kille, tjej och polare, Käk, bärs och stålar, Plugga, softa och dra, Förkortningar i chatten, Nån, nåt och sen, Skämta och retas (snubbe, brorsa, käka, snacka, peppad, lol, messa)
  - *Studentliv*: Nollning och kår, Korridor och studentrum, Tentaplugg, Fika och lunchlåda, Sittning och fest, Dagen efter (nollning, kår, studentrum, labb, sittning, bakis)
  Varje tema blir en eller två tiomoduler, sammanlagt 47. *Fula ord att känna igen*: milda och vanliga svordomar och
  kraftuttryck som man hör (t.ex. fan, jävlar, helvete, skit, fy fan, jäkla, sjutton), med en ordning från mildast; ingen
  nedsättande benämning av grupper av människor.
- **Småord & sambandsord** (katalog R02-A08, 18 tiomoduler): orden som binder ihop meningar och nyanserar dem.
  - *Binda ihop*: Eftersom och därför, Fast, ändå och däremot, Medan, innan och tills, Dessutom och till exempel, Om, ifall och annars, Formella sambandsord
  - *Nyansera*: Ofta, ibland och sällan, Ganska, rätt och väldigt, Kanske, nog och säkert, Redan, fortfarande och ännu, Bara, också och även, Tyvärr och faktiskt
  Varje tema en eller två tiomoduler, sammanlagt 18.

Varje menyskärm får ha högst **åtta** val. Dela därför Kompissvenska i **sju ämnesgrupper** (T01–T07, högst 7 moduler
var; Studentliv kan till exempel bli två grupper, eller Reagera och förstärka) och Småord & sambandsord i **tre** (T01–T03,
högst 7 var). Ge varje ämnesgrupp en titel på svenska och japanska (med furigana `{漢字|かんじ}`).

## Var modulerna ligger på vägen
`tools/production/vardag1/units.json` → `days`: rader med `new: "kompissvenska"|"smaord"` och `k` (modulens nummer i
ämnet) ligger på bestämda dagar i Vardag 1 (Kompissvenska 1 dag 3, Småord 1 dag 6 …). Modul k kommer alltså tidigt på
vägen och texterna måste kunna skrivas med grundordförrådet (`src/content/data/core/coreVocabulary.json`) och det som
lärts ut före dagen. Lägg därför de **enklaste och mest användbara** temana först (k = 1, 2 …): hälsningar, kul/skönt,
eftersom/därför, ofta/ibland. Studentlivet, fula ord och formella sambandsord sist.

## Ordreglerna
- **Exakt tio ord per modul**, och varje ord i högst en modul. Uppslagsord ur SAOL/SO (vardagligt språk är ok: *tja*, *asså*,
  *ba*, *najs*, *bakis* finns i SO eller SAOL; ta inte med ord som inte är etablerade). Fraser (*sköt om dig*, *i alla fall*,
  *vi hörs*) är ett ord.
- **Inga ord som redan lärs ut i en tiomodul**: `tools/production/kompis/taken.txt` är alla betydelser i tiomoduler
  (Vardag 1, Studiesvenska, Grundkursen). Kolla också grundordförrådet: ett **grundord** (t.ex. *och*, *men*, *eftersom*?)
  kan vara modulord om det är värt att öva (då lär modulen ut det på riktigt), men undvik de allra enklaste (*och*, *men*,
  *jag*). Ange `core: true` för dem.
- För varje ord: kör `python3 tools/production/senses.py <lemma>`. Finns uppslagsordet med rätt betydelse: använd dess
  `senseId` (`s.x.n`) – det flyttas fram från en senare modul, och det är bra. Finns det inte: skriv `+lemma` (ny post).
  Finns uppslagsordet men inte betydelsen: `+lemma#ny betydelse` och förklara i PLAN.md. Kontrollera att numret är rätt
  betydelse (vardagsbetydelsen, inte en fackbetydelse).
- Ange för varje nytt ord ordklass (SAOL), nivå (A1–C1) och japansk översättning (förslag, naturlig japanska, kortform
  ok), och om det är ett **textord**: ett ord som inte är substantiv, verb eller adjektiv (interjektion, adverb,
  konjunktion, partikel, fras utan bärande bild) och därför får förklaring + exempel i stället för bild. Substantiv, verb
  och adjektiv får alltid bild (även slang: *käka* är ett verb, *snubbe* ett substantiv).
- Märkning: ange `label` för vardagligt (`vard.`), slang (`slang`), svordom (`svordom`) eller formellt (`formellt`) där det passar.

## Utdata
`plan.json`: en lista med en rad per modul:
```json
{"subject": "kompissvenska", "k": 1, "topic": "T01", "slug": "tja-och-laget", "title": "Tja och läget",
 "titleJa": "…", "words": [{"w": "+tja", "pos": "interjection", "level": "A2", "ja": "やあ", "text": true, "label": "vard."},
                         {"w": "s.hej-då.1"}, …]}
```
plus en lista `topics` med `{subject, topic, titleSv, titleJa}`. Slug: a–z, 0–9, bindestreck (å/ä → a, ö → o), unik:
kontrollera att `src/content/data/modules/<slug>.json` inte finns.

PLAN.md: tabellen över modulerna, vilka befintliga betydelser som flyttas fram och från vilken modul, nya poster,
textord, och osäkerheter (ord där du tvekade om de är etablerade eller om betydelsen stämmer).

Rör inga andra filer. Committa inte.
