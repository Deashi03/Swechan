import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En dag när allt går sönder', [
 'Det börjar redan på morgonen. Aiko gör sig i ordning för jobbet och har bråttom. I köket tappar hon en tallrik, och den går i bitar på golvet. Erik sopar upp skärvorna.',
 'Sedan ska Leo öppna en låda, men handtaget går av. – Vi kan limma ihop det, säger Erik. Leo tejpar ihop sin trasiga bok också.',
 'Mia spelar boll inne och slår sönder en lampa. Samtidigt krånglar datorn, och mitt i tvätten strejkar tvättmaskinen.',
 'Erik ringer en butik. – Vi har inga reservdelar till så gamla maskiner, säger de. Det blir dyrt att laga den.',
 'På jobbet är hissen dessutom ur funktion, så Aiko får gå i trappan till sjätte våningen. Hennes gamla skor är helt utslitna, och hon får ont i fötterna.',
 'På kvällen säger Erik: – Datorn måste jag lämna in och få lagad. I morgon blir en bättre dag.',
 ], [
  ch('q1', 'detail', 'Vad går i bitar på morgonen?', ['En tallrik', 'En lampa', 'En kopp', 'Ett glas'],
     'I köket tappar hon en tallrik, och den går i bitar på golvet.', 'お{皿|さら}が{床|ゆか}でこなごなになります。'),
  ch('q2', 'usage', 'Vad gör Aiko när hon gör sig i ordning?', ['Hon gör sig klar för att gå till jobbet', 'Hon städar köket', 'Hon lagar frukost', 'Hon lagar saker som är trasiga'],
     'Aiko gör sig i ordning för jobbet och har bråttom.', 'アイコは{仕事|しごと}に{行|い}くために{身支度|みじたく}をしています。'),
  tf('q3', 'detail', 'Mia slår sönder en lampa.', True,
     'Mia spelar boll inne och slår sönder en lampa.', 'ミアが{家|いえ}の{中|なか}でボール{遊|あそ}びをして、ランプを{割|わ}りました。'),
  ch('q4', 'detail', 'Varför får Aiko gå i trappan på jobbet?', ['Hissen är ur funktion', 'Hon vill träna', 'Hissen är full', 'Hon har gott om tid'],
     'På jobbet är hissen dessutom ur funktion, så Aiko får gå i trappan till sjätte våningen.', 'エレベーターが{故障中|こしょうちゅう}だからです。'),
  tf('q5', 'inference', 'Det är lätt att laga tvättmaskinen.', False,
     'Det blir dyrt att laga den.', '{部品|ぶひん}がなく、{修理|しゅうり}は{高|たか}くなります。'),
 ])
conv = ('Ni pratar om saker som går sönder: vad som har gått sönder hemma, om ni lagar själva eller lämnar in på lagning.',
 ['Vad gick sönder senast hemma hos dig?', 'Lagar du saker själv, till exempel med lim eller tejp?', 'Har du någon gång slagit sönder något av misstag?', 'Är det vanligt att man lämnar in saker på lagning i Japan?'])
v2(266, 'nar-saker-gar-sonder', 'Något går sönder', '{何|なに}かが{壊|こわ}れる',
   'Lär dig berätta när något går sönder eller slutar fungera, och prata om hur man lagar det själv eller lämnar in det.',
   '{物|もの}が{壊|こわ}れたり{動|うご}かなくなったりしたときにそれを{話|はな}し、{自分|じぶん}で{直|なお}す{方法|ほうほう}や{修理|しゅうり}に{出|だ}すことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'problem'])
