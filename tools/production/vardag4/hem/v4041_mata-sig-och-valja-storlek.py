import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Kläder från nätet', [
 'Nils och Lena ska köpa kläder på nätet till hela familjen. Förra gången blev det fel: Nils jeans var för korta och obekväma, och han fick skicka tillbaka dem. Den här gången vill de göra rätt från början.',
 'Lena hittar en storlekstabell på sidan. Där står det vilka mått man behöver för varje storlek. Hon tar fram ett måttband. – Kom hit, säger hon till Nils. Jag ska mäta dig.',
 'Först mäter hon hans midjemått och sedan hans innerbenslängd, från grenen ner till foten. Nils har långa ben, så han behöver en längre modell. Sedan mäter Nils henne. Han skriver upp hennes bröstmått och höftmått på en lapp.',
 'Tabellen för damstorlek är inte samma som tabellen för herrstorlek, så de läser noga. Till dottern Ida behöver de en barnstorlek. Barnkläder har ofta storlekar efter hur lång barnet är i centimeter, så de mäter henne mot dörren.',
 'Dagen efter letar Lena efter lappen med alla mått. Den är borttappad! Till sist hittar Ida den under soffan. – Bra, nu kan vi beställa, skrattar Lena.'],
 [ch('q1', 'detail', 'Vad var fel med Nils jeans förra gången?', ['De var för korta och obekväma.', 'De var för långa.', 'De hade fel färg.', 'De kom aldrig fram.'],
     'Förra gången blev det fel: Nils jeans var för korta och obekväma, och han fick skicka tillbaka dem.', 'ジーンズが{短|みじか}すぎて、はき{心地|ごこち}も{悪|わる}かったのです。'),
  ch('q2', 'usage', 'Vad visar en storlekstabell?', ['Vilken storlek man ska välja efter sina mått', 'Vad kläderna kostar', 'Vilka färger som finns', 'När kläderna kommer'],
     'Där står det vilka mått man behöver för varje storlek.', 'サイズ{表|ひょう}は、{体|からだ}の{寸法|すんぽう}に{合|あ}わせてどのサイズを{選|えら}べばいいかを{示|しめ}します。'),
  tf('q3', 'inference', 'Nils behöver byxor med lång innerbenslängd.', True,
     'Nils har långa ben, så han behöver en längre modell.', '{脚|あし}が{長|なが}いので、{股下|またした}の{長|なが}いモデルが{必要|ひつよう}です。'),
  ch('q4', 'detail', 'Hur tar de reda på Idas storlek?', ['De mäter hur lång hon är.', 'De mäter hennes midja.', 'De frågar i affären.', 'De tittar på hennes gamla kläder.'],
     'Barnkläder har ofta storlekar efter hur lång barnet är i centimeter, så de mäter henne mot dörren.', '{子|こ}ども{服|ふく}のサイズは{身長|しんちょう}で{決|き}まることが{多|おお}いので、{身長|しんちょう}を{測|はか}ります。'),
  tf('q5', 'detail', 'Lappen med måtten kommer aldrig tillbaka.', False,
     'Till sist hittar Ida den under soffan.', 'なくしたメモは、イーダがソファの{下|した}で{見|み}つけました。')])
conv = ('Ni pratar om att köpa kläder i rätt storlek.',
 ['Köper du kläder på nätet eller i affären? Varför?', 'Vet du dina egna mått?',
  'Har du köpt kläder som var obekväma? Vad gjorde du då?', 'Är storlekarna olika i Japan och i Sverige?'])
v4(41, 'mata-sig-och-valja-storlek', 'Mäta sig och välja storlek', '{体|からだ}を{測|はか}ってサイズを{選|えら}ぶ',
   'Lär dig ta dina mått, läsa en storlekstabell och välja rätt storlek när du köper kläder.',
   '{自分|じぶん}の{寸法|すんぽう}を{測|はか}り、サイズ{表|ひょう}を{読|よ}んで、{服|ふく}を{買|か}うときに{正|ただ}しいサイズを{選|えら}べるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'storlek'])
