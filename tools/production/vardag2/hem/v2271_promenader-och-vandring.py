import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Från promenad till vandring', [
 'Johan och Elin bor i Umeå. Varje kväll efter middagen brukar de ta en promenad med hunden. På lördagar strosar de ofta runt i stan och tittar i affärer.',
 'Nära deras hus finns ett motionsspår i skogen. Det har lampor, så man kan använda det även när det är mörkt på vintern. Där springer Johan tre gånger i veckan, och Elins mamma går stavgång där varje morgon.',
 'I sommar vill de göra något större: en vandring i fjällen. De ska vandra en del av Kungsleden, en lång vandringsled som är markerad med röd färg på stenar.',
 'De delar in vandringen i fem etapper, en etapp om dagen. Varje dag går de ungefär femton kilometer, och på kvällen sover de i en stuga.',
 'Terrängen är ibland svår, med stora stenar och branta backar. – Det här är något annat än motionsspåret, säger Johan efter första dagen. Men utsikten är värd det.',
 ], [
  ch('q1', 'detail', 'Vad gör Johan och Elin varje kväll efter middagen?', ['De tar en promenad med hunden', 'De springer i motionsspåret', 'De strosar i stan', 'De går stavgång'],
     'Varje kväll efter middagen brukar de ta en promenad med hunden.', '{毎晩|まいばん}{夕食|ゆうしょく}のあと、{犬|いぬ}と{散歩|さんぽ}をします。'),
  ch('q2', 'usage', 'Vad gör man när man strosar?', ['Går långsamt och tittar', 'Springer fort', 'Går med två stavar', 'Går i fjällen i flera dagar'],
     'På lördagar strosar de ofta runt i stan och tittar i affärer.', '「strosa」は、{急|いそ}がずにぶらぶら{歩|ある}いて、いろいろなものを{見|み}ることです。'),
  tf('q3', 'detail', 'Man kan använda motionsspåret också på vinterkvällar.', True,
     'Det har lampor, så man kan använda det även när det är mörkt på vintern.', '{照明|しょうめい}があるので、{冬|ふゆ}の{暗|くら}い{時間|じかん}でも{使|つか}えます。'),
  ch('q4', 'detail', 'Hur ser man var Kungsleden går?', ['Den är markerad med röd färg på stenar', 'Det finns lampor längs leden', 'Det står skyltar i varje stuga', 'Man måste använda mobilen'],
     'De ska vandra en del av Kungsleden, en lång vandringsled som är markerad med röd färg på stenar.', 'クングスレーデンは、{石|いし}に{赤|あか}い{色|いろ}で{印|しるし}がつけられています。'),
  tf('q5', 'inference', 'Johan tycker att det är lika lätt att gå i fjällen som i motionsspåret.', False,
     '– Det här är något annat än motionsspåret, säger Johan efter första dagen.', '{山|やま}の{道|みち}は{石|いし}や{急|きゅう}な{坂|さか}が{多|おお}く、ジョギングコースとはまったくちがうと{感|かん}じています。'),
 ])
conv = ('Ni pratar om att gå: promenader i stan och vandring i naturen.',
 ['Hur ofta tar du en promenad?', 'Har du varit på en lång vandring? Hur var terrängen?', 'Finns det motionsspår i Japan?', 'Vad tar du med dig på en vandring?'])
v2(271, 'promenad-och-vandring', 'Promenader och vandring', '{散歩|さんぽ}とハイキング',
   'Lär dig prata om att gå, från en kort promenad i staden till en lång vandring i naturen som tar flera dagar.',
   '{街|まち}での{短|みじか}い{散歩|さんぽ}から、{何日|なんにち}もかかる{自然|しぜん}の{中|なか}の{長|なが}いハイキングまで、{歩|ある}くことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['resor', 'promenad', 'natur'])
