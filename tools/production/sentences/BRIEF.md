# Luckfrågornas felalternativ och meningsbanken: produktionsbrief (24 december)

Läs bara den här filen och underlagen för dina egna moduler.

## Varför
Luckfrågan ("Vilket ord passar i meningen?") visar en mening med en lucka och fyra ord. Produktägaren (20 december): *alla alternativ ska vara grammatiskt korrekta, men bara ett alternativ ska vara logiskt möjligt.* Ett exempel som inte håller: "Sverige har många ___ i olika delar av landet." med alternativen *stick, innanhav, lärosäten, riktmärken*. "Innanhav" passar också logiskt. I dag väljs felalternativen automatiskt (samma ordklass, genus och form, annat ämne), och det räcker inte. Därför granskas felalternativen nu för hand, mening för mening.

## Steg 1 (nu, publiceras direkt): felalternativ till ordbokens exempel
För varje modul på stigen skriver du filen `src/content/data/sentences/<modul utan "m.">.json`:

```json
{ "moduleId": "m.rummen-hemma-och-stadning", "senses": { "s.kök.1": [ { "level": 0, "sv": "Vi äter frukost i köket.", "ja": "{私|わたし}たちは…", "wrong": ["s.flygplan.1", "s.päron.1", "s.suddgummi.1"] } ] } }
```

- Ta med **varje** ord som modulen äger (underlaget listar dem) och **varje** exempel i ordboken som innehåller ordet, ordagrant (`sv` och `ja` kopieras från underlaget), med `level: 0`.
- `wrong` har 3–5 betydelse-ID:n. Varje alternativ ska:
  - ha samma ordklass, för substantiv samma genus, och ha den form som meningen kräver. Kontrollen prövar det.
  - göra meningen **grammatiskt riktig men logiskt omöjlig eller tydligt orimlig**. Sätt in ordet i luckan och läs meningen. Om den skulle kunna vara sann någonstans, i någon situation, så byt ord.
  - vara ett vanligt ord, helst ett som eleven redan har mött. Underlaget föreslår kandidater i `wrongCandidates`, men du får ta vilket betydelse-ID som helst ur ordboken.
- Undvik ord från samma ämne som målordet, synonymer, motsatsord (*ren/smutsig* passar båda i "Golvet är ___"), över- och underbegrepp och ord som ofta står ihop med målordet.
- Finns det **inget** ord som är både grammatiskt riktigt och logiskt omöjligt (bindeord som *medan*, *innan*, *tills*, ett räkneord som är ensamt i sin ordklass), skriv `"gap": false` i stället för `wrong`. Då blir meningen aldrig en luckfråga, och övningen tar en annan mening eller en annan övningstyp. Använd det bara när du verkligen har prövat.
- Variera alternativen mellan meningarna, så att samma tre ord inte kommer i varje fråga.

## Steg 2 (släpps efter julafton kl. 15.00): tio nya meningar per ord
Samma fil får för varje ord också 4 meningar på nivå 1, 3 på nivå 2 och 3 på nivå 3. Varje mening har `sv`, `ja` med furigana på varje kanji och `wrong` som ovan.
- Nivå 1 är kort och enkel, med grundord och ord som redan lärts ut. Kontrollen prövar ordförrådet.
- Nivå 2 är vardaglig, 8–14 ord lång.
- Nivå 3 är längre eller formellare, gärna med bisats.
- Ordet ska stå med i varje mening, gärna i olika böjningsformer. Ingen mening får upprepas.
- Mallen att följa är `rummen-hemma-och-stadning.json`, som har båda stegen.

## Arbetsgång
1. `npm run sentences -- --brief-next 10 --part <0|1|2>` skriver underlag för de tio nästa modulerna på stigen i din del (var tredje modul) till `tools/production/sentences/brief/`. Grupp A har del 0, B del 1 och C del 2.
2. Skriv filerna. Kontrollera med `npm run sentences -- --check m.<modul> …` tills den säger OK.
3. Gör en commit för var tionde modul och pusha till din gren (`claude/kapiteltexter-a/-b/-c`). Säg till i tråden *Kapitelprov per underämne*. Ändra inga andra filer.
