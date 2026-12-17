import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Hem från Osaka', [
 'Saki har hälsat på sin familj i Osaka och ska tillbaka till Stockholm. Det finns inget direktflyg, så planet mellanlandar i Helsingfors. Flygtiden till Helsingfors är lång, och hon försöker sova så mycket hon kan.',
 'I Helsingfors har hon två timmar på sig. Hon går runt i taxfreen och köper choklad till sina kollegor. Sedan tar hon ett kort flyg vidare, och klockan sju på kvällen landar planet på Arlanda.',
 'Hon ska inte hem direkt. Nästa dag har hon ett möte med jobbet i Visby, så hon tar ett sista flyg dit samma kväll. Firman har bokat ett hotell vid vattnet. När hon öppnar dörren till rummet ser hon att det har havsutsikt.',
 'Saki är hungrig men alldeles för trött för att gå ut. Hon beställer en smörgås och te via rumsservice. I minibaren finns läsk och nötter, men allt är dyrt, så hon låter det vara.',
 'Innan hon lägger sig hänger hon skylten ”Stör ej” på dörren. Hon tänker på när hon var student och bodde på vandrarhem, i ett rum med sex sängar. – Det här är bättre, tänker hon och somnar direkt.',
 ], [
  ch('q1', 'detail', 'Var mellanlandar Sakis plan?', ['I Helsingfors', 'I Stockholm', 'I Visby', 'I Tokyo'],
     'Det finns inget direktflyg, så planet mellanlandar i Helsingfors.', '{直行便|ちょっこうびん}がないので、ヘルシンキを{経由|けいゆ}します。'),
  ch('q2', 'detail', 'Vad köper Saki i taxfreen?', ['Choklad till sina kollegor', 'Parfym till sin mamma', 'Läsk och nötter', 'En bok'],
     'Hon går runt i taxfreen och köper choklad till sina kollegor.', 'サキは{免税店|めんぜいてん}で{同僚|どうりょう}へのチョコレートを{買|か}います。'),
  tf('q3', 'detail', 'Saki kan se havet från hotellrummet.', True,
     'När hon öppnar dörren till rummet ser hon att det har havsutsikt.', '{部屋|へや}は{海|うみ}が{見|み}える{部屋|へや}です。'),
  ch('q4', 'inference', 'Varför tar Saki inget ur minibaren?', ['Det är för dyrt.', 'Den är tom.', 'Hon är inte hungrig.', 'Den är låst.'],
     'I minibaren finns läsk och nötter, men allt är dyrt, så hon låter det vara.', 'ミニバーのものは{高|たか}いので、サキは{手|て}をつけません。'),
  tf('q5', 'usage', 'Saki hänger ”Stör ej” på dörren för att få städat i rummet.', False,
     'Innan hon lägger sig hänger hon skylten ”Stör ej” på dörren.', '「Stör ej」は、{誰|だれ}にも{邪魔|じゃま}されたくないときにかける{札|ふだ}です。'),
 ])
conv = ('Ni pratar om att flyga och bo på resor.',
 ['Flyger du hellre direktflyg, även om det är dyrare?', 'Vad gör du när du mellanlandar?', 'Har du bott på vandrarhem? Hur var det?', 'Vad är viktigt för dig på ett hotell?'])
v3(266, 'flyga-och-bo-pa-resan', 'Flyga och bo på resan', '{旅先|たびさき}での{飛行機|ひこうき}と{宿泊|しゅくはく}',
   'Lär dig berätta om en flygresa med mellanlandning och om hur du bor på hotell eller vandrarhem.',
   '{経由便|けいゆびん}での{旅|たび}や、ホテルやユースホステルでの{泊|と}まり{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'hotell'])
