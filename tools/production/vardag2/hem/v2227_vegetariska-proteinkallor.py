import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Grillfest för alla', [
 'Markus ska ha grillfest på lördag och har bjudit tio vänner. Han skickar ett meddelande: ”Säg till om det finns något ni inte äter!”',
 'Svaren kommer snabbt. Saki är vegetarian, så hon äter inte kött eller fisk. Omar är vegan. Han äter ingenting som kommer från djur, inte heller ost eller ägg. Lisa äter allt.',
 '– Då gör jag en stor köttfri meny, tänker Markus. Det blir enklare om alla kan äta samma mat.',
 'I affären köper han halloumi att grilla och färdig falafel. Han köper också växtbaserade burgare av bönor, och tofu som han ska steka i bitar med grönsaker. På förpackningen till burgarna står det att de är veganska.',
 'På lördagen står Markus vid grillen. – Är halloumin vegansk? frågar Omar. – Nej, det är ost, säger Markus. Men den är vegetarisk. Du kan ta falafel och en burgare i stället.',
 'Alla äter mycket, och ingen saknar kött. – Det här var godare än jag trodde, säger Lisa. Nästa gång vill hon också laga en vegetarisk middag hemma.',
 ], [
  ch('q1', 'detail', 'Vad äter Saki inte?', ['Kött och fisk', 'Ost', 'Grönsaker', 'Bröd'],
     'Saki är vegetarian, så hon äter inte kött eller fisk.', 'サキはベジタリアンなので、{肉|にく}や{魚|さかな}を{食|た}べません。'),
  tf('q2', 'usage', 'Omar äter ost.', False,
     'Han äter ingenting som kommer från djur, inte heller ost eller ägg.', 'オマルはヴィーガンなので、チーズや{卵|たまご}も{食|た}べません。'),
  ch('q3', 'inference', 'Varför gör Markus en köttfri meny?', ['Så att alla kan äta samma mat', 'För att kött är dyrt', 'För att han inte kan grilla kött', 'För att affären inte har kött'],
     'Det blir enklare om alla kan äta samma mat.', 'みんなが{同|おな}じ{料理|りょうり}を{食|た}べられると{簡単|かんたん}だからです。'),
  ch('q4', 'usage', 'Varför kan Omar inte äta halloumi?', ['Det är ost.', 'Den är för salt.', 'Den är bränd.', 'Den är slut.'],
     'Nej, det är ost, säger Markus.', 'ハルーミはチーズなので、ヴィーガンのオマルは{食|た}べられません。'),
  tf('q5', 'detail', 'Lisa vill laga vegetarisk mat hemma.', True,
     'Nästa gång vill hon också laga en vegetarisk middag hemma.', 'リサは{今度|こんど}、{家|いえ}でもベジタリアンの{夕食|ゆうしょく}を{作|つく}りたいと{思|おも}っています。'),
 ])
conv = ('Du ska bjuda vänner på mat, och några äter inte kött.',
 ['Äter du kött, eller är du vegetarian?', 'Vilken vegetarisk mat tycker du bäst om?', 'Hur frågar du gästerna vad de inte äter?', 'Är det vanligt med vegetarisk mat i Japan?'])
v2(227, 'vegetariska-proteinkallor', 'Vegetariska proteinkällor', 'ベジタリアンのたんぱく{源|げん}',
   'Lär dig fråga vad gästerna äter, förklara skillnaden mellan vegetarisk och vegansk mat och välja mat utan kött.',
   'お{客|きゃく}さんが{何|なに}を{食|た}べるかを{尋|たず}ね、ベジタリアンとヴィーガンの{違|ちが}いを{説明|せつめい}し、{肉|にく}を{使|つか}わない{料理|りょうり}を{選|えら}べるようになります。',
   'B1', reading, conv, tags=['mat', 'vegetariskt', 'fest'])
