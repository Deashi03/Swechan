import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.fallfrukt.1', examples=[{'sv': 'Vi plockade upp fallfrukten under träden och gjorde saft av den.', 'ja': '{木|き}の{下|した}に{落|お}ちた{果物|くだもの}を{拾|ひろ}って、ジュースを{作|つく}りました。'}])
fix('s.frost.1', explanation={
    'sv': 'Frost betyder att det är så kallt att vatten fryser, alltså under noll grader vid marken. På svenska säger man att det blir frost i natt, eller att frosten kommer i september. Frost handlar alltså om kylan, men man säger också frost om det tunna vita lagret av is som man kan se på gräset efter en kall natt.',
    'ja': '「frost」は、{水|みず}が{凍|こお}るほど{寒|さむ}いこと、つまり{地面|じめん}の{近|ちか}くで{零度|れいど}を{下回|したまわ}ることを{表|あらわ}します。「Det blir frost i natt（{今夜|こんや}は{冷|ひ}え{込|こ}んで{霜|しも}が{降|お}りる）」「Frosten kommer i september（{九月|くがつ}に{霜|しも}の{季節|きせつ}が{来|く}る）」のように{言|い}います。「frost」は{主|おも}に{寒|さむ}さのことですが、{寒|さむ}い{夜|よる}のあとに{草|くさ}の{上|うえ}に{見|み}える{薄|うす}く{白|しろ}い{氷|こおり}の{層|そう}、つまり{霜|しも}のことも「frost」と{言|い}います。'})
reading = ('När allt blir moget samtidigt', [
 'I slutet av augusti är det skördetid i Johans trädgård. Nästan allt blir moget på samma gång: bönor, morötter, äpplen och plommon. Johan skördar varje dag, men det blir ändå mer än familjen kan äta.',
 'Äpplena plockar han försiktigt, ett och ett. Fallfrukten som ligger på marken tar han hand om först, eftersom den inte håller sig så länge. Några av plommonen är fortfarande omogna, så dem låter han hänga kvar.',
 'I september tar Johan och barnen upp potatis i potatislandet. De vill bli klara innan den första frosten kommer. Det blir en bra skörd i år. Potatisen och de andra rotfrukterna förvarar de i en gammal jordkällare. Där är det svalt och mörkt hela vintern.',
 'Johans fru Maria tar hand om resten. Hon fryser in bönor, syltar plommon och kokar saft på äpplena. Morfar visar barnen hur man konserverar gurkor, precis som man gjorde förr.',
 'I oktober har byn en skördefest. Alla tar med något från sina trädgårdar, och man äter tillsammans. – Det bästa med att odla är att dela med sig, säger Johan.'],
 [ch('q1', 'detail', 'När är det skördetid i Johans trädgård?', ['I slutet av augusti', 'I maj', 'I december', 'I mars'],
     'I slutet av augusti är det skördetid i Johans trädgård.', '8{月|がつ}の{終|お}わりが{収穫期|しゅうかくき}です。'),
  ch('q2', 'inference', 'Varför tar Johan hand om fallfrukten först?', ['Den håller sig inte så länge', 'Den är godast', 'Barnen vill ha den', 'Den är omogen'],
     'Fallfrukten som ligger på marken tar han hand om först, eftersom den inte håller sig så länge.', '{落|お}ちた{果物|くだもの}は{長|なが}くもたないからです。'),
  ch('q3', 'usage', 'Var förvarar familjen potatisen?', ['I en jordkällare', 'I frysen', 'I potatislandet', 'Hos grannen'],
     'Potatisen och de andra rotfrukterna förvarar de i en gammal jordkällare.', 'じゃがいもなどの{根菜|こんさい}は、{古|ふる}い{土|つち}の{貯蔵庫|ちょぞうこ}に{保存|ほぞん}しています。'),
  tf('q4', 'detail', 'Johan plockar de omogna plommonen.', False,
     'Några av plommonen är fortfarande omogna, så dem låter han hänga kvar.', '{熟|じゅく}していないプラムは{木|き}に{残|のこ}しておきます。'),
  tf('q5', 'inference', 'På skördefesten delar man mat med varandra.', True,
     'Alla tar med något från sina trädgårdar, och man äter tillsammans.', 'みんなが{庭|にわ}でとれたものを{持|も}ち{寄|よ}って、いっしょに{食|た}べます。')])
conv = ('Ni pratar om att skörda och om att ta vara på mat.',
 ['Har du plockat bär, frukt eller svamp någon gång? Vad gjorde du med det?', 'Hur förvarar du mat hemma så att den håller sig länge?',
  'Finns det någon skördefest eller liknande tradition i ditt hemland?', 'Vad tycker du om att frysa in, sylta eller konservera mat själv?'])
vd(92, 'hostens-skord', 'Höstens skörd', '{秋|あき}の{収穫|しゅうかく}',
   'Du lär dig prata om när och hur man skördar, och om olika sätt att ta vara på och förvara det man har odlat.',
   'いつ、どのように{収穫|しゅうかく}するか、そして{育|そだ}てたものを{生|い}かして{保存|ほぞん}するいろいろな{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['växter', 'natur', 'trädgård'])
