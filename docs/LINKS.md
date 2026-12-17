# Rätt ord i texterna: `senseLinks` (1.17 del 4)

Varje ord i en lästext, en läsfråga och i ordbokens definitioner, förklaringar, användningsråd och exempel kan tryckas på och öppnar ordboken. Före 1.17 gissade appen: en form som hörde till flera uppslagsord fick det första, och grundord utan egen post länkades till ett annat ord som stavas likadant (*fria* öppnade *fira*, *var* öppnade *var* "pus", *Vad* öppnade *vad* på benet). Från del 4 har varje sådant ord en **anteckning** med den betydelse ordet har i just den meningen.

## Format

- Modul: `reading.senseLinks`, med en nyckel per text: `p0`, `p1` … (stycken), `<fråge-id>.prompt` och `<fråge-id>.expl`.
- Ordbok: `senseLinks` på betydelsen, med nycklarna `def`, `expl`, `use` och `ex0`, `ex1` …
- Varje text: `{ "<ordnummer>": "<senseId>" | "-" }`. Ordnumret räknas från 0 bland orden i texten (som `segmentText` räknar dem). `"-"` betyder ingen länk (ett namn, en partikel som *om* i *tycka om*, eller en betydelse som ordboken saknar).
- En anteckning på första ordet i ett uttryck (*gå på*, *ta upp*) länkar hela uttrycket om betydelsen hör till uttrycket, annars bara ordet.

## Vad som räknas som riskabelt

`src/content/tools/senseLinks.ts` (`riskAt`):
- **many:** formen hör till mer än ett uppslagsord (*var*, *för*, *om*, *kort*, *fria*).
- **guard:** formen står i `data/core/linkGuard.json` (`auto`/`manual`).
- **pair:** ett flerordsuttryck i `linkGuard.pairs` (*gå på*, *ta i*, *vara för*), som ofta inte är uttrycket.
- **name:** ett ord med stor bokstav som står bland namnen i `coreVocabulary.json`.

Utan anteckning visas en riskabel form som vanlig text eller som en lista över alla ord den kan vara, aldrig som ett gissat ord.

## CI-måttet

`npm run links:check` (i CI): *tvetydiga länkar utan anteckning*, *anteckningar som inte passar* (texten eller ordboken har ändrats) och *oanvända anteckningar* ska alla vara 0.

## När måttet inte är 0

1. `npm run links:annotate -- --queue 500 --apply tools/links/answers/*.json` – reglerna (`src/content/tools/senseRules.ts`, `senseRuleTable.ts`) bestämmer det de kan, och resten skrivs till `tools/links/queue/` (ignoreras av git).
2. Läs kön i sammanhang enligt `tools/links/READER.md` (högst tre läsare parallellt) och spara svaren som `tools/links/answers/bNN.json`.
3. `npm run links:annotate -- --write --apply tools/links/answers/*.json`, sedan `npm run links:check` och `npm run content:version`.

Svaren i `tools/links/answers/` är versionerade: de är läsningen och används igen när anteckningarna räknas om. `--fresh` räknar om alla regelanteckningar från början (används efter en regeländring), och `--fresh --sample 200` tar ett seedat stickprov av reglernas beslut för ett blindtest.
