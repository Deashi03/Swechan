import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('På väg norrut', [
 'Aiko, Erik och barnen ska köra till en stuga i norra Sverige. De har två bilar med sig: Erik kör den gamla bilen, och Aiko kör deras nya elbil.',
 'Efter två timmar stannar Erik på en bensinstation. Han ställer sig vid en pump och öppnar tanklocket. Bilen går på diesel, inte bensin. Han tankar fullt och fyller på spolarvätska. Sedan köper han kaffe på macken.',
 'Aiko kör till en snabbladdare. Hon tar fram laddkabeln och kopplar in bilen. Det tar fyrtio minuter.',
 '– Elbilens räckvidd är kortare på vintern, säger hon. Det är kallt nu.',
 'Vid stugan finns en laddstolpe. Där kan Aiko ladda bilen över natten.',
 ], [
  ch('q1', 'detail', 'Vad går Eriks bil på?', ['Diesel', 'Bensin', 'El', 'Gas'],
     'Bilen går på diesel, inte bensin.', 'エリックの{車|くるま}はディーゼルで{走|はし}ります。'),
  ch('q2', 'usage', 'Vad gör Erik vid pumpen?', ['Tankar fullt och fyller på spolarvätska', 'Laddar bilen', 'Köper en ny bil', 'Byter en lampa'],
     'Han tankar fullt och fyller på spolarvätska.', '{満|まん}タンにしてウォッシャー{液|えき}を{補充|ほじゅう}します。'),
  ch('q3', 'detail', 'Hur lång tid tar det att ladda vid snabbladdaren?', ['Fyrtio minuter', 'Två timmar', 'Tio minuter', 'En hel natt'],
     'Det tar fyrtio minuter.', '{急速充電|きゅうそくじゅうでん}には40{分|ぷん}かかります。'),
  tf('q4', 'detail', 'Räckvidden är längre på vintern.', False,
     'Elbilens räckvidd är kortare på vintern.', '{電気自動車|でんきじどうしゃ}の{航続距離|こうぞくきょり}は{冬|ふゆ}には{短|みじか}くなります。'),
  tf('q5', 'inference', 'Aiko behöver inte åka till en snabbladdare på morgonen.', True,
     'Där kan Aiko ladda bilen över natten.', '{小屋|こや}の{充電|じゅうでん}スタンドで{一晩中|ひとばんじゅう}{充電|じゅうでん}できるので、{朝|あさ}に{急速充電器|きゅうそくじゅうでんき}へ{行|い}く{必要|ひつよう}はありません。'),
 ])
conv = ('Ni pratar om bensin, diesel och elbilar.',
 ['Är elbilar vanliga i Japan?', 'Hur ofta tankar eller laddar du, om du har bil?', 'Skulle du vilja ha en elbil? Varför?', 'Vad köper man på en bensinstation i Japan?'])
v2(14, 'tanka-bilen-och-ladda-elbilen', 'Tanka bilen och ladda elbilen', '{車|くるま}の{給油|きゅうゆ}と{電気自動車|でんきじどうしゃ}の{充電|じゅうでん}',
   'Lär dig tanka en bil med bensin eller diesel och ladda en elbil, och prata om hur långt bilen kommer innan den behöver mer.',
   'ガソリンや{軽油|けいゆ}で{車|くるま}に{給油|きゅうゆ}したり、{電気自動車|でんきじどうしゃ}を{充電|じゅうでん}したりする{言葉|ことば}と、{次|つぎ}の{給油|きゅうゆ}や{充電|じゅうでん}までどのくらい{走|はし}れるかを{話|はな}す{言葉|ことば}を{学|まな}びます。',
   'A2', reading, conv, tags=['resor', 'bil'], factSources=[{'text': 'En elbil kommer inte lika långt på en laddning när det är kallt.', 'source': 'SVT Nyheter: ”Så mycket sämre är din elbil på vintern” (svt.se)', 'checked': '2026-12-02', 'recheck': 'aldrig'}])
