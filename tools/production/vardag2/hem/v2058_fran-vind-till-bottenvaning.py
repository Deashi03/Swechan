import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Farmors gamla hus', [
 'Eriks mamma har flyttat till ett äldreboende i stan. Hon bodde i många år i ett gammalt trähus på landet, och nu vill familjen ha det som sommarstuga.',
 'En lördag åker Aiko, Erik, Mia och Leo dit för att se hur det ser ut. På bottenvåningen finns ett stort kök och ett vardagsrum. Där är det en enda röra av gamla tidningar, lådor och kläder.',
 'Mia springer upp till vinden. – Här finns jättegamla leksaker! ropar hon. Leo hittar en dammsugare och tre par skidor i skrubben under trappan.',
 'Erik tittar på väggen mellan köket och vardagsrummet. – Om vi river den här väggen blir det ett stort, ljust rum, säger han. – Det vore praktiskt när vi är många, säger Aiko.',
 'I en hörna av vardagsrummet står farmors gamla stol. Den vill alla ha kvar.',
 'På eftermiddagen dricker de kaffe på verandan. Solen skiner, och det är tyst. – Det blir en fin sommarstuga, säger Erik. Men vi har mycket att göra först.',
 ], [
  ch('q1', 'detail', 'Var bor Eriks mamma nu?', ['På ett äldreboende', 'I sommarstugan', 'Hos Erik och Aiko', 'I ett trähus på landet'],
     'Eriks mamma har flyttat till ett äldreboende i stan.', 'エリックのお{母|かあ}さんは{町|まち}の{老人|ろうじん}ホームに{引|ひ}っ{越|こ}しました。'),
  ch('q2', 'detail', 'Vad hittar Leo i skrubben?', ['En dammsugare och skidor', 'Gamla leksaker', 'Farmors stol', 'Gamla tidningar'],
     'Leo hittar en dammsugare och tre par skidor i skrubben under trappan.', 'レオは{階段下|かいだんした}の{物置|ものおき}で{掃除機|そうじき}とスキー3{組|くみ}を{見|み}つけます。'),
  tf('q3', 'usage', 'Det är snyggt och städat på bottenvåningen.', False,
     'Där är det en enda röra av gamla tidningar, lådor och kläder.', '1{階|かい}は{古|ふる}い{新聞|しんぶん}や{箱|はこ}や{服|ふく}でごちゃごちゃに{散|ち}らかっています。'),
  ch('q4', 'inference', 'Varför vill Erik riva väggen?', ['För att få ett stort, ljust rum', 'För att väggen är trasig', 'För att få ett nytt kök', 'För att sälja huset'],
     '– Om vi river den här väggen blir det ett stort, ljust rum, säger han.', 'その{壁|かべ}を{取|と}り{壊|こわ}せば、{大|おお}きくて{明|あか}るい{部屋|へや}になるからです。'),
  tf('q5', 'detail', 'Familjen dricker kaffe på verandan.', True,
     'På eftermiddagen dricker de kaffe på verandan.', '{午後|ごご}、{家族|かぞく}はベランダでコーヒーを{飲|の}みます。'),
 ])
conv = ('Ni pratar om hus och rum, och om sommarstugor i Sverige och Japan.',
 ['Hur många våningar har huset eller huset där du bor?', 'Har du varit i en svensk sommarstuga? Hur var den?', 'Var har du saker som du inte använder så ofta?', 'Vad skulle du vilja ändra i din bostad?'])
v2(58, 'fran-vind-till-bottenvaning', 'Från vind till bottenvåning', '{屋根裏|やねうら}から1{階|かい}まで',
   'Lär dig prata om rummen och delarna i ett hus, om att ändra ett gammalt hus och om olika sätt att bo i Sverige.',
   '{家|いえ}の{部屋|へや}や{各部分|かくぶぶん}について、{古|ふる}い{家|いえ}を{改装|かいそう}することについて、またスウェーデンでのいろいろな{住|す}み{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'boende', 'hus'])
