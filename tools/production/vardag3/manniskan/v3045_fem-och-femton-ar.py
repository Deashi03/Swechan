import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Två barn, två världar', [
 'Karin har två barn som är väldigt olika. Maja är fem år och går på förskolan. Max är femton och går i nian.',
 'Maja är busig och glad. På förskolan kladdar hon gärna med färg, och ibland kommer hon hem med blå händer. Hon lär sig att turas om med gungan och att dela med sig av sina leksaker. Det är inte alltid lätt!',
 'Hon är också lite mörkrädd. På kvällen vill hon att lampan i hallen ska vara tänd. I somras lärde hon sig cykla, men cykeln har fortfarande stödhjul.',
 'Max har andra intressen. Tre kvällar i veckan går han till gymmet och gymmar med sina kompisar. På fredagar träffas de på fritidsgården, där de spelar spel och lyssnar på musik.',
 'När Max var yngre var han scout och lärde sig att göra upp eld och sova i tält. Nu har han ett nytt intresse: lajv. En helg i maj ska han vara med på ett lajv i skogen, klädd som riddare. – Får jag följa med? frågar Maja. – När du är större, svarar Max.'],
 [ch('q1', 'detail', 'Hur gammal är Max?', ['Femton år', 'Fem år', 'Tio år', 'Tjugo år'],
     'Max är femton och går i nian.', 'マックスは15{歳|さい}で、{中学|ちゅうがく}3{年生|ねんせい}にあたる9{年生|ねんせい}です。'),
  ch('q2', 'usage', 'Vad lär sig Maja när hon turas om med gungan?', ['Att alla får gunga, en i taget', 'Att gunga mycket högt', 'Att gunga utan hjälp', 'Att laga gungan'],
     'Hon lär sig att turas om med gungan och att dela med sig av sina leksaker.', '「turas om」は{交代|こうたい}ですることです。ブランコに{一人|ひとり}ずつ{順番|じゅんばん}に{乗|の}ることを{覚|おぼ}えています。'),
  tf('q3', 'inference', 'Maja tycker inte om när det är mörkt.', True,
     'På kvällen vill hon att lampan i hallen ska vara tänd.', 'マヤは{暗|くら}がりを{怖|こわ}がるので、{夜|よる}は{廊下|ろうか}の{電気|でんき}をつけておいてほしいのです。'),
  tf('q4', 'detail', 'Max cyklar fortfarande med stödhjul.', False,
     'I somras lärde hon sig cykla, men cykeln har fortfarande stödhjul.', '{補助輪|ほじょりん}つきの{自転車|じてんしゃ}に{乗|の}っているのは、マックスではなくマヤです。'),
  ch('q5', 'detail', 'Vad ska Max göra i maj?', ['Vara med på ett lajv i skogen', 'Börja som scout', 'Börja på ett nytt gym', 'Åka på semester med Maja'],
     'En helg i maj ska han vara med på ett lajv i skogen, klädd som riddare.', '5{月|がつ}の{週末|しゅうまつ}に、{騎士|きし}の{格好|かっこう}をして{森|もり}のライブRPGに{参加|さんか}します。')])
conv = ('Ni pratar om barndom och ungdom.',
 ['Var du busig eller lugn som barn?', 'Var du mörkrädd när du var liten?', 'Vad gjorde du på fritiden när du var femton?',
  'Finns det fritidsgårdar eller scouter i Japan?'])
v3(45, 'fem-och-femton-ar', 'Fem och femton år', '5{歳|さい}と15{歳|さい}',
   'Lär dig berätta om vad små barn gör och lär sig på förskolan, och om vad tonåringar gör på fritiden.',
   '{小|ちい}さな{子|こ}どもが{保育園|ほいくえん}ですることや{覚|おぼ}えること、そして10{代|だい}の{若者|わかもの}が{自由|じゆう}{時間|じかん}にすることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['barndom', 'ungdom', 'fritid'])
