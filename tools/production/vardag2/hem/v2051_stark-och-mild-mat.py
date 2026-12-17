import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.eftersmak.1', examples=[{'sv': 'Kaffet har en kraftig eftersmak.', 'ja': 'そのコーヒーは{後味|あとあじ}が{強|つよ}く{残|のこ}ります。'}])

reading = ('Middag med curry', [
 'Johan har bjudit Kenji och Sara på middag. Han har lagat en gryta med kyckling och curry, och han har köpt färsk chili på torget.',
 'Kenji tar en stor sked. Efter några sekunder börjar det svida i munnen. – Den är väldigt kryddstark! säger han och dricker vatten. Men vattnet hjälper inte.',
 '– Ta lite mjölk i stället, säger Sara. Mjölk släcker bättre än vatten. Kenji dricker ett glas och känner sig bättre.',
 'Sara tycker om grytan. – Den är kryddig och mustig, säger hon. Och chilin ger den en pikant eftersmak.',
 'Johan har också gjort en mild sås utan chili. Kenji tar mycket av den. Då blir maten lagom stark för honom.',
 'Till kaffet äter de en ost med kraftig smak. – Nästa gång lagar jag den med mindre chili, lovar Johan. – Nej, gör den precis likadan, säger Sara och skrattar.',
 ], [
  ch('q1', 'detail', 'Vad händer när Kenji tar en stor sked?', ['Det börjar svida i munnen.', 'Han tycker att maten är mild.', 'Han blir mätt.', 'Han vill ha mer chili.'],
     'Efter några sekunder börjar det svida i munnen.', '{数秒|すうびょう}すると{口|くち}の{中|なか}がひりひりし{始|はじ}めます。'),
  tf('q2', 'detail', 'Vatten hjälper bäst när maten är stark.', False,
     'Mjölk släcker bättre än vatten.', '{牛乳|ぎゅうにゅう}のほうが{水|みず}よりも{辛|から}さをおさえます。'),
  ch('q3', 'usage', 'Sara säger att grytan är mustig. Vad menar hon?', ['Den har kraftig och djup smak.', 'Den är kall.', 'Den har ingen smak.', 'Den är söt.'],
     '– Den är kryddig och mustig, säger hon.', '「mustig」は、{味|あじ}がしっかりして{深|ふか}く、おなかがいっぱいになるという{意味|いみ}です。'),
  ch('q4', 'detail', 'Varför tar Kenji mycket av den andra såsen?', ['Den är mild.', 'Den är stark.', 'Den är söt.', 'Den är varm.'],
     'Johan har också gjort en mild sås utan chili.', '{唐辛子|とうがらし}の{入|はい}っていないソースは{辛|から}くないので、ケンジはたくさん{取|と}ります。'),
  tf('q5', 'inference', 'Sara vill att Johan lagar grytan lika stark nästa gång.', True,
     '– Nej, gör den precis likadan, säger Sara och skrattar.', 'サラは、{次|つぎ}もまったく{同|おな}じように{作|つく}ってほしいと{言|い}っています。'),
 ])
conv = ('Ni pratar om stark och mild mat och vad man gör när det bränner i munnen.',
 ['Tycker du om stark mat? Vilken?', 'Vad gör du när maten är för stark?', 'Är svensk mat mild eller kryddig, tycker du?', 'Vilken mat från Japan har en kraftig smak?'])
v2(51, 'stark-och-mild-mat', 'Stark och mild mat', '{辛|から}い{料理|りょうり}とマイルドな{料理|りょうり}',
   'Lär dig säga hur stark eller mild maten är, vad som händer i munnen när den bränner och hur man beskriver en smak som stannar kvar.',
   '{料理|りょうり}がどのくらい{辛|から}いかマイルドか、{辛|から}いときに{口|くち}の{中|なか}がどうなるか、{後|あと}に{残|のこ}る{味|あじ}をどう{表|あらわ}すかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'smaker'])
