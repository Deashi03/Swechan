import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('I provhytten', [
 'Lena ska börja träna på gym och behöver nya kläder. En lördag går hon till en sportbutik med sin vän Maja. Lena plockar med sig två par träningsbyxor och en tröja och går till provhytterna.',
 'Hon drar för draperiet och provar de svarta byxorna först. De är för stora i midjan. – Kan du hämta dem en storlek mindre? frågar hon Maja genom draperiet.',
 'Maja kommer tillbaka med ett par i storlek S. De sitter bättre. Lena går ut ur provhytten och visar dem. – Framifrån ser de bra ut, säger Maja. Vänd dig om! Lena vänder sig om. – Bakifrån också, säger Maja.',
 'Sedan provar Lena tröjan. Den är för trång över axlarna, så hon tar den en storlek större. Den är röd, och Maja tycker att färgen är smickrande för henne. – Du ser pigg ut i den, säger hon.',
 'Lena står länge framför spegeln. Till sist har hon bestämt sig för de svarta byxorna och den röda tröjan. – Nu har jag ingen ursäkt längre, skrattar hon. På måndag börjar jag.',
 ], [
  ch('q1', 'detail', 'Vad plockar Lena med sig till provhytten?', ['Två par träningsbyxor och en tröja', 'En klänning och en jacka', 'Tre tröjor', 'Ett par skor'],
     'Lena plockar med sig två par träningsbyxor och en tröja och går till provhytterna.', 'レーナはトレーニングパンツ2{本|ほん}とシャツ1{枚|まい}を{持|も}って{試着室|しちゃくしつ}に{行|い}きます。'),
  ch('q2', 'inference', 'Varför vill Lena ha byxorna en storlek mindre?', ['De är för stora i midjan.', 'De är för korta.', 'Hon tycker inte om färgen.', 'De är för dyra.'],
     'De är för stora i midjan.', '{黒|くろ}いパンツはウエストが{大|おお}きすぎるからです。'),
  tf('q3', 'detail', 'Maja vill se hur byxorna ser ut bakifrån.', True,
     'Vänd dig om! Lena vänder sig om.', 'マヤは{後|うし}ろからも{見|み}たいので、レーナに{後|うし}ろを{向|む}いてと{言|い}います。'),
  ch('q4', 'usage', 'Vad menar Maja när hon säger att färgen är smickrande?', ['Lena ser bra ut i den.', 'Färgen är för stark.', 'Färgen är billig.', 'Lena ser trött ut i den.'],
     '– Du ser pigg ut i den, säger hon.', '「smickrande」は、その{色|いろ}がレーナをすてきに{見|み}せるという{意味|いみ}です。'),
  tf('q5', 'detail', 'Lena köper tröjan i den storlek som hon provade först.', False,
     'Den är för trång över axlarna, så hon tar den en storlek större.', '{最初|さいしょ}のシャツは{肩|かた}がきつかったので、ワンサイズ{大|おお}きいものにしました。'),
 ])
conv = ('Ni pratar om att prova och köpa kläder.',
 ['Provar du alltid kläder innan du köper dem?', 'Vem frågar du om råd när du köper kläder?', 'Vilken färg tycker du är smickrande för dig?', 'Har du svårt att bestämma dig när du handlar?'])
v3(231, 'prova-klader', 'Prova kläder', '{服|ふく}の{試着|しちゃく}',
   'Lär dig prova kläder i en butik, be om en annan storlek och säga vad du tycker om hur något sitter.',
   '{店|みせ}で{服|ふく}を{試着|しちゃく}し、{別|べつ}のサイズを{頼|たの}んだり、{着|き}たときの{感|かん}じについて{意見|いけん}を{言|い}ったりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'handla'])
