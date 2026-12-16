import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.revision.2', examples=[
 {'sv': 'Vi arbetar efter ritningens senaste revision.', 'ja': '{私|わたし}たちは{図面|ずめん}の{最新|さいしん}の{改訂版|かいていばん}に{従|したが}って{作業|さぎょう}しています。'},
 {'sv': 'Ritningen har ändrats tre gånger och är nu på revision C.', 'ja': 'その{図面|ずめん}は3{回|かい}{変更|へんこう}され、{今|いま}は{改訂版|かいていばん}Cです。'}])
reading = ('En produkt blir aldrig helt färdig', [
 'När ett företag utvecklar en ny produkt börjar man ofta med en attrapp, en sak som ser ut som den riktiga men inte fungerar. Den kan vara gjord av trä eller kartong. Med attrappen kan man se hur stor produkten blir och hur den känns att hålla i. Sedan bygger man en prototyp som fungerar och kan testas.',
 'Även när produkten har börjat säljas hittar man fel. Nästan alla nya produkter har barnsjukdomar, små problem som dyker upp i början. Det kan vara en lucka som inte stänger ordentligt eller en skruv som lossnar. När någon i fabriken eller hos en kund upptäcker ett fel, skriver man en avvikelserapport. Den beskriver vad som gick fel, så att man kan rätta till det och undvika samma fel igen.',
 'Ofta visar felen sig först efter lång tid. Stål som inte har skyddats ordentligt kan rosta när det blir fuktigt, och delar som rör sig mot varandra får slitage. Ett lock av glas kan spricka om det blir för varmt. Lösningen blir då en konstruktionsändring: man ändrar ett mått, väljer ett annat material eller lägger till ett skydd.',
 'Varje konstruktionsändring måste synas på ritningen. Ritningen får då en ny revision, ofta med en bokstav: A, B, C och så vidare. Det är viktigt att alla i fabriken arbetar efter samma revision. Annars kan en del tillverkas efter en gammal ritning, och då passar den kanske inte.',
 'Ändringarna testas i verkstaden innan de börjar gälla. Där måste alla använda skyddsutrustning, till exempel glasögon, hörselskydd och handskar. Många har också en overall, där jacka och byxor sitter ihop, så att inga lösa kläder kan fastna i maskinerna.'],
 [ch('q1', 'usage', 'Vad är skillnaden mellan en attrapp och en prototyp?', ['En prototyp fungerar, en attrapp gör det inte', 'En attrapp är alltid större', 'En prototyp är gjord av kartong', 'Det finns ingen skillnad'],
     'Sedan bygger man en prototyp som fungerar och kan testas.', 'ダミーは{動|うご}きませんが、プロトタイプは{動|うご}いてテストできます。'),
  tf('q2', 'detail', 'En avvikelserapport skriver man för att straffa den som gjorde fel.', False,
     'Den beskriver vad som gick fel, så att man kan rätta till det och undvika samma fel igen.', '{不適合報告書|ふてきごうほうこくしょ}は、{間違|まちが}いを{直|なお}し、{同|おな}じ{間違|まちが}いを{防|ふせ}ぐために{書|か}きます。'),
  ch('q3', 'detail', 'Vad kan hända med stål som inte har skyddats ordentligt?', ['Det kan rosta', 'Det kan smälta', 'Det kan bli glas', 'Det kan bli lättare'],
     'Stål som inte har skyddats ordentligt kan rosta när det blir fuktigt, och delar som rör sig mot varandra får slitage.', 'きちんと{保護|ほご}されていない{鋼鉄|こうてつ}は、{湿気|しっけ}でさびることがあります。'),
  ch('q4', 'inference', 'Varför måste alla i fabriken arbeta efter samma revision?', ['Annars kan delarna bli fel', 'Annars blir ritningen dyrare', 'Annars rostar delarna', 'Annars behövs ingen skyddsutrustning'],
     'Annars kan en del tillverkas efter en gammal ritning, och då passar den kanske inte.', '{古|ふる}い{図面|ずめん}で{部品|ぶひん}を{作|つく}ると、{合|あ}わないかもしれないからです。'),
  tf('q5', 'inference', 'En overall kan minska risken för olyckor vid maskinerna.', True,
     'Många har också en overall, där jacka och byxor sitter ihop, så att inga lösa kläder kan fastna i maskinerna.', 'つなぎを{着|き}ると、{服|ふく}が{機械|きかい}に{巻|ま}き{込|こ}まれにくくなります。')])
conv = ('Ni pratar om produkter som har gått sönder eller haft fel.',
 ['Har du köpt en ny produkt som hade barnsjukdomar? Vad hände?', 'Vilka saker hemma har rostat eller blivit slitna?',
  'Tycker du att det är bra att företag uppdaterar sina produkter ofta? Varför?', 'Vilken skyddsutrustning har du använt i skolan eller på jobbet?'])
fd(378, 'att-forbattra-en-produkt', 'Att förbättra en produkt', '{製品|せいひん}を{改良|かいりょう}する',
   'Lär dig förklara hur en produkt testas och förbättras, hur man rapporterar fel och hur ändringar förs in på ritningen.',
   '{製品|せいひん}がどのようにテストされ{改良|かいりょう}されるか、{不具合|ふぐあい}をどう{報告|ほうこく}するか、そして{変更|へんこう}をどう{図面|ずめん}に{反映|はんえい}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['produktutveckling', 'teknik'])
