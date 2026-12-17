import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Middag hos grannen', [
 'Aiko kände sig tvungen att tacka ja till nästan allt när hon bodde i Japan. I Sverige märker hon att folk säger nej oftare, och att ingen verkar bli arg för det.',
 'En kollega frågar om hon vill gå ut och dansa på fredag. Aiko säger nej, vänligt men bestämt. Men på lördag går hon på middag hos grannen Ingrid. Jonas, en annan granne, skulle också komma, men han drog sig ur i sista minuten.',
 'Vid bordet konverserar alla artigt om väder och resor. Ingrid berättar att hon en gång har träffat kungen. – Första gången säger man ”ers majestät”, förklarar hon. Efter maten tackar Aiko för middagen. – För all del! svarar Ingrid.',
 'Det blir sent. Aiko är övertygad om att man ska gå hem före tolv, men de andra gästerna dröjer sig kvar. Hon vet inte vad hon ska göra.',
 'Klockan ett ser Ingrid trött ut. – Nu måste vi nog bryta upp, säger en gäst till slut. Aiko tänker om på vägen hem: i Sverige kan man stanna länge, men man ska se när värden blir trött.',
 ], [
  ch('q1', 'detail', 'Vem drog sig ur middagen?', ['Jonas', 'Aiko', 'Ingrid', 'Kollegan'],
     'Jonas, en annan granne, skulle också komma, men han drog sig ur i sista minuten.', 'もう{一人|ひとり}の{隣人|りんじん}ヨナスは、{直前|ちょくぜん}になって{来|こ}なくなりました。'),
  ch('q2', 'usage', 'När säger Ingrid ”För all del!”?', ['När Aiko tackar för middagen', 'När Aiko kommer', 'När gästerna går hem', 'När hon berättar om kungen'],
     'Efter maten tackar Aiko för middagen. – För all del! svarar Ingrid.', 'アイコが{夕食|ゆうしょく}のお{礼|れい}を{言|い}うと、イングリッドは「どういたしまして」と{答|こた}えます。'),
  ch('q3', 'usage', 'Vad betyder det att gästerna dröjer sig kvar?', ['De stannar länge, fast det är sent.', 'De kommer för sent.', 'De går hem tidigt.', 'De diskar efter maten.'],
     'Aiko är övertygad om att man ska gå hem före tolv, men de andra gästerna dröjer sig kvar.', 'ほかのお{客|きゃく}は、{遅|おそ}くなっても{帰|かえ}らずに{長居|ながい}しています。'),
  tf('q4', 'detail', 'Aiko går ut och dansar med kollegan på fredag.', False,
     'Aiko säger nej, vänligt men bestämt.', 'アイコは{優|やさ}しく、でもきっぱりと{断|ことわ}ります。'),
  tf('q5', 'inference', 'Aiko har lärt sig något nytt om svenska middagar.', True,
     'Aiko tänker om på vägen hem: i Sverige kan man stanna länge, men man ska se när värden blir trött.', '{帰|かえ}り{道|みち}、アイコは{考|かんが}え{直|なお}します。スウェーデンでは{長|なが}くいてもいいけれど、{主人|しゅじん}が{疲|つか}れたら{帰|かえ}るべきだと{気|き}づきました。'),
 ])
conv = ('Ni pratar om artighet när man är gäst och när man säger nej.',
 ['Känner du dig ofta tvungen att tacka ja? När?', 'Hur länge stannar man på en middag hos någon i Japan?',
  'Hur säger man att man vill bryta upp på ett artigt sätt?', 'Vad säger man på japanska när någon tackar en?'])
v2(155, 'artighet-som-gast', 'Artighet som gäst', 'お{客|きゃく}としてのマナー',
   'Lär dig säga nej på ett vänligt sätt, svara när någon tackar och veta när det är dags att gå hem från en middag.',
   '{優|やさ}しく{断|ことわ}ったり、お{礼|れい}に{答|こた}えたりでき、{食事|しょくじ}に{招|まね}かれたときにいつ{帰|かえ}ればいいかがわかるようになります。',
   'B2', reading, conv, tags=['artighet', 'samtal', 'gäster'])
