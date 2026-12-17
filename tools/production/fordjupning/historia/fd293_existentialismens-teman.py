import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Frihet, val och det absurda', [
 'Existentialismen var en riktning inom filosofin som blev mycket populär i Paris efter andra världskriget. Den handlar om existentiella frågor: Varför finns jag? Hur ska jag leva? Vad betyder det att jag en gång ska dö?',
 'Jean-Paul Sartres mest kända tanke är att existensen föregår essensen. En kniv görs för att skära, så dess väsen finns innan kniven finns. Men människan föds utan något sådant syfte. Hon finns till först, och sedan måste hon skapa sig själv genom sina val. Därför sa Sartre att människan är dömd till frihet. Vi kan inte låta bli att välja, för även att inte välja är ett val.',
 'Varje dag står vi inför små och stora vägval. Att vara fri är alltså inte bara en gåva utan också ett tungt ansvar. Många försöker fly från det ansvaret. De säger att de bara gör som alla andra eller att de inte har något val. Sartre kallade det att leva i ond tro. Den som i stället tar ansvar för sina val lever ett autentiskt liv.',
 'Albert Camus skrev om det absurda. Det uppstår när människan söker mening i en värld som inte ger något svar. Camus använde den grekiska myten om Sisyfos, som måste rulla en sten uppför ett berg. Varje gång rullar stenen ner igen. I dag säger vi sisyfosarbete om en uppgift som aldrig blir klar.',
 'Men Camus menade inte att man ska ge upp. Svaret på det absurda är revolt: att leva vidare med öppna ögon och ändå säga ja till livet. Hans bok slutar med en känd mening: man måste tänka sig Sisyfos lycklig.',
 ], [
  ch('q1', 'usage', 'Vad menade Sartre med att existensen föregår essensen?', ['Människan finns först och bestämmer sedan själv vad hon är', 'Människan föds med ett bestämt syfte', 'En kniv har inget väsen', 'Döden kommer före livet'],
     'Hon finns till först, och sedan måste hon skapa sig själv genom sina val.', '{人間|にんげん}はまず{存在|そんざい}し、それから{自分|じぶん}の{選択|せんたく}によって{自分|じぶん}をつくらなければなりません。'),
  tf('q2', 'detail', 'Enligt Sartre kan man välja att inte välja och då slippa ansvar.', False,
     'Vi kan inte låta bli att välja, för även att inte välja är ett val.', '{選|えら}ばないことも{一|ひと}つの{選択|せんたく}なので、{私|わたし}たちは{選|えら}ぶことから{逃|に}げられません。'),
  ch('q3', 'usage', 'Vad kallade Sartre det när man säger att man inte har något val?', ['Att leva i ond tro', 'Att leva autentiskt', 'Det absurda', 'Revolt'],
     'Sartre kallade det att leva i ond tro.', 'サルトルはそれを{自己欺瞞|じこぎまん}の{中|なか}に{生|い}きることと{呼|よ}びました。'),
  ch('q4', 'detail', 'Vad måste Sisyfos göra i myten?', ['Rulla en sten uppför ett berg', 'Bygga ett hus', 'Välja mellan två vägar', 'Skriva en bok'],
     'Camus använde den grekiska myten om Sisyfos, som måste rulla en sten uppför ett berg.', 'シーシュポスは{岩|いわ}を{山|やま}の{上|うえ}まで{転|ころ}がして{運|はこ}ばなければなりません。'),
  tf('q5', 'inference', 'Camus menade att man ska ge upp när livet saknar mening.', False,
     'Men Camus menade inte att man ska ge upp.', 'カミュは、あきらめるべきだとは{考|かんが}えていませんでした。'),
 ])
conv = ('Ni pratar om frihet, ansvar och mening.',
 ['Håller du med Sartre om att vi är dömda till frihet?', 'Har du stått inför ett svårt vägval? Hur valde du?', 'Vad gör du i din vardag som känns som ett sisyfosarbete?', 'Vad betyder det för dig att leva ett autentiskt liv?'])
fd(293, 'existentialismens-teman', 'Existentialismens teman', '{実存主義|じつぞんしゅぎ}のテーマ',
   'Lär dig berätta om existentialismens viktigaste tankar hos Sartre och Camus, om frihet, ansvar och det absurda. Du kan också diskutera på svenska vad det betyder att leva ett äkta liv.',
   'サルトルとカミュの{実存主義|じつぞんしゅぎ}のおもな{考|かんが}え、つまり{自由|じゆう}・{責任|せきにん}・{不条理|ふじょうり}について{説明|せつめい}できるようになります。また、{自分|じぶん}らしく{生|い}きるとはどういうことかを、スウェーデン{語|ご}で{議論|ぎろん}できるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi'])
