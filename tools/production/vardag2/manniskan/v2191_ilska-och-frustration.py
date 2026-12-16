import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.reta-sig-på.1', explanation={'sv': 'Att reta sig på något betyder att man blir lite arg av det, ofta av små saker som händer om och om igen. Man kan reta sig på ett ljud, på hur någon äter eller på att grannen aldrig hälsar. Uttrycket är vardagligt och mycket vanligt. Man säger reta sig på och sedan det som irriterar.',
 'ja': '「reta sig på」は、{何|なに}かにいらいらすることで、くり{返|かえ}し{起|お}こる{小|ちい}さなことについてよく{使|つか}います。{音|おと}・{人|ひと}の{食|た}べ{方|かた}・{隣人|りんじん}があいさつしないことなどにいらいらします。くだけた、とてもよく{使|つか}う{表現|ひょうげん}です。「reta sig på」のあとにいらいらさせるものを{続|つづ}けます。'})

reading = ('En dålig kväll', [
 'Erik har arbetat vid datorn hela dagen. Plötsligt slutar datorn att fungera, och allt arbete är borta. Erik känner stor frustration. Han är så frustrerad att han vill kasta datorn i väggen.',
 'Aiko kommer hem och frågar varför han är så arg. – Jag är förbannad! säger Erik. Den här datorn irriterar mig varje dag. Erik brukar reta sig på små saker när han är trött.',
 'Sedan säger Aiko något om disken, och Erik tappar humöret. Han börjar höja rösten och är nära att gå i taket. De börjar gräla. Aiko blir kränkt och går in i sovrummet. Hon stänger dörren hårt.',
 'Erik sitter kvar i köket och känner ilska. Han vill helst vara sur resten av kvällen. Men han vet att det inte hjälper, och att en del av skulden är hans.',
 'Han andas lugnt och räknar till tio, som hans mamma alltid sa. Efter en stund går Erik till sovrummet och säger förlåt. – Det var inte ditt fel, säger han. Det var datorn och jag.'],
 [ch('q1', 'detail', 'Varför känner Erik frustration?', ['Datorn slutar fungera och arbetet är borta', 'Aiko är sen', 'Han har ont i huvudet', 'Han har tappat sina nycklar'],
     'Plötsligt slutar datorn att fungera, och allt arbete är borta.', 'パソコンが{急|きゅう}に{動|うご}かなくなり、{仕事|しごと}が{全部|ぜんぶ}{消|き}えてしまったからです。'),
  tf('q2', 'usage', 'När Erik retar sig på något blir han lite arg av det.', True,
     'Erik brukar reta sig på små saker när han är trött.', '「reta sig på」は、{小|ちい}さなことにいらいらするという{意味|いみ}です。'),
  ch('q3', 'detail', 'Vad gör Aiko när hon blir kränkt?', ['Hon går in i sovrummet och stänger dörren hårt', 'Hon går ut', 'Hon ringer sin mamma', 'Hon börjar skratta'],
     'Aiko blir kränkt och går in i sovrummet.', 'アイコは{傷|きず}ついて{寝室|しんしつ}に{入|はい}り、ドアを{強|つよ}く{閉|し}めます。'),
  tf('q4', 'inference', 'Erik tycker att bråket bara var Aikos fel.', False,
     'Men han vet att det inte hjälper, och att en del av skulden är hans.', 'エリックは、けんかの{責任|せきにん}の{一部|いちぶ}は{自分|じぶん}にあるとわかっています。'),
  ch('q5', 'detail', 'Vad gör Erik innan han går till sovrummet?', ['Han andas lugnt och räknar till tio', 'Han lagar datorn', 'Han diskar', 'Han ringer sin mamma'],
     'Han andas lugnt och räknar till tio, som hans mamma alltid sa.', 'お{母|かあ}さんがいつも{言|い}っていたように、{落|お}ち{着|つ}いて{息|いき}をして10まで{数|かぞ}えます。'),
 ])
conv = ('Ni pratar om ilska och om vad man gör när man blir arg.',
 ['Vad brukar du reta dig på?', 'Vad gör du när du känner frustration?',
  'Har du någon gång tappat humöret? Vad hände?', 'Visar man ilska på olika sätt i Sverige och i Japan?'])
v2(191, 'arg-och-frustrerad', 'Ilska och frustration', '{怒|いか}りといら{立|だ}ち',
   'Lär dig berätta hur arg du är, från lite irriterad till mycket arg, och prata om hur man blir sams igen efter ett gräl.',
   '{少|すこ}しいらいらしている{状態|じょうたい}からひどく{怒|おこ}っている{状態|じょうたい}まで、どのくらい{怒|おこ}っているかを{伝|つた}え、けんかのあとどう{仲直|なかなお}りするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['känslor', 'konflikt', 'relationer'])
