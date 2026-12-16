import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.slinga.3', explanation={'sv': 'En slinga är en väg eller en stig som går runt och slutar där den började, så att man inte behöver gå samma väg tillbaka. I parker och ute i naturen finns ofta markerade slingor på några kilometer. En led går ofta från en plats till en annan, men en slinga kommer alltid tillbaka till starten.',
    'ja': '「slinga」は、ぐるりと{回|まわ}って{出発|しゅっぱつ}した{場所|ばしょ}に{戻|もど}ってくる{道|みち}や{小道|こみち}のことで、{同|おな}じ{道|みち}を{引|ひ}き{返|かえ}す{必要|ひつよう}がありません。{公園|こうえん}や{自然|しぜん}の{中|なか}には、{数|すう}キロの{印|しるし}のある{周回|しゅうかい}コースがよくあります。「led」はある{場所|ばしょ}から{別|べつ}の{場所|ばしょ}へ{続|つづ}くことが{多|おお}いですが、「slinga」はいつも{出発点|しゅっぱつてん}に{戻|もど}ります。'})
fix('s.dagskort.1', defSv='En biljett som man kan åka hur mycket man vill med under en dag eller under 24 timmar.')

reading = ('Med bara en ryggsäck', [
 'Sara och Kenji ska resa i Europa i en vecka. Kvällen före resan skriver Kenji en packningslista. – Vi reser lätt, säger Sara. Bara en ryggsäck var, så att vi kan ha allt som handbagage på planet.',
 'När de har landat måste de ta sig från flygplatsen till hotellet. Stadens kollektivtrafik har tunnelbana, spårvagnar och bussar. Kenji söker på adressen i en app. Den säger att de ska ta linje 4 och kliva av efter fem stopp.',
 'Vid hållplatsen står en biljettautomat. De köper var sitt dagskort, som gäller i 24 timmar. – Det lönar sig om vi åker mer än tre gånger i dag, säger Kenji. I andra städer kan man i stället köpa ett reskort och ladda det med pengar.',
 'Överallt står det elsparkcyklar, men Sara tycker att de kör för fort på gatorna. Hon vill hellre gå.',
 'Nästa dag går de till en stor park utanför stan. Där finns en slinga på fem kilometer runt en sjö. När de är tillbaka vid starten är de trötta men glada.',
 ], [
  ch('q1', 'detail', 'Varför tar de bara en ryggsäck var?', ['Så att de kan ha allt som handbagage', 'För att de inte har några väskor', 'För att resan är lång', 'För att hotellet säger så'],
     'Bara en ryggsäck var, så att vi kan ha allt som handbagage på planet.', '{全部|ぜんぶ}を{機内|きない}{持|も}ち{込|こ}み{手荷物|てにもつ}にできるように、リュック1つずつにします。'),
  ch('q2', 'detail', 'Hur länge gäller dagskortet?', ['I 24 timmar', 'I en vecka', 'I tre timmar', 'Bara för en resa'],
     'De köper var sitt dagskort, som gäller i 24 timmar.', '1{日|にち}{乗車券|じょうしゃけん}は24{時間|じかん}{有効|ゆうこう}です。'),
  ch('q3', 'usage', 'Vad kan man göra med ett reskort?', ['Ladda det med pengar och åka', 'Hyra en cykel för en vecka', 'Ta med det som handbagage', 'Skriva en packningslista'],
     'I andra städer kan man i stället köpa ett reskort och ladda det med pengar.', 'ICカードにお{金|かね}をチャージして、{乗|の}り{物|もの}に{乗|の}ることができます。'),
  tf('q4', 'detail', 'Sara tycker att elsparkcyklarna kör för fort.', True,
     'Överallt står det elsparkcyklar, men Sara tycker att de kör för fort på gatorna.', 'サラは、{電動|でんどう}キックボードが{道|みち}を{速|はや}く{走|はし}りすぎると{思|おも}っています。'),
  tf('q5', 'inference', 'De går samma väg tillbaka från sjön.', False,
     'Där finns en slinga på fem kilometer runt en sjö.', '{周回|しゅうかい}コースなので、{同|おな}じ{道|みち}を{戻|もど}らずに{出発点|しゅっぱつてん}に{帰|かえ}ってきます。'),
 ])
conv = ('Ni ska ut och resa och pratar om packning och om att ta sig runt i en ny stad.',
 ['Brukar du resa lätt, eller tar du med mycket?', 'Skriver du en packningslista före en resa?', 'Köper du hellre ett dagskort, eller betalar du för varje resa?', 'Vad tycker du om elsparkcyklar?'])
v2(209, 'resa-latt-och-ta-sig-runt', 'Resa lätt och ta sig runt', '{身軽|みがる}な{旅|たび}と{現地|げんち}での{移動|いどう}',
   'Lär dig prata om att packa inför en resa och om hur man tar sig runt i en ny stad med biljetter, kort och olika fordon.',
   '{旅行|りょこう}の{荷造|にづく}りや、{新|あたら}しい{町|まち}で{切符|きっぷ}やカード、いろいろな{乗|の}り{物|もの}を{使|つか}って{移動|いどう}することについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'resor', 'kollektivtrafik'])
