import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Picknick i parken', [
 'På söndag ska Anna och hennes vän Emma ha picknick i parken. Anna gör maten hemma på morgonen. Emma tål inte laktos, så Anna måste tänka på vad hon köper.',
 'Först kokar hon ägg. Emma tycker om löskokta ägg, men till en picknick är hårdkokta bättre. Äggen kommer från frigående höns, som inte sitter i en bur hela livet. De kostar lite mer, men Anna tycker att det är viktigt.',
 'Sedan bakar hon små bullar. Receptet säger smör och mjölk, men Anna tar margarin och havredryck i stället. Hon tar fram måtten och mäter noga. – Det blir säkert lika gott, tänker hon.',
 'Till kaffet köper hon laktosfri mjölk. Den smakar nästan som vanlig mjölk, men den har ingen laktos.',
 'Hon lägger allt i kylväskan, så att maten håller sig kall i solen. Sedan cyklar hon till parken.',
 '– Vad snällt att du har tänkt på mig, säger Emma när hon har ätit tre bullar. Jag brukar inte kunna äta bullar när andra har bakat.',
 ], [
  ch('q1', 'detail', 'Vad tål Emma inte?', ['Laktos', 'Ägg', 'Kaffe', 'Havre'],
     'Emma tål inte laktos, så Anna måste tänka på vad hon köper.', 'エマは{乳糖|にゅうとう}が{体|からだ}に{合|あ}いません。'),
  tf('q2', 'detail', 'Äggen kommer från höns som bor i en bur.', False,
     'Äggen kommer från frigående höns, som inte sitter i en bur hela livet.', '{卵|たまご}は{放|はな}し{飼|が}いの{鶏|にわとり}のもので、かごの{中|なか}にずっといるわけではありません。'),
  ch('q3', 'usage', 'Vad använder Anna i stället för smör och mjölk?', ['Margarin och havredryck', 'Grädde och ost', 'Olja och vatten', 'Laktosfri grädde'],
     'Receptet säger smör och mjölk, men Anna tar margarin och havredryck i stället.', 'アンナはバターと{牛乳|ぎゅうにゅう}の{代|か}わりに、マーガリンとオーツミルクを{使|つか}います。'),
  ch('q4', 'detail', 'Varför lägger Anna maten i kylväskan?', ['Så att den håller sig kall', 'Så att den blir varm', 'För att den är tung', 'För att Emma vill det'],
     'Hon lägger allt i kylväskan, så att maten håller sig kall i solen.', '{日差|ひざ}しの{中|なか}でも{食|た}べ{物|もの}が{冷|つめ}たいままになるように、クーラーバッグに{入|い}れます。'),
  tf('q5', 'inference', 'Emma kan sällan äta bullar som andra har bakat.', True,
     'Jag brukar inte kunna äta bullar när andra har bakat.', 'ほかの{人|ひと}が{焼|や}いたパンには{牛乳|ぎゅうにゅう}が{入|はい}っていることが{多|おお}いので、エマはふだん{食|た}べられません。'),
 ])
conv = ('Ni ska äta tillsammans, och någon tål inte all mat.',
 ['Finns det någon mat som du inte tål?', 'Dricker du mjölk eller havredryck?', 'Vill du helst ha löskokta eller hårdkokta ägg?', 'Vad tar du med dig på en picknick?'])
v2(233, 'agg-mjolk-och-laktosfritt', 'Ägg, mjölk och laktosfritt', '{卵|たまご}・{牛乳|ぎゅうにゅう}・{乳糖|にゅうとう}なし',
   'Lär dig fråga och berätta vad du tål att äta, välja varor utan laktos och prata om ägg och mjölk när du lagar mat.',
   '{何|なに}が{食|た}べられるかを{尋|たず}ねたり{伝|つた}えたりし、{乳糖|にゅうとう}を{含|ふく}まない{商品|しょうひん}を{選|えら}び、{卵|たまご}や{牛乳|ぎゅうにゅう}を{使|つか}った{料理|りょうり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'allergi', 'picknick'])
