import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('För många prenumerationer', [
 'Erik tittar på kontot och blir förvånad. Varje månad dras det pengar för många olika prenumerationer. Han sätter sig vid köksbordet och skriver en lista.',
 'Familjen har tre streamingtjänster. Den första månaden var kostnadsfri, men sedan kostade de över hundra kronor per månad var. Appen förnyar prenumerationen automatiskt, så man märker inte när man betalar.',
 'De prenumererar också på en matkasse, och Erik har en e-tidning som han läser på bussen. Farfar vill hellre läsa papperstidningen.',
 'Förra året tecknade Aiko en prenumeration på en tidning: tre månader för en krona. Det var ett lockerbjudande. Nu har månadskostnaden blivit mycket högre, och Aiko läser nästan aldrig tidningen.',
 'Erik bestämmer sig för att säga upp två streamingtjänster. Det är lätt – han trycker på en knapp i appen. Men uppsägningstiden är en månad.',
 'Han får också många nyhetsbrev från butiker. – Dem läser jag aldrig, säger han och slutar prenumerera på dem också.'],
 [ch('q1', 'detail', 'Hur många streamingtjänster har familjen?', ['Tre', 'En', 'Två', 'Fyra'],
     'Familjen har tre streamingtjänster.', '{家族|かぞく}は{配信|はいしん}サービスを{三|みっ}つ{使|つか}っています。'),
  tf('q2', 'inference', 'Det är lätt att glömma hur mycket man betalar för streamingtjänsterna.', True,
     'Appen förnyar prenumerationen automatiskt, så man märker inte när man betalar.', 'アプリが{自動|じどう}で{更新|こうしん}するので、いつ{払|はら}っているか{気|き}づきにくいです。'),
  tf('q3', 'detail', 'Farfar läser hellre en e-tidning.', False,
     'Farfar vill hellre läsa papperstidningen.', 'おじいさんは{紙|かみ}の{新聞|しんぶん}を{読|よ}むほうが{好|す}きです。'),
  ch('q4', 'usage', 'Varför kallas ”tre månader för en krona” ett lockerbjudande?', ['Det är billigt i början för att få nya kunder.', 'Det är alltid gratis.', 'Det kommer som ett nyhetsbrev.', 'Det kostar lika mycket hela tiden.'],
     'Nu har månadskostnaden blivit mycket högre, och Aiko läser nästan aldrig tidningen.', '{最初|さいしょ}だけとても{安|やす}くして{新|あたら}しいお{客|きゃく}を{集|あつ}め、そのあと{月額料金|げつがくりょうきん}が{高|たか}くなるからです。'),
  tf('q5', 'inference', 'Erik slutar betala för de två tjänsterna direkt.', False,
     'Men uppsägningstiden är en månad.', '{解約|かいやく}してからも、1か{月|げつ}は{払|はら}い{続|つづ}けなければなりません。')])
conv = ('Ni pratar om prenumerationer: vad ni prenumererar på, vad det kostar per månad och om det är lätt att säga upp.',
 ['Vilka prenumerationer har du?', 'Läser du nyheter i en papperstidning eller en e-tidning?',
  'Har du tecknat en prenumeration på grund av ett lockerbjudande?', 'Finns det matkassar i Japan?'])
v3(5, 'prenumerationer', 'Prenumerationer', '{定期|ていき}{購読|こうどく}',
   'Lär dig prata om prenumerationer: hur de börjar och fortsätter, vad de kostar varje månad och hur du säger upp en tjänst som du inte vill ha.',
   '{定期購読|ていきこうどく}について{話|はな}せるようになります。どう{始|はじ}まって{続|つづ}くか、{毎月|まいつき}いくらかかるか、いらないサービスをどう{解約|かいやく}するかを{学|まな}びます。',
   'B1', reading, conv, tags=['handel', 'pengar'])
