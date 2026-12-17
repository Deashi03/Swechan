import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ha-bråttom.1', defSv='Ha lite tid och behöva göra saker fort.')

reading = ('En morgon med för många tider', [
 'Klockan är sju på måndag morgon. Aiko står i badrummet och tvättar ansiktet när hon hör Eriks röst från köket: – Frukostdags!',
 'Vid frukosten tittar Erik i sin almanacka. Han tycker om att skriva för hand. Aiko har sin kalender i mobilen. – Du borde synka din kalender med min, säger hon. Då ser vi varandras tider.',
 'Erik skrattar och tittar i almanackan igen. – Oj, säger han sedan. Jag är dubbelbokad i kväll. Jag har ett möte på skolan klockan sex, och jag har lovat att köra Leo till fotbollen samtidigt.',
 '– Det här händer varje vecka, säger Aiko. Vi behöver bättre planering. Hon tar fram en stor kalender och hänger den i köket. Där får alla markera sina tider med olika färger.',
 'Aiko kollar sin mobil. – Jag kan köra Leo i dag, säger hon. Men nästa gång vill jag inte få veta det i sista stund.',
 '– Vi har bråttom nu! säger Aiko. Mia letar efter sina skor, Leo tar sin väska, och Erik springer till bussen med almanackan i handen.',
 ], [
  ch('q1', 'detail', 'Var har Aiko sin kalender?', ['I mobilen', 'I en almanacka', 'På väggen i köket', 'På jobbet'],
     'Aiko har sin kalender i mobilen.', 'アイコは{携帯|けいたい}でカレンダーを{使|つか}っています。'),
  ch('q2', 'usage', 'Varför är Erik dubbelbokad?', ['Han har två saker samtidigt i kväll.', 'Han har inget att göra i kväll.', 'Han har glömt sin almanacka.', 'Han har bokat ett bord på restaurang.'],
     'Jag har ett möte på skolan klockan sex, och jag har lovat att köra Leo till fotbollen samtidigt.', 'エリックは、{同|おな}じ{時間|じかん}に{学校|がっこう}での{会議|かいぎ}とレオの{送|おく}りという{二|ふた}つの{予定|よてい}を{入|い}れてしまいました。'),
  tf('q3', 'detail', 'I den nya kalendern ska alla markera sina tider med samma färg.', False,
     'Där får alla markera sina tider med olika färger.', 'みんな{違|ちが}う{色|いろ}で{予定|よてい}に{印|しるし}をつけます。'),
  tf('q4', 'detail', 'Aiko kör Leo till fotbollen i dag.', True,
     '– Jag kan köra Leo i dag, säger hon.', 'アイコが{今日|きょう}レオをサッカーに{送|おく}ります。'),
  ch('q5', 'inference', 'Vad vill Aiko inte?', ['Få veta saker precis innan det är för sent', 'Ha en kalender i köket', 'Köra Leo till fotbollen', 'Äta frukost'],
     'Men nästa gång vill jag inte få veta det i sista stund.', 'アイコは、{次|つぎ}はぎりぎりになって{知|し}らされたくないと{言|い}っています。'),
 ])
conv = ('Ni pratar om hur ni planerar veckan och kommer ihåg tider.',
 ['Har du en almanacka av papper eller en kalender i mobilen?', 'Har du varit dubbelbokad någon gång? Vad gjorde du?', 'Gör du saker i god tid eller i sista stund?', 'Hur ser en vanlig morgon ut hemma hos dig?'])
v2(80, 'planera-veckan-och-hinna-i-tid', 'Planera veckan och hinna i tid', '{一週間|いっしゅうかん}の{予定|よてい}を{立|た}てて{間|ま}に{合|あ}わせる',
   'Lär dig prata om hur du planerar dina tider, vad du gör när två saker krockar och hur en morgon med bråttom ser ut.',
   '{予定|よてい}の{立|た}て{方|かた}や、{二|ふた}つの{予定|よてい}が{重|かさ}なったときにどうするか、{急|いそ}いでいる{朝|あさ}の{様子|ようす}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'tid', 'familj'])
