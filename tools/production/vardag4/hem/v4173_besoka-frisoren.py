import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Hos frisören', [
 'Leos lugg går ner i ögonen. ”Leo måste klippa sig”, säger Aiko. På lördag har frisörsalongen på hörnet drop-in.',
 'Leo sätter sig i frisörstolen, och frisören Sara sätter en skyddskappa runt honom. ”Har du några önskemål?” frågar hon.',
 '”Kort, men inte för kort”, säger Leo. Klippningen tar en kvart. Leo snurrar i stolen hela tiden.',
 'Efter Leo är det Aikos tur. Hon vill bara toppa håret, men det är så tjockt att Sara vill tunna ur det också. Klippning med hårtvätt kostar mer än utan.',
 'Mia vill färga håret, men det tar för lång tid i dag. Farfar kommer in och vill att Sara ska trimma hans skägg.',
 'Farmor berättar om en gång förr när hon klippte sig mycket kort. ”Jag var så missnöjd att jag grät”, skrattar hon.'],
 [ch('q1', 'detail', 'Varför måste Leo klippa sig?', ['Luggen går ner i ögonen.', 'Han ska på fest.', 'Han har tovigt hår.', 'Han vill ha kortare hår än Aiko.'],
     'Leos lugg går ner i ögonen.', 'レオの{前髪|まえがみ}が{伸|の}びて{目|め}にかかっているからです。'),
  ch('q2', 'detail', 'Vad sätter frisören runt Leo?', ['En skyddskappa', 'En handduk', 'En hårsnodd', 'En mössa'],
     'Leo sätter sig i frisörstolen, och frisören Sara sätter en skyddskappa runt honom.', '{美容師|びようし}のサラは、{髪|かみ}が{服|ふく}につかないようにレオにケープをかけます。'),
  tf('q3', 'usage', 'När Aiko vill toppa håret, vill hon att det ska bli mycket kortare.', False,
     'Hon vill bara toppa håret, men det är så tjockt att Sara vill tunna ur det också.', '「toppa」は{毛先|けさき}を{少|すこ}しだけ{切|き}りそろえることなので、{長|なが}さはほとんど{変|か}わりません。'),
  ch('q4', 'detail', 'Vad vill farfar?', ['Att Sara trimmar skägget', 'Att Sara färgar håret', 'En klippning', 'En hårtvätt'],
     'Farfar kommer in och vill att Sara ska trimma hans skägg.', 'おじいさんは、サラにひげを{整|ととの}えてほしいと{思|おも}っています。'),
  tf('q5', 'inference', 'Farmor var en gång mycket ledsen över en frisyr.', True,
     '”Jag var så missnöjd att jag grät”, skrattar hon.', 'おばあさんは{昔|むかし}、{髪|かみ}をとても{短|みじか}く{切|き}ったとき、{泣|な}くほど{不満|ふまん}だったそうです。')])
conv = ('Ni pratar om att gå till frisören: hur ofta, vad ni brukar be om, och skillnader mellan frisörer i Sverige och Japan.',
 ['Hur ofta klipper du dig?', 'Vad säger du till frisören?', 'Har du varit missnöjd med en klippning?', 'Hur skiljer sig frisörer i Japan och Sverige?'])
v4(173, 'besoka-frisoren', 'Besöka frisören', '{美容院|びよういん}に{行|い}く',
   'Lär dig säga vad du vill hos frisören, till exempel hur mycket som ska klippas bort och om håret ska tvättas.',
   'どのくらい{切|き}るか、シャンプーをするかなど、{美容院|びよういん}で{自分|じぶん}の{希望|きぼう}を{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['skönhet'])
