import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.laminat.1', synonyms=[{'senseId': 's.granit.1', 'relation': 'related'}],
    usageNote={'sv': 'Man säger golv av laminat eller en bänkskiva i laminat. Laminat är billigare och lättare än marmor och annan riktig sten.',
    'ja': '「golv av laminat（ラミネートの{床|ゆか}）」「en bänkskiva i laminat（ラミネートの{作業台|さぎょうだい}）」のように{言|い}います。ラミネートは、{大理石|だいりせき}などの{本物|ほんもの}の{石|いし}より{安|やす}くて{軽|かる}いです。'})

reading = ('Ett nytt kök?', [
 'Köket i radhuset är gammalt. Bänkskivan av laminat är repig och fläckig. Aiko och Erik funderar på att bygga om.',
 'De går till en köksaffär. Där finns bänkskivor av trä, marmor och annan sten. – Marmor är vackert, men det blir lätt fläckar, säger säljaren. Andra sorters sten är mycket hårda och värmetåliga.',
 'Erik tycker om trä. – Men trä måste man olja ofta, säger säljaren. Laminat är billigt och lättskött, men man får lätt repor.',
 'Diskbänken ska vara av rostfritt stål, med en stor diskho. Bakom spisen vill Aiko ha vitt kakel. – Det är lätt att torka av, säger hon.',
 'De räknar på priset. Ett helt nytt kök är dyrt. Till slut bestämmer de sig för att bara byta bänkskivan och kaklet.',
 '– Resten får vänta, säger Erik. Köket fungerar ju.',
 ], [
  ch('q1', 'detail', 'Hur ser den gamla bänkskivan ut?', ['Repig och fläckig', 'Ny och fin', 'Av marmor', 'Av sten'],
     'Bänkskivan av laminat är repig och fläckig.', '{古|ふる}い{作業台|さぎょうだい}は{傷|きず}だらけでしみがあります。'),
  ch('q2', 'detail', 'Vad är problemet med marmor, enligt säljaren?', ['Det blir lätt fläckar.', 'Det är inte vackert.', 'Man måste olja det ofta.', 'Det tål inte värme.'],
     '– Marmor är vackert, men det blir lätt fläckar, säger säljaren.', '{大理石|だいりせき}はきれいですが、しみがつきやすいと{言|い}っています。'),
  tf('q3', 'detail', 'Diskbänken ska vara av trä.', False,
     'Diskbänken ska vara av rostfritt stål, med en stor diskho.', '{流|なが}し{台|だい}はステンレスにします。'),
  ch('q4', 'usage', 'Varför vill Aiko ha kakel bakom spisen?', ['Det är lätt att göra rent.', 'Det är billigt.', 'Det är varmt.', 'Det är mjukt.'],
     '– Det är lätt att torka av, säger hon.', 'タイルはふき{取|と}りやすいからです。'),
  tf('q5', 'inference', 'De bygger ett helt nytt kök.', False,
     'Till slut bestämmer de sig för att bara byta bänkskivan och kaklet.', '{全部|ぜんぶ}{新|あたら}しくするのは{高|たか}いので、{作業台|さぎょうだい}とタイルだけ{替|か}えます。'),
 ])
conv = ('Ni pratar om material i köket: trä, sten, stål och laminat, vad som är lättskött, och hur ett japanskt kök ser ut.',
 ['Vilket material har din bänkskiva?', 'Vilket material skulle du välja till ett nytt kök? Varför?', 'Hur ser ett vanligt japanskt kök ut?', 'Vad är viktigast i ett kök: utseende eller att det är lättskött?'])
v2(259, 'koksmaterial-och-ytor', 'Köksmaterial och ytor', '{台所|だいどころ}の{素材|そざい}と{表面|ひょうめん}',
   'Lär dig beskriva material och ytor i ett kök, säga när något är repigt eller fläckigt och jämföra vad som är lätt att sköta.',
   '{台所|だいどころ}の{素材|そざい}や{表面|ひょうめん}を{説明|せつめい}し、{傷|きず}やしみについて{話|はな}し、どれが{手入|てい}れしやすいかを{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['hemmet'])
