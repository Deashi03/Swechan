import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.motsatt-tal.1', explanation={
    'sv': 'Två tal är motsatta tal om de ligger lika långt från noll, men på var sin sida av nollan på tallinjen. 5 och −5 är motsatta tal. Om man lägger ihop två motsatta tal får man alltid noll. Det motsatta talet till noll är noll.',
    'ja': '{数直線|すうちょくせん}の{上|うえ}で、0から{同|おな}じ{距離|きょり}にあり、0をはさんで{反対側|はんたいがわ}にある2つの{数|かず}を「motsatta tal（{反数|はんすう}）」と{言|い}います。5と−5は{互|たが}いに{反数|はんすう}です。{反数|はんすう}どうしを{足|た}すと、いつも0になります。0の{反数|はんすう}は0です。'})
fix('s.absolutbelopp.1', explanation={
    'sv': 'Absolutbeloppet visar hur långt från noll ett tal ligger på tallinjen. Det är aldrig negativt. Absolutbeloppet av 8 är 8, och absolutbeloppet av −8 är också 8. Man skriver det med två raka streck: |−8| = 8. Ordet används mest i skolan och i matematik.',
    'ja': '{絶対値|ぜったいち}は、{数直線|すうちょくせん}の{上|うえ}で、その{数|かず}が0からどれだけ{離|はな}れているかを{表|あらわ}します。{負|ふ}の{数|かず}になることはありません。8の{絶対値|ぜったいち}は8で、−8の{絶対値|ぜったいち}も8です。{数|かず}を2{本|ほん}の{縦線|たてせん}ではさんで{書|か}きます。{主|おも}に{学校|がっこう}や{数学|すうがく}で{使|つか}う{言葉|ことば}です。'})
# fryspunkt kommer före sjunka i modulen
fix('s.fryspunkt.1', examples=[
    {'sv': 'Temperaturen ligger runt fryspunkten.', 'ja': '{気温|きおん}は{氷点|ひょうてん}あたりです。'},
    {'sv': 'I natt går temperaturen under fryspunkten.', 'ja': '{今夜|こんや}は{気温|きおん}が{氷点下|ひょうてんか}になります。'}])
# s.sjunka.2 (från m.soffor-och-fatoljer): förklaringen utan stiga
fix('s.sjunka.2', explanation={
    'sv': 'Här betyder sjunka att ett pris eller en siffra blir lägre. Motsatsen är öka. Man säger till exempel att priset har sjunkit med tio procent.',
    'ja': 'ここでの「sjunka」は、{値段|ねだん}や{数字|すうじ}が{低|ひく}くなることです。{反対|はんたい}は「öka（{増|ふ}える）」です。たとえば「{値段|ねだん}が10パーセント{下|さ}がった」のように{言|い}います。'})
# s.havsnivå.1 (från m.inlandsisar): förklaringen utan höjder och glaciärer
fix('s.havsnivå.1', explanation={
    'sv': 'Havsnivån är hur högt havets yta ligger. Man mäter hur högt en plats på land ligger från havsnivån, så ett berg kan vara 2 000 meter över havet. När inlandsisar smälter rinner mer vatten ut i haven, och havsnivån blir högre. Det kan bli ett problem för städer vid kusten.',
    'ja': '「havsnivå（{海面|かいめん}）」は、{海|うみ}の{表面|ひょうめん}の{高|たか}さです。{陸|りく}の{高|たか}さは{海面|かいめん}から{測|はか}るので、「{海抜|かいばつ}2000メートルの{山|やま}」のように{言|い}います。{氷床|ひょうしょう}が{解|と}けると{海|うみ}に{流|なが}れこむ{水|みず}が{増|ふ}え、{海面|かいめん}が{上|あ}がります。{海岸|かいがん}の{町|まち}にとって{問題|もんだい}になることがあります。'})
