import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En dålig dag med bilen', [
 'Det är en kall morgon i januari. Johan ska köra till jobbet, men bilen startar inte. Batteriet är tomt. Han knackar på hos grannen Anna.',
 '– Kan du ge mig starthjälp? frågar han. Anna har startkablar i sin bil. Hon ställer bilen nära Johans, och efter några minuter startar motorn. – Tack, du räddade min dag! säger Johan.',
 'Men på vägen till jobbet hör han ett konstigt ljud. Han stannar och ser att ena däcket är platt. Det är punktering. Han tar fram reservhjulet och sätter på det i kylan.',
 'Några kilometer senare får han motorstopp. En lampa för kylarvätska lyser. Johan ringer efter hjälp, och bilen körs till en verkstad. Mekanikern tittar på motorn. – Bilen behöver service och ett oljebyte, säger hon. Och kylarvätskan läcker.',
 'På kvällen ringer Johan till sin syster Karin. – Först batteriet, sedan punka och till sist motorstopp! säger han. – Nästa gång tar du bussen, skrattar Karin.'],
 [ch('q1', 'detail', 'Varför startar inte bilen på morgonen?', ['Batteriet är tomt.', 'Däcket är platt.', 'Kylarvätskan läcker.', 'Den behöver ny olja.'],
     'Batteriet är tomt.', 'バッテリーが{上|あ}がっているからです。'),
  tf('q2', 'detail', 'Anna har startkablar i sin bil.', True,
     'Anna har startkablar i sin bil.', 'アンナは{自分|じぶん}の{車|くるま}にブースターケーブルを{持|も}っています。'),
  ch('q3', 'usage', 'Johan säger ”punka” till Karin. Vad betyder det?', ['Punktering', 'Motorstopp', 'Oljebyte', 'Service'],
     '– Först batteriet, sedan punka och till sist motorstopp! säger han.', '「punka」は「punktering（パンク）」のくだけた{言|い}い{方|かた}です。'),
  tf('q4', 'detail', 'Mekanikern säger att bilen behöver ett nytt batteri.', False,
     '– Bilen behöver service och ett oljebyte, säger hon.', '{整備士|せいびし}は、{点検|てんけん}とオイル{交換|こうかん}が{必要|ひつよう}だと{言|い}っています。'),
  ch('q5', 'inference', 'Vad tycker Karin att Johan ska göra nästa gång?', ['Åka buss i stället för bil.', 'Köpa en ny bil.', 'Bli mekaniker.', 'Ringa till Anna.'],
     '– Nästa gång tar du bussen, skrattar Karin.', 'カーリンは{冗談|じょうだん}で、{次|つぎ}はバスに{乗|の}ったらと{言|い}っています。')])
conv = ('Ni pratar om bilar och om problem som kan hända på vägen.',
 ['Har du fått punktering någon gång? Vad gjorde du?', 'Vem ringer du om bilen eller cykeln går sönder?', 'Är det vanligt att grannar hjälper varandra med bilen i Japan?', 'Vad måste man tänka på med bilen på vintern?'])
v3(106, 'enkla-bilproblem', 'Enkla bilproblem', '{車|くるま}のよくあるトラブル',
   'Lär dig berätta vad som har hänt när bilen inte fungerar, be om hjälp och förstå vad mekanikern säger på verkstaden.',
   '{車|くるま}が{動|うご}かないときに{何|なに}が{起|お}きたかを{話|はな}し、{助|たす}けを{頼|たの}んで、{修理|しゅうり}{工場|こうじょう}で{整備士|せいびし}の{言|い}うことが{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'bil', 'problem'])
