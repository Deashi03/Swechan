import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Exempel (etapp 6): en ren tiomodul. Orden hade inga okända ordformer längs vägen; bara texten skrivs om.
reading = ('Hur ett tal är byggt', [
 'I matematik är ett tal ett sätt att visa hur många något är. Talen 0, 1, 2, 3 och så vidare kallas naturliga tal. Man använder dem när man räknar saker, till exempel böcker i ett rum eller studenter i en grupp. De naturliga talen tar aldrig slut.',
 'Ett heltal är ett tal utan komma, till exempel 7, 0 eller 100. Även tal under noll, som −3, är heltal. Men 2,5 är inte ett heltal, eftersom det ligger mellan två och tre.',
 'Varje siffra i ett heltal har en egen plats. Titta på talet 4 352. Siffran 2 längst till höger visar ental. Siffran 5 visar tiotal, alltså grupper på tio. Siffran 3 visar hundratal, och siffran 4 visar tusental. Om en plats är tom skriver man en nolla, som i 408. Där finns inga tiotal.',
 'I språket finns det också två sorters tal. Ett grundtal svarar på frågan hur många: en, två, tre. Ett ordningstal svarar på frågan vilken i ordningen: första, andra, tredje. När vi säger att Anna kom på andra plats, använder vi alltså ett ordningstal.'],
 [ch('q1', 'detail', 'Vad visar siffran 5 i talet 4 352?', ['Tiotal', 'Ental', 'Hundratal', 'Tusental'],
     'Siffran 5 visar tiotal, alltså grupper på tio.', '5は{十|じゅう}の{位|くらい}、つまり10のまとまりを{表|あらわ}します。'),
  tf('q2', 'detail', 'Talet 2,5 är ett heltal.', False,
     'Men 2,5 är inte ett heltal, eftersom det ligger mellan två och tre.', '2,5は2と3の{間|あいだ}にあるので、{整数|せいすう}ではありません。'),
  ch('q3', 'usage', 'Vilket ord är ett ordningstal?', ['Tredje', 'Tre', 'Tusen', 'Noll'],
     'Ett ordningstal svarar på frågan vilken i ordningen: första, andra, tredje.', '{序数|じょすう}は「{何番目|なんばんめ}か」に{答|こた}えます。「tredje（3{番目|ばんめ}）」がそうです。'),
  tf('q4', 'inference', 'I talet 408 finns det inga tiotal.', True,
     'Om en plats är tom skriver man en nolla, som i 408. Där finns inga tiotal.', '408の{十|じゅう}の{位|くらい}は0なので、{十|じゅう}のまとまりはありません。'),
  ch('q5', 'detail', 'När använder man naturliga tal, enligt texten?', ['När man räknar saker', 'När man mäter tid', 'När man skriver datum', 'När man delar mat'],
     'Man använder dem när man räknar saker, till exempel böcker i ett rum eller studenter i en grupp.', 'ものを{数|かぞ}えるときに{使|つか}います。')])
conv = ('Ni pratar om tal i vardagen och i matematik.',
 ['Vilka ordningstal använder du när du säger ett datum?', 'Hur många tusental, hundratal, tiotal och ental finns det i ditt födelseår?',
  'Vilka tal skriver man på ett annat sätt på japanska än på svenska?', 'Är noll ett naturligt tal, tycker du? Varför?'])
gk(5, 'heltal-och-naturliga-tal', 'Heltal och naturliga tal', '{整数|せいすう}と{自然数|しぜんすう}',
   'Lär dig beskriva hur ett tal är byggt och vad varje siffra betyder på sin plats, och skilja mellan tal som visar hur många och tal som visar ordningen.',
   '{数|かず}がどのようにできているか、それぞれの{位置|いち}の{数字|すうじ}が{何|なに}を{表|あらわ}すかを{説明|せつめい}し、「いくつ」を{表|あらわ}す{数|かず}と{順番|じゅんばん}を{表|あらわ}す{数|かず}を{区別|くべつ}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'tal'])
