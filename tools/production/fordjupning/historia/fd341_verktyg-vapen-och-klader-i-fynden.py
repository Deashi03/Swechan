import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad berättar fynden om vardagen?', [
 'När arkeologer gräver ut en gård från järnåldern hittar de sällan kläder. Tyg och trä försvinner nästan alltid i jorden. Men saker av sten, lera och metall finns ofta kvar, och de kan berätta mycket om hur människor levde.',
 'Nästan alla familjer gjorde sina egna kläder. Först spann man tråd av ull eller lin. Till det använde man en pinne med en sländtrissa, en liten rund skiva av sten eller lera. Sedan vävde man tyg på en vävstol som stod lutad mot väggen. Längst ner hängde vävtyngder som höll trådarna raka. Om ett hus brann ner kan vävtyngderna ligga kvar i en rad på golvet.',
 'Tyget färgade man med växtfärg. Gult och brunt var lätt att få, men blått och rött var dyrare. Av tyget gjorde man bland annat en mantel som man hade över axlarna. Vantar och strumpor gjordes med nålbindning, ett gammalt sätt att arbeta med en enda stor nål.',
 'I jorden hittar man också verktyg. Med en skära skördade man säd, och med ett eldstål och en sten tände man eld. Vapen är vanliga fynd i gravar. Av en sköld av trä finns ofta bara sköldbucklan kvar. En ringbrynja av tusentals små järnringar var mycket dyr, så den hittar man sällan.',
 'Ibland hittar man mynt som ser ut att vara av silver men som är av koppar inuti. De är gjorda av en falskmyntare. Att göra falska pengar har alltid varit ett allvarligt brott, eftersom människor då slutar lita på pengarna.',
 ], [
  ch('q1', 'detail', 'Varför hittar man sällan kläder från järnåldern?', ['Tyg försvinner nästan alltid i jorden', 'Man hade inga kläder', 'Kläderna brändes alltid', 'Arkeologer letar inte efter kläder'],
     'Tyg och trä försvinner nästan alltid i jorden.', '{布|ぬの}や{木|き}は、ほとんどいつも{土|つち}の{中|なか}でなくなってしまいます。'),
  ch('q2', 'usage', 'Vad använde man en sländtrissa till?', ['Att spinna tråd', 'Att tända eld', 'Att skörda säd', 'Att färga tyg'],
     'Till det använde man en pinne med en sländtrissa, en liten rund skiva av sten eller lera.', '{糸|いと}を{紡|つむ}ぐために、{石|いし}や{粘土|ねんど}の{小|ちい}さな{丸|まる}い{円盤|えんばん}、つまり{紡錘車|ぼうすいしゃ}をつけた{棒|ぼう}を{使|つか}いました。'),
  tf('q3', 'inference', 'Vävtyngder kan visa var en vävstol stod i ett hus.', True,
     'Om ett hus brann ner kan vävtyngderna ligga kvar i en rad på golvet.', '{家|いえ}が{焼|や}けても、おもりが{床|ゆか}に{一列|いちれつ}に{残|のこ}っていることがあり、{織機|しょっき}の{場所|ばしょ}がわかります。'),
  tf('q4', 'detail', 'Blå växtfärg var billig och lätt att få.', False,
     'Gult och brunt var lätt att få, men blått och rött var dyrare.', '{黄色|きいろ}や{茶色|ちゃいろ}は{簡単|かんたん}に{作|つく}れましたが、{青|あお}や{赤|あか}は{高価|こうか}でした。'),
  ch('q5', 'inference', 'Varför hittar man sällan ringbrynjor?', ['De var mycket dyra', 'De var gjorda av trä', 'De försvann alltid i jorden', 'Ingen ville ha dem'],
     'En ringbrynja av tusentals små järnringar var mycket dyr, så den hittar man sällan.', '{鎖帷子|くさりかたびら}はとても{高価|こうか}だったので、めったに{見|み}つかりません。'),
 ])
conv = ('Ni pratar om vad gamla fynd kan berätta om människors vardag.',
 ['Vilket av föremålen i texten skulle du helst vilja se på ett museum? Varför?', 'Hur lång tid tror du att det tog att göra en mantel för hand?', 'Vilka saker från vår tid tror du finns kvar i jorden om tusen år?', 'Finns det gamla sätt att göra kläder eller färga tyg i Japan?'])
fd(341, 'verktyg-vapen-och-klader-i-fynden', 'Verktyg, vapen och kläder i fynden', '{出土品|しゅつどひん}に{見|み}る{道具|どうぐ}・{武器|ぶき}・{衣服|いふく}',
   'Lär dig vad föremål av sten, lera och metall kan berätta om hur människor arbetade och klädde sig under järnåldern. Du kan också förklara varför vissa saker sällan finns kvar i jorden.',
   '{石|いし}や{粘土|ねんど}、{金属|きんぞく}の{品|しな}から、{鉄器時代|てっきじだい}の{人々|ひとびと}がどのように{働|はたら}き、どんな{服|ふく}を{着|き}ていたかがわかることを{学|まな}びます。また、なぜある{物|もの}は{土|つち}の{中|なか}にほとんど{残|のこ}らないのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'järnåldern', 'arkeologi'])
