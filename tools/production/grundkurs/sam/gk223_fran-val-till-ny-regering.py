import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.släppa-fram.1', examples=[
    {'sv': 'Bilen stannade och släppte fram mig.', 'ja': '{車|くるま}が{止|と}まって、{私|わたし}を{先|さき}に{通|とお}してくれました。'}])
fix('s.godkänna.1', examples=[
    {'sv': 'Föreningen godkände den nya köparen.', 'ja': '{組合|くみあい}は{新|あたら}しい{買|か}い{手|て}を{承認|しょうにん}しました。'}])

reading = ('Från val till ny regering', [
 'Inför ett val kandiderar många personer. Varje parti har en lista med kandidater, och väljarna kan kryssa den kandidat som de helst vill ha i riksdagen.',
 'Efter valet räknas rösterna. Om inget block har fått mer än hälften av platserna, kan ett litet parti bli vågmästare. Då kan det bestämma vilken sida som får makten. Under tiden fortsätter den sittande regeringen att arbeta som övergångsregering. Den gör det vanliga arbetet men fattar inga stora nya beslut.',
 'Partierna förhandlar, och ofta skriver några av dem ett samarbetsavtal. I avtalet står vad de ska göra tillsammans de kommande åren. Ett parti som inte vill vara med i regeringen kan ändå släppa fram en statsminister. Det betyder att partiet inte röstar emot.',
 'Sedan är det statsministeromröstning. Förslaget behöver inte få ja från mer än hälften. Riksdagen godkänner förslaget om inte mer än hälften av riksdagsledamöterna röstar nej. Om riksdagen säger nej fyra gånger, måste det bli ett nytt val.',
 'När den nya regeringen har tillträtt, läser statsministern upp regeringsförklaringen i kammaren. Där berättar statsministern vad regeringen vill göra. En regeringsförklaring läses också upp varje höst, när riksdagen börjar arbeta efter sommaren.'],
 [ch('q1', 'usage', 'Vad betyder det att ett parti blir vågmästare?', ['Det kan bestämma vilken sida som får makten', 'Det får flest röster i valet', 'Det får alla ministrar', 'Det kan inte vara med i riksdagen'],
     'Då kan det bestämma vilken sida som får makten.', 'その{党|とう}は、どちらの{側|がわ}が{権力|けんりょく}を{得|え}るかを{決|き}めることができます。'),
  ch('q2', 'detail', 'Vad gör en övergångsregering?', ['Det vanliga arbetet, men inga stora nya beslut', 'Skriver ett nytt samarbetsavtal', 'Väljer en ny talman', 'Ingenting alls'],
     'Den gör det vanliga arbetet men fattar inga stora nya beslut.', '{暫定政府|ざんていせいふ}はふだんの{仕事|しごと}をしますが、{大|おお}きな{新|あたら}しい{決定|けってい}はしません。'),
  tf('q3', 'detail', 'För att bli statsminister måste man få ja från mer än hälften av riksdagsledamöterna.', False,
     'Förslaget behöver inte få ja från mer än hälften.', '{首相|しゅしょう}{承認|しょうにん}には、{過半数|かはんすう}の{賛成|さんせい}は{必要|ひつよう}ありません。'),
  ch('q4', 'inference', 'Hur kan ett parti släppa fram en statsminister?', ['Genom att inte rösta emot', 'Genom att bli minister', 'Genom att skriva regeringsförklaringen', 'Genom att kandidera i valet'],
     'Det betyder att partiet inte röstar emot.', '{反対|はんたい}{票|ひょう}を{入|い}れないことで、{首相|しゅしょう}を{通|とお}します。'),
  tf('q5', 'detail', 'Statsministern läser upp en regeringsförklaring varje höst.', True,
     'En regeringsförklaring läses också upp varje höst, när riksdagen börjar arbeta efter sommaren.', '{施政方針演説|しせいほうしんえんぜつ}は、{夏|なつ}の{後|あと}に{国会|こっかい}が{始|はじ}まる{毎年|まいとし}{秋|あき}にも{読|よ}み{上|あ}げられます。')])
conv = ('Ni pratar om vad som händer efter ett val.',
 ['Skulle du vilja kandidera i ett val? Till vad?', 'Är det bra eller dåligt att ett litet parti kan bli vågmästare?',
  'Hur godkänns en ny regeringschef i Japan?', 'Vad skulle du vilja höra i en regeringsförklaring?'])
gk(223, 'fran-val-till-ny-regering', 'Från val till ny regering', '{選挙|せんきょ}から{新|あたら}しい{政府|せいふ}へ',
   'Lär dig förklara vad som händer i Sverige mellan ett val och den dag då en ny regering tillträder.',
   'スウェーデンで、{選挙|せんきょ}から{新|あたら}しい{政府|せいふ}が{就任|しゅうにん}するまでの{間|あいだ}に{何|なに}が{起|お}こるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'val', 'regering'],
   factSources=[('Talmannens förslag till statsminister godkänns om inte mer än hälften av riksdagens ledamöter röstar nej; efter fyra nej ska extra val hållas inom tre månader.', 'Regeringsformen 6 kap. 4–5 §§ (riksdagen.se)', 'årligen'),
                ('En regering som har avgått fortsätter som övergångsregering tills en ny regering har tillträtt.', 'Regeringsformen 6 kap. 10 § (riksdagen.se)', 'årligen'),
                ('Statsministern lämnar en regeringsförklaring när riksmötet öppnar på hösten.', 'Riksdagen: Riksmötets öppnande (riksdagen.se)', 'årligen')])