reading = ('Plus och minus i vardagen', [
 'Ett tal kan ha ett tecken framför sig. Ett minustecken visar att talet är negativt, som i −4. Ett plustecken visar att talet är positivt, som i +4. Men oftast skriver man inte plustecknet: 4 och +4 är samma tal.',
 'På tallinjen ligger −4 och 4 lika långt från noll, men på var sin sida. Därför är de motsatta tal. Om man lägger ihop två motsatta tal, får man alltid noll. Talen −4 och 4 har också samma absolutbelopp, nämligen 4. Absolutbeloppet visar bara hur långt från noll ett tal ligger. Därför är det aldrig negativt.',
 'Negativa tal ser man ofta på en termometer. Noll grader är fryspunkten, där vatten blir is. Över fryspunkten har vi plusgrader, och under den har vi minusgrader. När termometern visar −5, säger man att det är fem minusgrader.',
 'Om temperaturen sjunker från 3 till −2 grader, har den sjunkit fem grader. Man räknar först tre grader ner till noll och sedan två grader till. Det är lätt att göra fel här, om man glömmer att man går under noll.',
 'Man mäter hur högt en plats ligger från havsnivån. Ett berg kan ligga 2 000 meter över havsnivån, och det är ett positivt tal. Men vissa platser på jorden ligger lägre än havet. Då skriver man ett minustecken, till exempel −20 meter.'],
 [ch('q1', 'detail', 'Vilket tal är det motsatta talet till 4?', ['−4', '4', '0', '14'],
     'På tallinjen ligger −4 och 4 lika långt från noll, men på var sin sida.', '{数直線|すうちょくせん}で、−4と4は0から{同|おな}じ{距離|きょり}にあり、0をはさんで{反対側|はんたいがわ}にあります。'),
  tf('q2', 'detail', 'Absolutbeloppet av ett tal kan vara negativt.', False,
     'Därför är det aldrig negativt.', '{絶対値|ぜったいち}は0からどれだけ{離|はな}れているかだけを{表|あらわ}すので、{負|ふ}の{数|かず}にはなりません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det är −8 grader ute, alltså åtta …”', ['minusgrader', 'plusgrader', 'plustecken', 'minustecken'],
     'När termometern visar −5, säger man att det är fem minusgrader.', '0{度|ど}より{低|ひく}い{気温|きおん}は「minusgrader」と{言|い}います。'),
  ch('q4', 'inference', 'Temperaturen sjunker från 4 till −1 grader. Hur många grader har den sjunkit?', ['5', '3', '4', '1'],
     'Om temperaturen sjunker från 3 till −2 grader, har den sjunkit fem grader.', '4{度|ど}から0{度|ど}まで4{度|ど}、さらに−1{度|ど}まで1{度|ど}{下|さ}がるので、{合|あ}わせて5{度|ど}です。'),
  tf('q5', 'inference', 'En plats som ligger lägre än havet får ett minustecken framför talet.', True,
     'Då skriver man ett minustecken, till exempel −20 meter.', '{海面|かいめん}より{低|ひく}い{場所|ばしょ}は、−20メートルのようにマイナス{記号|きごう}をつけて{書|か}きます。')])
conv = ('Ni pratar om var man ser plus och minus i vardagen, till exempel i väderleken och på kartor.',
 ['Hur kallt och hur varmt brukar det bli där du bor?', 'Hur säger man −5 grader på japanska, och hur säger man det på svenska?',
  'Var annars än på en termometer ser man negativa tal?', 'Varför är det viktigt att veta hur högt en stad ligger över havet?'])
gk(16, 'plus-och-minus-i-vardagen', 'Plus och minus i vardagen', '{日常|にちじょう}の{中|なか}のプラスとマイナス',
   'Lär dig läsa och förklara tecknen plus och minus, jämföra tal på var sin sida av noll och använda negativa tal om temperatur och höjd över havet.',
   'プラスとマイナスの{記号|きごう}を{読|よ}んで{説明|せつめい}し、0をはさんだ{数|かず}を{比|くら}べ、{気温|きおん}や{海抜|かいばつ}について{負|ふ}の{数|かず}を{使|つか}えるようになります。',
   'B1', reading, conv, tags=['matematik', 'tal'])
