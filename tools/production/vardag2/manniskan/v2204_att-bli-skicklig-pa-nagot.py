import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Ett liv vid pianot', [
 'Olle har spelat piano i femtio år. Han spelar som få andra. Han är van vid att spela inför tusen människor, och han är också en rutinerad lärare.',
 'När han var barn sa alla att han var en naturbegåvning. Han var begåvad, det är sant, men talang räcker inte. – Skicklighet kommer från övning, säger han. Han är skicklig för att han har övat varje dag.',
 'I dag är Olle en mästare. Han är också mycket kunnig om musikens historia, och tidningar ringer honom när de behöver en expert.',
 'Många av hans gamla elever är proffs i dag. Deras konserter är proffsiga, och de spelar på stora scener runt om i världen.',
 'För Olle är en färdighet något man har först när den sitter i ryggmärgen. Han kan hundra sånger utan och innan. Ändå säger han: – Jag har koll på pianot, men jag lär mig fortfarande något nytt varje dag.'],
 [ch('q1', 'detail', 'Hur länge har Olle spelat piano?', ['I femtio år', 'I tio år', 'I tjugo år', 'I trettio år'],
     'Olle har spelat piano i femtio år.', 'オッレは50{年|ねん}ピアノを{弾|ひ}いています。'),
  ch('q2', 'inference', 'Varför är Olle skicklig, enligt honom själv?', ['Han har övat varje dag', 'Han är en naturbegåvning', 'Hans föräldrar var proffs', 'Han har ett dyrt piano'],
     'Han är skicklig för att han har övat varje dag.', '{毎日|まいにち}{練習|れんしゅう}してきたから{上手|じょうず}なのだ、と{本人|ほんにん}は{考|かんが}えています。'),
  ch('q3', 'usage', 'Vad betyder det att Olle kan sångerna utan och innan?', ['Han kan varje liten del av dem', 'Han kan bara början av dem', 'Han spelar dem både inne och ute', 'Han har glömt dem'],
     'Han kan hundra sånger utan och innan.', '「kunna utan och innan」は、{細|こま}かいところまで{全部|ぜんぶ}{知|し}っているという{意味|いみ}です。'),
  tf('q4', 'detail', 'Tidningar ringer Olle när de behöver en expert.', True,
     'Han är också mycket kunnig om musikens historia, och tidningar ringer honom när de behöver en expert.', '{音楽|おんがく}の{歴史|れきし}に{詳|くわ}しいので、{新聞社|しんぶんしゃ}から{電話|でんわ}がかかってきます。'),
  tf('q5', 'inference', 'Olle tycker att han inte behöver lära sig mer.', False,
     '– Jag har koll på pianot, men jag lär mig fortfarande något nytt varje dag.', '{今|いま}でも{毎日|まいにち}{何|なに}か{新|あたら}しいことを{学|まな}んでいると{言|い}っています。'),
 ])
conv = ('Ni pratar om att bli riktigt bra på något.',
 ['Finns det något du är mycket skicklig på?', 'Tror du mer på talang eller på övning?',
  'Vem är en mästare på något i din familj?', 'Hur lång tid tar det att bli van vid ett nytt jobb?'])
v2(204, 'att-bli-skicklig-pa-nagot', 'Att bli skicklig på något', '{何|なに}かが{上手|じょうず}になる',
   'Lär dig beskriva hur bra någon är på något och prata om skillnaden mellan talang, övning och erfarenhet.',
   '{誰|だれ}かが{何|なに}かをどのくらい{上手|じょうず}にできるかを{説明|せつめい}し、{才能|さいのう}・{練習|れんしゅう}・{経験|けいけん}の{違|ちが}いについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['färdigheter', 'musik', 'lärande'])
