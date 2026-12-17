import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.öppet-vatten.1', defSv='Vatten ute i naturen, till exempel en sjö, en flod eller havet, i motsats till en bassäng.',
    defJa='{湖|みずうみ}、{川|かわ}、{海|うみ}など、プールではない{自然|しぜん}の{中|なか}の{水|みず}。')
fix('s.reflexväst.1', defSv='En väst som lyser när ljuset från en bil eller en lampa träffar den. Man har den när det är mörkt.',
    defJa='{車|くるま}やライトの{光|ひかり}が{当|あ}たると{光|ひか}るベスト。{暗|くら}いときに{着|き}る。')

reading = ('Aiko springer Göteborgsvarvet', [
 'Knappt ett år efter sin första mil står Aiko i Göteborg med tiotusentals andra löpare. Hon ska springa Göteborgsvarvet, ett halvmaraton och ett av de största motionsloppen i världen.',
 'Hon har tränat hela vintern. När det var mörkt sprang hon med reflexväst, och när det var halt sprang hon på löpband på gymmet. En gång i veckan simmade hon också, och hennes vändningar vid bassängkanten blev snabbare. I maj provade hon att simma i öppet vatten, med våtdräkt, för sjön var bara tolv grader.',
 'Längs banan står musikband och massor av människor som hejar på. Efter 17 kilometer har hon ont i benen. Då tänker Aiko på ekiden i Japan, där lagen springer stafett och varje löpare kämpar för de andra. Hon orkar vidare och springer så fort hon kan de sista hundra metrarna.',
 'Aiko går i mål och får en medalj runt halsen. Sluttiden blir två timmar och tjugoen minuter. Det blir automatiskt personligt rekord, eftersom hon aldrig har sprungit ett halvmaraton förut.',
 'Erik kramar henne. – Ett maraton nästa år? frågar han. Aiko skrattar: – Eller kanske en stafett, så att jag bara behöver springa en del.',
 ], [
  ch('q1', 'detail', 'Vad är Göteborgsvarvet?', ['Ett halvmaraton', 'Ett maraton', 'En stafett', 'Ett lopp på skidor'],
     'Hon ska springa Göteborgsvarvet, ett halvmaraton och ett av de största motionsloppen i världen.', 'ヨーテボリ・ヴァーヴェットはハーフマラソンです。'),
  ch('q2', 'usage', 'Varför sprang Aiko med reflexväst på vintern?', ['Det var mörkt', 'Det var halt', 'Det var varmt', 'Hon sprang på gymmet'],
     'När det var mörkt sprang hon med reflexväst, och när det var halt sprang hon på löpband på gymmet.', '{暗|くら}いときは{反射|はんしゃ}ベストを{着|き}て{走|はし}りました。'),
  ch('q3', 'detail', 'Varför hade Aiko våtdräkt när hon simmade i sjön?', ['Vattnet var bara tolv grader', 'Det var en tävling', 'Hon kunde inte simma', 'Sjön var smutsig'],
     'I maj provade hon att simma i öppet vatten, med våtdräkt, för sjön var bara tolv grader.', '{湖|みずうみ}の{水温|すいおん}が12{度|ど}しかなかったので、ウェットスーツを{着|き}ました。'),
  tf('q4', 'inference', 'Aiko hade en bättre tid i ett halvmaraton året innan.', False,
     'Det blir automatiskt personligt rekord, eftersom hon aldrig har sprungit ett halvmaraton förut.', 'アイコはハーフマラソンを{走|はし}るのが{初|はじ}めてなので、{自動的|じどうてき}に{自己|じこ}ベストになります。'),
  tf('q5', 'detail', 'Aiko får en medalj när hon går i mål.', True,
     'Aiko går i mål och får en medalj runt halsen.', 'ゴールしたアイコは、{首|くび}にメダルをかけてもらいます。'),
 ])
conv = ('Ni pratar om att träna inför ett lopp eller en tävling.',
 ['Har du sprungit eller simmat ett lopp? Hur gick det?', 'Hur tränar du när det är mörkt och kallt?', 'Vad tycker du om stafett, till exempel ekiden?', 'Vad är viktigast för dig: sluttiden, medaljen eller att ha roligt?'])
v2(102, 'traning-och-lopp-aret-runt', 'Träning och lopp året runt', '{一年中|いちねんじゅう}のトレーニングとレース',
   'Lär dig berätta hur du tränar under olika årstider och hur det går när du springer ett stort lopp.',
   '{季節|きせつ}ごとのトレーニングの{仕方|しかた}や、{大|おお}きなレースを{走|はし}ったときの{様子|ようす}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'löpning'])
