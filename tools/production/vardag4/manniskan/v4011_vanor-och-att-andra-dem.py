import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Johans nyårslöfte', [
 'Johans nyårslöfte var att sluta titta på mobilen i sängen. Han ville sova bättre och läsa mer. Men han bröt sitt löfte redan efter två veckor. En kväll låg han där med mobilen igen, klockan ett på natten.',
 'Hans syster Lisa är psykolog. – Det är inte så konstigt, säger hon. Ett invant beteende är svårt att ändra. Du har gjort samma sak varje kväll i flera år, så det har blivit ett beteendemönster.',
 'Lisa förklarar att mycket av det vi gör är vanemässigt. Vi tänker inte på det, vi bara gör det. Och många appar är gjorda för att vara vanebildande, så att man ska vilja komma tillbaka hela tiden.',
 '– Försök hitta din utlösare, säger hon. Vad händer precis innan du tar mobilen? Johan tänker efter. Han tar den när han är trött och vill koppla av efter dagen.',
 '– En beteendeförändring går sällan på en gång, säger Lisa. Ta små steg. Lägg mobilen i köket när du borstar tänderna, och ha en bok vid sängen i stället. Johan provar. Efter en månad läser han varje kväll, och han sover bättre.'],
 [ch('q1', 'detail', 'Vad var Johans nyårslöfte?', ['Att sluta titta på mobilen i sängen', 'Att träna mer', 'Att sluta äta godis', 'Att borsta tänderna oftare'],
     'Johans nyårslöfte var att sluta titta på mobilen i sängen.', 'ヨハンの{新年|しんねん}の{抱負|ほうふ}は、ベッドで{携帯|けいたい}を{見|み}るのをやめることでした。'),
  tf('q2', 'detail', 'Johan höll sitt löfte hela januari.', False,
     'Men han bröt sitt löfte redan efter två veckor.', '2{週間|しゅうかん}で{約束|やくそく}を{破|やぶ}ってしまいました。'),
  ch('q3', 'usage', 'Vad menar Lisa med att något är vanemässigt?', ['Man gör det utan att tänka på det.', 'Man gör det bara en gång.', 'Man gör det för att någon säger det.', 'Man tycker inte om att göra det.'],
     'Vi tänker inte på det, vi bara gör det.', '「vanemässig」は、{考|かんが}えずに{習慣|しゅうかん}でしてしまうことです。'),
  ch('q4', 'detail', 'Vad är Johans utlösare?', ['Han är trött och vill koppla av.', 'Han är hungrig.', 'Han har tråkigt på jobbet.', 'Han kan inte hitta sin bok.'],
     'Han tar den när han är trött och vill koppla av efter dagen.', '{一日|いちにち}が{終|お}わって{疲|つか}れ、リラックスしたいときに{携帯|けいたい}を{手|て}に{取|と}ります。'),
  tf('q5', 'inference', 'Små förändringar hjälpte Johan mer än ett stort löfte.', True,
     'Efter en månad läser han varje kväll, och han sover bättre.', '{少|すこ}しずつ{変|か}えたら、1か{月|げつ}{後|ご}には{毎晩|まいばん}{本|ほん}を{読|よ}み、よく{眠|ねむ}れるようになりました。')])
conv = ('Ni pratar om vanor och om att ändra dem.',
 ['Har du någon gång haft ett nyårslöfte? Höll du det?', 'Vilken vana skulle du vilja ändra?',
  'Vad brukar vara din utlösare för en vana du inte tycker om?', 'Hur kan man ta små steg när man vill ändra något?'])
v4(11, 'vanor-och-att-andra-dem', 'Vanor och beteendeförändring', '{習慣|しゅうかん}と{行動|こうどう}の{変化|へんか}',
   'Lär dig prata om vanor, varför de är svåra att ändra och hur man kan göra för att ändra dem lite i taget.',
   '{習慣|しゅうかん}について、それを{変|か}えるのがなぜ{難|むずか}しいか、どうすれば{少|すこ}しずつ{変|か}えられるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'vanor', 'hälsa'])
