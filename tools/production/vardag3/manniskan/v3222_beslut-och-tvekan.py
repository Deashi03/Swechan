import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ett jobb i Umeå', [
 'Oskar har fått ett erbjudande om ett nytt jobb i Umeå. Lönen är bättre, och jobbet är intressant. Men han bor i Stockholm med sin sambo Lisa, och alla hans vänner finns där. Han har aldrig behövt stå i valet och kvalet om något så stort förut.',
 'Oskar har alltid varit velig. Han kan inte ens välja mat på en restaurang. I en vecka velar han fram och tillbaka. På morgonen vill han flytta, på kvällen vill han stanna. – Du är så obeslutsam, säger Lisa och ler.',
 'Lisa är mer beslutsam. – Vad säger din magkänsla? frågar hon. Oskar vet inte. Han föreslår att de ska singla slant. – Nej, säger Lisa. Ett så stort beslut kan inte ett mynt fatta åt dig.',
 'Oskar ringer chefen i Umeå och säger att han vill sova på saken en natt till. På natten tänker han på allt: på skogen och lugnet i norr, på Lisa och vännerna i Stockholm.',
 'På morgonen känner han ingen tvekan längre. Han vill pröva. – Jag har bestämt mig, säger han till Lisa. Hon kramar honom. – Bra att du kunde fatta ett beslut till slut. Jag följer med!',
 ], [
  ch('q1', 'detail', 'Varför står Oskar i valet och kvalet?', ['Han har fått ett jobb i Umeå men vill inte lämna Stockholm.', 'Han vet inte vilken mat han ska välja.', 'Han ska köpa en ny bil.', 'Han har förlorat sitt jobb.'],
     'Men han bor i Stockholm med sin sambo Lisa, och alla hans vänner finns där.', 'ウメオの{仕事|しごと}はよいのですが、ストックホルムにはサンボのリサと{友達|ともだち}がいるからです。'),
  ch('q2', 'usage', 'Vad betyder det att Oskar velar?', ['Han byter åsikt fram och tillbaka.', 'Han är mycket säker.', 'Han är arg på Lisa.', 'Han sover dåligt.'],
     'På morgonen vill han flytta, på kvällen vill han stanna.', '「vela」は、{決|き}められずに{意見|いけん}が{行|い}ったり{来|き}たりすることです。'),
  tf('q3', 'detail', 'Lisa tycker att de ska singla slant.', False,
     '– Nej, säger Lisa.', 'コインで{決|き}めようと{言|い}ったのはオスカルで、リサは{反対|はんたい}しました。'),
  tf('q4', 'detail', 'Oskar vill vänta en natt innan han svarar.', True,
     'Oskar ringer chefen i Umeå och säger att han vill sova på saken en natt till.', 'もうひと{晩考|ばんかんが}えたいと{伝|つた}えました。'),
  ch('q5', 'inference', 'Vad bestämmer Oskar till slut?', ['Att ta jobbet i Umeå', 'Att stanna i Stockholm', 'Att byta yrke', 'Att låta Lisa bestämma'],
     'Han vill pröva.', '{新|あたら}しい{仕事|しごと}を{試|ため}してみることにしました。リサも{一緒|いっしょ}に{行|い}きます。'),
 ])
conv = ('Ni pratar om att fatta beslut och om att tveka.',
 ['Är du velig eller beslutsam?', 'Litar du på din magkänsla? När?', 'Vilket stort beslut har du fattat i livet?', 'Har du någon gång singlat slant om något viktigt?'])
v3(222, 'beslut-och-tvekan', 'Beslut och tvekan', '{決断|けつだん}とためらい',
   'Lär dig beskriva hur det känns när man har svårt att välja, hur olika människor fattar beslut och hur man säger att man behöver mer tid.',
   '{選|えら}ぶのが{難|むずか}しいときの{気持|きも}ち、{人|ひと}によって{違|ちが}う{決|き}め{方|かた}、もっと{時間|じかん}が{必要|ひつよう}だと{伝|つた}える{言|い}い{方|かた}を{表現|ひょうげん}できるようになります。',
   'B2', reading, conv, tags=['beslut', 'tankar', 'människan'])
