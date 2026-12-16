import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från ängen till sädesfältet', [
 'På en äng blommar olika växter vid olika tider. I juni lyser käringtand och gulmåra gult i det korta gräset. Käringtandens blommor är ofta röda innan de slår ut, och gulmåran luktar som honung. Ängsvädden kommer sent, i augusti, med runda blålila blommor på fuktiga ängar.',
 'Ängsskallran är en speciell ängsväxt. Den tar vatten och näring från gräsets rötter. Därför blir gräset lägre, och andra blommor får mer plats. När fröna är torra låter de när det blåser, och det har gett växten dess namn.',
 'Våra sädesväxter är också gräs, men människan har odlat dem i tusentals år för fröna. I Sverige är de vanligaste sädesslagen vete, korn, havre och råg. Korn är ett av de äldsta, och man gör gryn och öl av det. Dinkel är en gammal sorts vete som har blivit populär igen.',
 'Bönderna sår en del säd på våren och en del på hösten. Höstsäd hinner växa lite innan vintern kommer, och den börjar växa igen tidigt på våren. Därför ger den ofta en större skörd än säd som sås på våren. Men vintern får inte vara för hård, och därför odlas mest höstsäd i södra Sverige.',
 'I augusti är sädesfälten gula, och då skördar man. I dag gör stora maskiner arbetet, men förr skar man säden för hand. Mellan åkrarna växer ofta en kant av ängsväxter, där bin och humlor hittar mat.'],
 [ch('q1', 'detail', 'När blommar ängsvädden?', ['I augusti', 'I april', 'I juni', 'I oktober'],
     'Ängsvädden kommer sent, i augusti, med runda blålila blommor på fuktiga ängar.', 'スクキサは{遅|おそ}く、8{月|がつ}に、しめった{草地|くさち}で{丸|まる}い{青紫色|あおむらさきいろ}の{花|はな}を{咲|さ}かせます。'),
  ch('q2', 'inference', 'Varför får andra blommor mer plats där ängsskallra växer?', ['Gräset blir lägre', 'Ängsskallran äter insekter', 'Bönderna slår gräset oftare', 'Fröna blåser bort gräset'],
     'Därför blir gräset lägre, och andra blommor får mer plats.', 'ガラガラの{仲間|なかま}が{草|くさ}の{根|ね}から{水|みず}と{栄養|えいよう}をとるので、{草|くさ}が{低|ひく}くなり、ほかの{花|はな}が{育|そだ}つ{場所|ばしょ}ができます。'),
  tf('q3', 'detail', 'Dinkel är en ny sorts vete.', False,
     'Dinkel är en gammal sorts vete som har blivit populär igen.', 'スペルト{小麦|こむぎ}は{古|ふる}い{種類|しゅるい}の{小麦|こむぎ}で、また{人気|にんき}が{出|で}てきました。'),
  ch('q4', 'usage', 'Vad är höstsäd?', ['Säd som man sår på hösten', 'Säd som man skördar på våren', 'Ängsväxter som blommar på hösten', 'Gryn som man gör av korn'],
     'Bönderna sår en del säd på våren och en del på hösten.', '{農家|のうか}は{穀物|こくもつ}の{一部|いちぶ}を{春|はる}に、{一部|いちぶ}を{秋|あき}にまきます。{秋|あき}にまくものが「höstsäd」です。'),
  tf('q5', 'inference', 'Höstsäd odlas mest i norra Sverige.', False,
     'Men vintern får inte vara för hård, och därför odlas mest höstsäd i södra Sverige.', '{冬|ふゆ}が{厳|きび}しすぎてはいけないので、{秋|あき}まきの{穀物|こくもつ}はおもにスウェーデン{南部|なんぶ}で{作|つく}られます。')])
conv = ('Ni pratar om blommor på ängen och om säd och bröd.',
 ['Vilket bröd äter du helst? Vet du vilket sädesslag det är gjort av?', 'Vilka gula blommor har du sett i Sverige på sommaren?',
  'Vilka sädesslag odlas i Japan, och vilka äter man där?', 'Varför tror du att gamla sädesslag som dinkel har blivit populära igen?'])
fd(313, 'angsvaxter-och-sadesslag', 'Ängsväxter och sädesslag', '{草地|くさち}の{花|はな}と{穀物|こくもつ}',
   'Lär dig känna igen några ängsblommor och de vanligaste sädesslagen i Sverige, och förklara skillnaden mellan säd som sås på våren och på hösten.',
   'いくつかの{草地|くさち}の{花|はな}と、スウェーデンでよく{作|つく}られる{穀物|こくもつ}を{見分|みわ}け、{春|はる}にまく{穀物|こくもつ}と{秋|あき}にまく{穀物|こくもつ}の{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter', 'jordbruk'])
