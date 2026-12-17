import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Kören i kyrkan', [
 'Yuki har börjat sjunga i en kör i Lund. Kören övar varje onsdag i en kyrka. Organisten, Per, spelar piano till kören när de övar och orgel när de har konsert.',
 'En kväll visar Per kyrkans orgel. Den har tre klaviaturer för händerna och en rad pedaler för fötterna. – Orgeln är det största klaverinstrumentet, säger han. Den har tusentals pipor.',
 'I kyrkans stora rum står också en gammal flygel. Per lyfter upp locket. – Inne i flygeln finns strängar, berättar han. När man trycker på en tangent slår en liten hammare på en sträng. Yuki trycker på en tangent. Ljudet är varmt och vackert.',
 'Före konserten i december kommer en man och stämmer flygeln. Per lägger fram noterna och skruvar upp pianopallen. På konserten spelar han och en ung pianist på samma flygel, med fyra händer.',
 'Efter konserten bjuder kören på kaffe. En gammal man tar fram ett dragspel och spelar julsånger. Alla sjunger med, även Yuki.',
 ], [
 ch('q1', 'detail', 'Vad gör Per när kören övar?', ['Han spelar piano till kören', 'Han spelar dragspel', 'Han stämmer flygeln', 'Han sjunger i kören'],
    'Organisten, Per, spelar piano till kören när de övar och orgel när de har konsert.', '{練習|れんしゅう}のときは、ピアノで{合唱団|がっしょうだん}の{伴奏|ばんそう}をします。'),
 ch('q2', 'detail', 'Vad har orgeln för fötterna?', ['En rad pedaler', 'Tre klaviaturer', 'En pianopall', 'Tusentals pipor'],
    'Den har tre klaviaturer för händerna och en rad pedaler för fötterna.', '{足|あし}で{弾|ひ}くペダルが{並|なら}んでいます。'),
 ch('q3', 'usage', 'Varför kan Per kalla orgeln ett klaverinstrument?', ['Den har tangenter', 'Den har strängar', 'Den står i en kyrka', 'Den är mycket gammal'],
    'Den har tre klaviaturer för händerna och en rad pedaler för fötterna.', 'オルガンには{手|て}で{弾|ひ}く{鍵盤|けんばん}があるので、{鍵盤楽器|けんばんがっき}です。'),
 tf('q4', 'detail', 'Någon stämmer flygeln före konserten i december.', True,
    'Före konserten i december kommer en man och stämmer flygeln.', '12{月|がつ}のコンサートの{前|まえ}に、{男|おとこ}の{人|ひと}が{来|き}てグランドピアノを{調律|ちょうりつ}します。'),
 tf('q5', 'inference', 'Per och den unga pianisten spelar samtidigt på konserten.', True,
    'På konserten spelar han och en ung pianist på samma flygel, med fyra händer.', '{二人|ふたり}で{一台|いちだい}のグランドピアノを{連弾|れんだん}するので、{同時|どうじ}に{弾|ひ}いています。'),
 ])
conv = ('Ni pratar om piano, orgel och andra klaverinstrument.',
 ['Har du spelat piano någon gång?', 'Har du hört en stor orgel i en kyrka?', 'Vilket klaverinstrument skulle du vilja lära dig?', 'Har du sett någon spela fyrhändigt?'])
v3(134, 'klaverinstrument', 'Klaverinstrument', '{鍵盤楽器|けんばんがっき}',
   'Du lär dig att prata om piano, orgel och andra instrument med tangenter: vad delarna heter, vad som skiljer instrumenten åt och vad pianisten och organisten gör, till exempel när de ackompanjerar en kör.',
   'ピアノやオルガンなど、{鍵盤|けんばん}のある{楽器|がっき}について{話|はな}せるようになります。{各部|かくぶ}の{名前|なまえ}、{楽器|がっき}の{違|ちが}い、そして{合唱団|がっしょうだん}の{伴奏|ばんそう}など、ピアニストやオルガン{奏者|そうしゃ}の{仕事|しごと}を{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'instrument', 'kultur'])
