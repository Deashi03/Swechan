import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.offline.1', examples=[{'sv': 'På flyget arbetade jag offline med mina dokument.', 'ja': '{飛行機|ひこうき}の{中|なか}では、オフラインで{書類|しょるい}の{作業|さぎょう}をしました。'}])

reading = ('Kenjis mobil är full', [
 'Kenji tar många bilder av sina barn. En dag kommer ett meddelande: mobilen har inget utrymme kvar. Den har plats för 64 gigabyte, och nästan allt är bilder och filmer.',
 'Först rensar han bort gamla meddelanden, men det räcker inte. En kollega tipsar om att spara bilderna i molnet. Kenji skriver ”spara bilder i molnet” i en sökmotor och läser om olika tjänster. Sedan loggar han in på en av dem och laddar upp alla bilder. Filmerna tar lång tid, eftersom filstorleken är stor.',
 'Tjänsten synkroniserar allt, så att samma filer finns överallt. Nu kan Kenji komma åt bilderna både från mobilen och från datorn. Han gör också en delad mapp för familjen. Där kan hans mamma i Japan titta på bilderna och ladda ner dem som hon vill ha.',
 'På tåget till jobbet har Kenji ingen uppkoppling. Men han har sparat några dokument så att han kan läsa dem offline. När han kommer fram synkroniseras ändringarna.',
 'Efter ett halvår är de gratis gigabyten slut, och Kenji börjar betala för mer plats. Det känns bra att ha en säkerhetskopia av allt. När han tappar mobilen i sjön i juli kan han hämta tillbaka alla bilder till sin nya mobil.',
 ], [
  ch('q1', 'inference', 'Varför måste Kenji göra något med sina bilder?', ['Mobilen har inget utrymme kvar.', 'Mobilen är trasig.', 'Bilderna är för suddiga.', 'Hans mamma vill ha bilderna.'],
     'En dag kommer ett meddelande: mobilen har inget utrymme kvar.', 'スマホの{空|あ}き{容量|ようりょう}がなくなった、というメッセージが{来|き}ます。'),
  ch('q2', 'detail', 'Vad kan Kenjis mamma göra i den delade mappen?', ['Titta på bilderna och ladda ner dem', 'Ta nya bilder', 'Betala för mer plats', 'Radera Kenjis filer'],
     'Där kan hans mamma i Japan titta på bilderna och ladda ner dem som hon vill ha.', 'お{母|かあ}さんは{写真|しゃしん}を{見|み}て、{欲|ほ}しいものをダウンロードできます。'),
  ch('q3', 'usage', 'Hur kan Kenji läsa dokument på tåget?', ['Han har sparat dem så att han kan läsa dem offline.', 'Han använder tågets uppkoppling.', 'Han skriver ut dem hemma.', 'Han ringer till en kollega.'],
     'Men han har sparat några dokument så att han kan läsa dem offline.', 'インターネットがなくても{読|よ}めるように、{書類|しょるい}を{保存|ほぞん}しておきました。'),
  tf('q4', 'detail', 'Kenji betalar för att få mer plats i molnet.', True,
     'Efter ett halvår är de gratis gigabyten slut, och Kenji börjar betala för mer plats.', '{無料|むりょう}の{容量|ようりょう}がなくなったので、もっと{多|おお}くの{容量|ようりょう}のためにお{金|かね}を{払|はら}い{始|はじ}めます。'),
  tf('q5', 'inference', 'Kenji förlorade alla bilder när mobilen hamnade i sjön.', False,
     'När han tappar mobilen i sjön i juli kan han hämta tillbaka alla bilder till sin nya mobil.', 'バックアップがあったので、{新|あたら}しいスマホにすべての{写真|しゃしん}を{取|と}り{戻|もど}せました。'),
 ])
conv = ('Ni pratar om hur ni sparar bilder och filer.',
 ['Har du någon gång fått meddelandet att mobilen är full? Vad gjorde du?', 'Sparar du bilder i molnet? Varför eller varför inte?',
  'Har du någon gång förlorat viktiga bilder eller filer?', 'Delar du mappar med familj eller vänner?'])
v2(95, 'molnlagring', 'Molnlagring', 'クラウドストレージ',
   'Lär dig berätta hur du sparar och delar bilder och filer i molnet och förstå vad du kan göra när mobilen är full.',
   '{写真|しゃしん}やファイルをクラウドに{保存|ほぞん}したり{共有|きょうゆう}したりする{方法|ほうほう}を{話|はな}し、スマホがいっぱいになったときにできることがわかるようになります。',
   'B1', reading, conv, tags=['datorer', 'internet', 'molnlagring'])
