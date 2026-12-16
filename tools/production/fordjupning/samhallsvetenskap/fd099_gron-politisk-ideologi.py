import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett grönt samhälle', [
 'Grön ideologi är en av de yngsta politiska ideologierna. Den växte fram ur miljörörelsen på 1960- och 1970-talen, när många började oroa sig för hur människan skadade naturen. År 1972 ordnade många av världens länder tillsammans ett stort möte om miljön i Stockholm.',
 'Grundtanken kommer från ekologi: allt i naturen hänger ihop. Människan är en del av naturen och står inte över den. Därför vill gröna partier att samhället ska fungera som ett kretslopp, där det som används kan bli nytt igen.',
 'Klimatförändringen är en av de viktigaste frågorna. Utsläpp från bränslen som olja, kol och gas påverkar klimatet och gör jorden varmare. Gröna partier vill därför ha mer förnybar energi från sol och vind. Jordens naturresurser tar också slut om vi använder för mycket. Därför talar många inom grön ideologi om överkonsumtion i rika länder, och om att vi måste tänka på kommande generationer.',
 'Miljöpolitik handlar om lagar och beslut som skyddar miljön. Ett exempel är miljöskatter, som gör det dyrare att göra sådant som skadar miljön. De flesta gröna partier vill inte bygga ett nytt samhälle på en gång, utan reformera det steg för steg. I dag har nästan alla partier en miljöpolitik, men de har olika idéer om hur den ska se ut.',
 'Gröna partier har också ofta tagit upp frågor om jämställdhet. Flera gröna partier i Europa har regler om kvotering, så att hälften av kandidaterna i ett val är kvinnor.'],
 [ch('q1', 'detail', 'Vilken rörelse växte grön ideologi fram ur?', ['Miljörörelsen', 'Arbetarrörelsen', 'Kvinnorörelsen', 'Fackföreningarna'],
     'Den växte fram ur miljörörelsen på 1960- och 1970-talen, när många började oroa sig för hur människan skadade naturen.', '{環境保護運動|かんきょうほごうんどう}から{生|う}まれました。'),
  ch('q2', 'detail', 'Var ordnade världens länder ett stort möte om miljön år 1972?', ['I Stockholm', 'I Tokyo', 'I Paris', 'I London'],
     'År 1972 ordnade många av världens länder tillsammans ett stort möte om miljön i Stockholm.', 'ストックホルムです。'),
  ch('q3', 'usage', 'Vilket ord passar? Gröna partier vill ändra samhället steg för steg. De vill … det.', ['reformera', 'riva', 'kvotera', 'konsumera'],
     'De flesta gröna partier vill inte bygga ett nytt samhälle på en gång, utan reformera det steg för steg.', '{少|すこ}しずつよりよく{変|か}えることを「reformera（{改革|かいかく}する）」と{言|い}います。'),
  tf('q4', 'detail', 'I dag har bara gröna partier en miljöpolitik.', False,
     'I dag har nästan alla partier en miljöpolitik, men de har olika idéer om hur den ska se ut.', '{今|いま}ではほとんどすべての{政党|せいとう}が{環境政策|かんきょうせいさく}を{持|も}っています。'),
  tf('q5', 'inference', 'Enligt grön ideologi är människan en del av naturen.', True,
     'Människan är en del av naturen och står inte över den.', '{緑|みどり}のイデオロギーでは、{人間|にんげん}は{自然|しぜん}の{一部|いちぶ}だとされます。')])
conv = ('Ni pratar om miljö, klimat och grön politik.',
 ['Vad gör du själv för miljön?', 'Varifrån kommer energin i Japan?',
  'Kan ekonomin växa utan att skada naturen, tycker du?', 'Vad vill du lämna till kommande generationer?'])
fd(99, 'gron-politisk-ideologi', 'Grön politisk ideologi', '{緑|みどり}の{政治|せいじ}イデオロギー',
   'Lär dig förklara hur grön ideologi ser på människan och naturen och hur man diskuterar klimat, naturresurser och miljöpolitik.',
   '{緑|みどり}のイデオロギーが{人間|にんげん}と{自然|しぜん}をどう{見|み}るか、そして{気候|きこう}、{天然資源|てんねんしげん}、{環境政策|かんきょうせいさく}についてどう{議論|ぎろん}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'ideologi', 'miljö'])
