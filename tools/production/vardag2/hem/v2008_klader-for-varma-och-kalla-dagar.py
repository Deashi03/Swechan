import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vad ska vi ha på oss?', [
 'Det är måndag morgon, och Erik står framför garderoben. Han ska på ett viktigt möte på jobbet. Han tar på sig en ljusblå skjorta och mörka byxor och stoppar mobilen i bakfickan.',
 'Aiko har en svart polotröja och en knälång kjol. – Är det inte för varmt med polotröja? frågar Erik. – Nej, det är kallt på mitt jobb, säger hon.',
 'Mia kommer ut från sitt rum i en gammal huvtröja. – Du kan inte ha den i dag, de ska ta bilder av alla barn i skolan, säger Aiko. Mia tar av sig huvtröjan och tar på sig en vit blus i stället.',
 'Innan Erik går säger Leo och skrattar: – Pappa, din gylf är öppen! Erik drar snabbt upp den.',
 'På eftermiddagen blir det varmt. Erik knäpper upp skjortan och kavlar upp ärmarna. Han önskar att han hade en kortärmad skjorta.',
 'På kvällen säger han: – I morgon tar jag en långärmad t-shirt i stället för skjorta.',
 ], [
  ch('q1', 'detail', 'Var har Erik mobilen?', ['I bakfickan', 'I handen', 'I väskan', 'I skjortan'],
     'Han tar på sig en ljusblå skjorta och mörka byxor och stoppar mobilen i bakfickan.', 'エリックは{携帯|けいたい}をズボンの{後|うし}ろポケットに{入|い}れます。'),
  ch('q2', 'detail', 'Vad har Aiko på sig?', ['En polotröja och en knälång kjol', 'En kortärmad skjorta', 'En huvtröja och byxor', 'En vit blus'],
     'Aiko har en svart polotröja och en knälång kjol.', 'アイコは{黒|くろ}いタートルネックとひざ{丈|たけ}のスカートを{着|き}ています。'),
  tf('q3', 'inference', 'Mia får ha huvtröjan i skolan i dag.', False,
     'Mia tar av sig huvtröjan och tar på sig en vit blus i stället.', 'ミアはパーカーを{脱|ぬ}いで、{代|か}わりに{白|しろ}いブラウスを{着|き}ます。'),
  ch('q4', 'usage', 'Vad gör Erik när det blir varmt?', ['Han kavlar upp ärmarna.', 'Han tar på sig en polotröja.', 'Han drar upp gylfen.', 'Han tar av sig byxorna.'],
     'Erik knäpper upp skjortan och kavlar upp ärmarna.', '{暑|あつ}くなると、エリックはシャツのボタンを{外|はず}して{袖|そで}をまくります。'),
  tf('q5', 'inference', 'Erik tycker att skjortan var för varm för dagen.', True,
     'Han önskar att han hade en kortärmad skjorta.', '{半袖|はんそで}のシャツならよかったと{思|おも}っているので、{長袖|ながそで}のシャツは{暑|あつ}すぎたのです。'),
 ])
conv = ('Ni pratar om kläder för olika väder och tillfällen.',
 ['Vad har du på dig en vanlig dag på jobbet eller i skolan?', 'Har du hellre långärmat eller kortärmat?', 'Vad tar du på dig när det är kallt i Sverige?', 'Finns det kläder som man inte har på jobbet i Japan?'])
v2(8, 'klader-for-varma-och-kalla-dagar', 'Kläder för varma och kalla dagar', '{暑|あつ}い{日|ひ}と{寒|さむ}い{日|ひ}の{服|ふく}',
   'Lär dig beskriva kläder och säga hur du klär dig när det blir varmare eller kallare under dagen.',
   '{服|ふく}の{特徴|とくちょう}を{説明|せつめい}し、{一日|いちにち}の{中|なか}で{暑|あつ}くなったり{寒|さむ}くなったりしたときの{服|ふく}の{調整|ちょうせい}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder'])
