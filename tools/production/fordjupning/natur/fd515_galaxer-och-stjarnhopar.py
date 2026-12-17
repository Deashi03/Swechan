import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.öppen-stjärnhop.1',
    defSv='En stjärnhop med några hundra eller tusen unga stjärnor som inte ligger särskilt tätt.',
    examples=[{'sv': 'Sjustjärnorna är en öppen stjärnhop.', 'ja': 'すばるは{散開星団|さんかいせいだん}です。'},
              {'sv': 'I en öppen stjärnhop är avståndet mellan stjärnorna ganska stort.', 'ja': '{散開星団|さんかいせいだん}では、{星|ほし}と{星|ほし}の{間|あいだ}がわりと{離|はな}れています。'}],
    explanation={'sv': 'En öppen stjärnhop har ingen tydlig form, och stjärnorna ligger inte särskilt tätt. Stjärnorna är unga, ofta bara några miljoner eller hundra miljoner år gamla. Öppna stjärnhopar finns i spiralarmarna i Vintergatan.',
                 'ja': '「öppen stjärnhop」には、はっきりした{形|かたち}がなく、{星|ほし}はあまり{密集|みっしゅう}していません。{星|ほし}は{若|わか}く、{年齢|ねんれい}は{数百万年|すうひゃくまんねん}から{数億年|すうおくねん}ほどです。{天|あま}の{川|がわ}{銀河|ぎんが}の{渦状腕|かじょうわん}の{中|なか}にあります。'})
reading = ('Galaxer och stjärnor i grupp', [
 'Galaxer har olika former. Vår egen galax, Vintergatan, är en spiralgalax: en platt skiva med långa, ljusa armar. En linsformad galax är också platt, men den har inga spiralarmar. Den ser ut ungefär som en lins i ett par glasögon. En irreguljär galax har ingen tydlig form alls.',
 'Många galaxer är små. En dvärggalax har mycket färre stjärnor än Vintergatan. De två Magellanska molnen, som man kan se från södra halvklotet, är dvärggalaxer som kretsar runt vår galax. Galaxer ligger sällan ensamma. En galaxhop är en grupp med hundratals eller tusentals galaxer som hålls ihop av tyngdkraften.',
 'Ibland kommer två galaxer så nära varandra att de krockar och smälter samman till en enda, större galax. Det kommer att hända med Vintergatan och Andromedagalaxen om några miljarder år. Stjärnorna krockar nästan aldrig, eftersom avstånden mellan dem är så stora.',
 'Inne i en galax finns det också grupper av stjärnor. En stjärnhop är en grupp stjärnor som har bildats ungefär samtidigt och hör ihop. Sjustjärnorna är en öppen stjärnhop med unga stjärnor som inte ligger särskilt tätt. En klotformig stjärnhop är mycket större och ser ut som en boll av hundratusentals gamla stjärnor.',
 'Många stjärnor lever i par. En dubbelstjärna består av två stjärnor som ligger mycket nära varandra på himlen och ofta kretsar runt varandra. Stjärnor föds i en nebulosa, ett stort moln av gas och stoft. Orionnebulosan kan man se en klar vinternatt, som en liten ljus fläck under Orions bälte.'],
 [ch('q1', 'detail', 'Vad skiljer en linsformad galax från en spiralgalax?', ['Den har inga spiralarmar', 'Den är inte platt', 'Den har ingen tydlig form', 'Den har inga stjärnor'],
     'En linsformad galax är också platt, men den har inga spiralarmar.', 'レンズ{状銀河|じょうぎんが}も{平|たい}らですが、{渦巻|うずま}きの{腕|うで}はありません。'),
  tf('q2', 'detail', 'De Magellanska molnen är dvärggalaxer.', True,
     'De två Magellanska molnen, som man kan se från södra halvklotet, är dvärggalaxer som kretsar runt vår galax.', 'マゼラン{雲|うん}は{天|あま}の{川|がわ}{銀河|ぎんが}のまわりを{回|まわ}る{矮小銀河|わいしょうぎんが}です。'),
  tf('q3', 'inference', 'När två galaxer smälter samman krockar de flesta stjärnorna med varandra.', False,
     'Stjärnorna krockar nästan aldrig, eftersom avstånden mellan dem är så stora.', '{星|ほし}どうしの{距離|きょり}がとても{大|おお}きいので、{星|ほし}はほとんどぶつかりません。'),
  ch('q4', 'usage', 'Vilken sorts stjärnhop består av hundratusentals gamla stjärnor?', ['En klotformig stjärnhop', 'En öppen stjärnhop', 'En dubbelstjärna', 'En nebulosa'],
     'En klotformig stjärnhop är mycket större och ser ut som en boll av hundratusentals gamla stjärnor.', '{球状星団|きゅうじょうせいだん}は{何十万|なんじゅうまん}もの{古|ふる}い{星|ほし}が{集|あつ}まった、ボールのような{星団|せいだん}です。'),
  ch('q5', 'detail', 'Var föds stjärnor?', ['I en nebulosa', 'I en klotformig stjärnhop', 'I en dubbelstjärna', 'Mellan två galaxhopar'],
     'Stjärnor föds i en nebulosa, ett stort moln av gas och stoft.', '{星|ほし}はガスとちりの{大|おお}きな{雲|くも}、{星雲|せいうん}の{中|なか}で{生|う}まれます。')])
conv = ('Ni pratar om vad man kan se på natthimlen och om galaxernas framtid.',
 ['Har du sett Sjustjärnorna eller Vintergatan på himlen? Var?', 'Vad tänker du när du hör att Vintergatan och Andromedagalaxen ska smälta samman?',
  'Varför tror du att många stjärnor lever i par?', 'Vad heter Sjustjärnorna på japanska, och finns det berättelser om dem?'])
fd(515, 'galaxer-och-stjarnhopar', 'Galaxer och stjärnhopar', '{銀河|ぎんが}と{星団|せいだん}',
   'Lär dig beskriva galaxers olika former och hur galaxer och stjärnor bildar grupper, och förklara var stjärnor föds.',
   '{銀河|ぎんが}のさまざまな{形|かたち}と、{銀河|ぎんが}や{星|ほし}がどのように{集|あつ}まりをつくるかを{説明|せつめい}し、{星|ほし}がどこで{生|う}まれるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'galaxer'])
