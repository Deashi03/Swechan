import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Nytt soprum på gården', [
 'Till alla som bor på Björkvägen! Från och med nästa månad har vi ett nytt soprum på gården. Nu kan alla källsortera nära hemmet, och ni behöver inte längre gå till återvinningsstationen vid affären.',
 'I soprummet finns olika tunnor: en för plastförpackningar, en för pappersförpackningar, en för glasförpackningar och en för metallförpackningar. Se till att förpackningarna är tomma och rena. Gör pappersförpackningarna platta, så blir det mer plats.',
 'Matavfallet lägger ni i en matavfallspåse. Påsarna får ni gratis av kommunen. Den fulla påsen lägger ni i den bruna soptunnan.',
 'Sopbilen kommer på onsdagar. Ställ inga saker framför dörren till soprummet, för då kan personalen från renhållningen inte komma in.',
 'Stora saker, som möbler, och farligt avfall, som färg och batterier, får inte stå i soprummet. Dem kör ni själva till återvinningscentralen. Har ni frågor kan ni mejla oss. Hälsningar, styrelsen'],
 [ch('q1', 'detail', 'Vad är nytt för dem som bor på Björkvägen?', ['De har fått ett soprum på gården.', 'Sopbilen kommer två gånger i veckan.', 'De måste köpa matavfallspåsar.', 'Återvinningscentralen har flyttat.'],
     'Från och med nästa månad har vi ett nytt soprum på gården.', '{来月|らいげつ}から、{中庭|なかにわ}に{新|あたら}しいごみ{置|お}き{場|ば}ができます。'),
  tf('q2', 'detail', 'Man måste betala för matavfallspåsarna.', False,
     'Påsarna får ni gratis av kommunen.', '{生|なま}ごみ{用|よう}の{袋|ふくろ}は{自治体|じちたい}から{無料|むりょう}でもらえます。'),
  ch('q3', 'usage', 'Var ska en tom burk från tomater ligga?', ['Bland metallförpackningarna', 'Bland glasförpackningarna', 'I matavfallspåsen', 'På återvinningscentralen'],
     'I soprummet finns olika tunnor: en för plastförpackningar, en för pappersförpackningar, en för glasförpackningar och en för metallförpackningar.', 'トマトの{缶|かん}は{金属|きんぞく}なので、{金属|きんぞく}の{容器|ようき}のごみ{箱|ばこ}に{入|い}れます。'),
  tf('q4', 'inference', 'Personalen från renhållningen behöver komma in i soprummet på onsdagar.', True,
     'Ställ inga saker framför dörren till soprummet, för då kan personalen från renhållningen inte komma in.', 'ごみ{収集車|しゅうしゅうしゃ}は{水曜日|すいようび}に{来|く}るので、その{日|ひ}は{清掃|せいそう}の{職員|しょくいん}がごみ{置|お}き{場|ば}に{入|はい}る{必要|ひつよう}があります。'),
  ch('q5', 'usage', 'Vad gör man med en gammal soffa?', ['Kör den till återvinningscentralen', 'Ställer den i soprummet', 'Lägger den i soptunnan', 'Ställer den framför dörren'],
     'Dem kör ni själva till återvinningscentralen.', '{家具|かぐ}のような{大|おお}きなものは、{自分|じぶん}でリサイクルセンターに{運|はこ}びます。')])
conv = ('Du pratar med en ny granne om hur man sorterar sopor där ni bor.',
 ['Hur källsorterar du hemma? Var har du de olika påsarna?', 'Vilka förpackningar är svårast att veta var man ska slänga?',
  'Har du varit på en återvinningscentral? Vad lämnade du där?', 'Hur skiljer sig sortering av sopor i Sverige och i Japan?'])
v4(76, 'sophamtning-och-atervinning', 'Sophämtning och återvinning', 'ごみ{収集|しゅうしゅう}とリサイクル',
   'Lär dig förstå hur man sorterar sopor där man bor och vart man ska med stora saker.',
   '{住|す}んでいる{所|ところ}でのごみの{分|わ}け{方|かた}と、{大|おお}きなものをどこへ{持|も}っていけばいいかがわかるようになります。',
   'B1', reading, conv, tags=['samhälle', 'sopor', 'återvinning'])
