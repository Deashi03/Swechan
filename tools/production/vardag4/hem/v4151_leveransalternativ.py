import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Hur ska paketet komma?', [
 'Erik har köpt en ny soffa och några lampor på nätet. Nu ska han välja leverans. Det finns fyra leveransalternativ.',
 'Standardleverans är gratis, och leveranstiden är tre till fem arbetsdagar. Med expressleverans kommer lamporna redan i morgon, men det kostar 99 kronor.',
 'Han kan också hämta i butik. Men soffan är en beställningsvara, och butiken ligger långt bort. Därför väljer han hemleverans för soffan.',
 'Han väljer kvällsleverans, eftersom han jobbar på dagen. Han får välja ett tidsfönster mellan 17 och 21. En budfirma ska leverera soffan.',
 'När soffan kommer måste Erik kvittera den. Han skriver sitt namn på en liten skärm.',
 'Lamporna kommer med standardleverans. När Erik kommer hem står paketet utanför dörren.'],
 [ch('q1', 'detail', 'Hur många leveransalternativ finns det?', ['Fyra', 'Två', 'Tre', 'Fem'],
     'Det finns fyra leveransalternativ.', '{配送方法|はいそうほうほう}は4つあります。'),
  ch('q2', 'usage', 'Vad är det bästa med expressleverans?', ['Varan kommer snabbt.', 'Den är gratis.', 'Man hämtar varan själv.', 'Varan kommer alltid på kvällen.'],
     'Med expressleverans kommer lamporna redan i morgon, men det kostar 99 kronor.', '{速達配送|そくたつはいそう}なら{明日|あした}にはもう{届|とど}きますが、99クローナかかります。'),
  tf('q3', 'detail', 'Erik hämtar soffan i butik.', False,
     'Därför väljer han hemleverans för soffan.', 'ソファは{取|と}り{寄|よ}せ{品|ひん}で{店|みせ}も{遠|とお}いので、エリックは{自宅配送|じたくはいそう}を{選|えら}びます。'),
  ch('q4', 'detail', 'Varför väljer han kvällsleverans?', ['Han jobbar på dagen', 'Det är billigast', 'Budfirman vill det', 'Aiko är hemma då'],
     'Han väljer kvällsleverans, eftersom han jobbar på dagen.', 'エリックは{昼間|ひるま}{働|はたら}いているので、{夜間配達|やかんはいたつ}を{選|えら}びます。'),
  tf('q5', 'inference', 'Erik behövde inte kvittera lamporna.', True,
     'När Erik kommer hem står paketet utanför dörren.', '{電灯|でんとう}の{荷物|にもつ}は{玄関先|げんかんさき}に{置|お}いてあったので、サインする{必要|ひつよう}はありませんでした。')])
conv = ('Ni pratar om leveransalternativ: hur ni vill få era paket, hur lång leveranstid ni accepterar och hur det fungerar i Japan.',
 ['Väljer du oftast hemleverans eller hämtar du själv?', 'Betalar du extra för expressleverans ibland?', 'Hur många arbetsdagar kan du vänta på ett paket?', 'Hur fungerar leveranser i Japan, till exempel med tidsfönster?'])
v4(151, 'leveransalternativ', 'Leveransalternativ', '{配送|はいそう}{方法|ほうほう}',
   'Lär dig jämföra olika sätt att få en vara levererad och välja det som passar dig bäst.',
   '{商品|しょうひん}の{届|とど}け{方|かた}をいろいろ{比|くら}べて、{自分|じぶん}にいちばん{合|あ}うものを{選|えら}べるようになります。',
   'B1', reading, conv, tags=['handel', 'internet', 'post'])
