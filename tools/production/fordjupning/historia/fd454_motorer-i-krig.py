import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När motorerna tog över kriget', [
 'I början av 1900-talet gick de flesta soldater till fots, och hästar drog kanoner och vagnar. Femtio år senare såg krigen helt annorlunda ut. Förändringen kallas mekanisering: man började använda maskiner i stället för människor och djur.',
 'Flygplanen användes först för att se. Under första världskriget flög spaningsplan över fronten och fotograferade fiendens skyttegravar. Snart ville båda sidor stoppa varandras spaningsplan. Därför byggde man jaktplan, små och snabba flygplan som skulle skjuta ner fiendens flygplan.',
 'På marken kom stridsvagnen. Den hade larvfötter i stället för hjul, breda band av metall som gjorde att den kunde köra över lera och diken. Efter kriget blev arméerna allt mer motoriserade. Lastbilar tog över hästarnas arbete, och soldaterna åkte i stället för att gå.',
 'I början av andra världskriget visade Tyskland vad det nya sättet att slåss kunde göra. Divisioner med stridsvagnar och flygplan anföll tillsammans och tog sig snabbt långt in i fiendens land. Det kallades blixtkrig. Polen besegrades på några veckor 1939, och Frankrike på sex veckor 1940.',
 'Andra länder försökte skydda sig. Arméerna byggde upp pansarvärn, vapen och soldater som skulle stoppa stridsvagnar. Längs kusterna och gränserna ställde man upp stridsvagnshinder, stora block av betong i långa rader. I Skåne byggde Sverige under kriget en lång försvarslinje, och en del av blocken står kvar i landskapet ännu i dag.'],
 [ch('q1', 'usage', 'Vad betyder mekanisering?', ['Att man använder maskiner i stället för människor och djur', 'Att man bygger fler skyttegravar', 'Att soldaterna går till fots', 'Att man lagar gamla maskiner'],
     'Förändringen kallas mekanisering: man började använda maskiner i stället för människor och djur.', 'この{変化|へんか}を{機械化|きかいか}と{呼|よ}びます。{人|ひと}や{動物|どうぶつ}の{代|か}わりに{機械|きかい}を{使|つか}うようになったのです。'),
  ch('q2', 'detail', 'Varför byggde man jaktplan?', ['För att skjuta ner fiendens flygplan', 'För att fotografera skyttegravar', 'För att bära soldater', 'För att dra kanoner'],
     'Därför byggde man jaktplan, små och snabba flygplan som skulle skjuta ner fiendens flygplan.', 'そこで、{敵|てき}の{飛行機|ひこうき}を{撃|う}ち{落|お}とすための、{小|ちい}さくて{速|はや}い{戦闘機|せんとうき}が{作|つく}られました。'),
  tf('q3', 'detail', 'Stridsvagnens larvfötter gjorde att den kunde köra över lera och diken.', True,
     'Den hade larvfötter i stället för hjul, breda band av metall som gjorde att den kunde köra över lera och diken.', '{戦車|せんしゃ}には{車輪|しゃりん}の{代|か}わりにキャタピラがあり、ぬかるみや{溝|みぞ}を{越|こ}えて{走|はし}ることができました。'),
  ch('q4', 'inference', 'Vad var typiskt för blixtkrig?', ['Stridsvagnar och flygplan anföll tillsammans och snabbt', 'Arméerna stod still i skyttegravar', 'Hästar drog kanonerna', 'Man byggde stora block av betong'],
     'Divisioner med stridsvagnar och flygplan anföll tillsammans och tog sig snabbt långt in i fiendens land.', '{戦車|せんしゃ}と{飛行機|ひこうき}の{師団|しだん}が{一緒|いっしょ}に{攻撃|こうげき}し、すばやく{敵|てき}の{国|くに}の{奥|おく}まで{進|すす}みました。'),
  tf('q5', 'inference', 'Alla stridsvagnshinder i Skåne har tagits bort.', False,
     'I Skåne byggde Sverige under kriget en lång försvarslinje, och en del av blocken står kvar i landskapet ännu i dag.', 'スコーネには{戦争中|せんそうちゅう}に{長|なが}い{防衛線|ぼうえいせん}が{造|つく}られ、そのブロックの{一部|いちぶ}は{今|いま}も{残|のこ}っています。')])
conv = ('Ni pratar om hur motorer och flygplan förändrade krigen.',
 ['Vilken uppfinning tror du förändrade kriget mest: flygplanet eller stridsvagnen?', 'Varför tror du att blixtkriget fungerade så bra i början?',
  'Har du sett gamla försvarsanläggningar i Sverige eller Japan?', 'Hur tror du att det var att bo nära en försvarslinje under kriget?'])
fd(454, 'motorer-i-krig', 'Motorer i krig på land och i luften', '{陸|りく}と{空|そら}のエンジンの{戦争|せんそう}',
   'Lär dig förklara hur flygplan, stridsvagnar och lastbilar förändrade krigen under 1900-talet. Du kan också beskriva hur länder försökte skydda sig mot de nya vapnen.',
   '{飛行機|ひこうき}、{戦車|せんしゃ}、トラックが20{世紀|せいき}の{戦争|せんそう}をどう{変|か}えたかを{説明|せつめい}できるようになります。また、{国々|くにぐに}が{新|あたら}しい{兵器|へいき}からどのように{身|み}を{守|まも}ろうとしたかも{説明|せつめい}できます。',
   'C1', reading, conv, tags=['historia', 'krig', '1900-talet'])
