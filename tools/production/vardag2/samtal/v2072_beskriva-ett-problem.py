import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Ett problem på kontoret', [
 'Aiko har ett problem på jobbet. Hennes kollega Anders pratar högt i telefon vid sitt bord, gång på gång, hela dagarna. Aiko har svårt att stå ut med ljudet. Det är påfrestande och frustrerande, eftersom hon inte kan koncentrera sig.',
 'Först säger hon ingenting. Men hennes missnöje växer, och till slut bestämmer hon sig för att ta upp problemet med chefen. Innan mötet skriver hon ner när samtalen inträffar och hur länge de håller på. På så sätt kan hon beskriva hela händelseförloppet.',
 'På mötet säger hon försiktigt: – Jag upplever att det är svårt att arbeta när det är så mycket ljud. Det händer varje dag, i flera timmar, och det stör också andra i rummet.',
 'Chefen förstår att det är mer än en liten olägenhet. Kontoret saknar ett rum för telefonsamtal, och chefen lovar att ordna ett sådant rum.',
 'Efter mötet berättar Aiko om det för sin kollega Maria. Maria är skeptisk. – Ta det med en nypa salt, säger hon. Chefen har lovat mycket förut. Därför ber Aiko chefen att skriva ner löftet i ett mejl. Nu har hon det svart på vitt.',
 ], [
  ch('q1', 'detail', 'Vad är Aikos problem?', ['Anders pratar högt i telefon.', 'Anders kommer för sent.', 'Kontoret är kallt.', 'Chefen lyssnar inte.'],
     'Hennes kollega Anders pratar högt i telefon vid sitt bord, gång på gång, hela dagarna.', '{同僚|どうりょう}のアンデシュが、{一日中|いちにちじゅう}{何度|なんど}も{大|おお}きな{声|こえ}で{電話|でんわ}をしています。'),
  ch('q2', 'inference', 'Varför skriver Aiko ner när samtalen inträffar?', ['För att kunna beskriva händelseförloppet', 'För att visa Anders', 'För att hon har tråkigt', 'För att chefen sa det'],
     'På så sätt kan hon beskriva hela händelseförloppet.', 'そうすれば、{出来事|できごと}の{経過|けいか}をすべて{説明|せつめい}できるからです。'),
  ch('q3', 'usage', 'Vad menar Maria med att Aiko ska ta det med en nypa salt?', ['Att hon inte ska tro helt på chefens löfte', 'Att hon ska äta lunch', 'Att hon ska vara glad', 'Att hon ska prata med Anders'],
     '– Ta det med en nypa salt, säger hon.', 'マリアは、{上司|じょうし}の{約束|やくそく}を{全部|ぜんぶ}は{信|しん}じないほうがいいと{言|い}っています。'),
  tf('q4', 'detail', 'Det är bara Aiko som störs av ljudet.', False,
     'Det händer varje dag, i flera timmar, och det stör också andra i rummet.', 'その{音|おと}は、{部屋|へや}にいるほかの{人|ひと}にも{迷惑|めいわく}をかけています。'),
  tf('q5', 'inference', 'Aiko vill kunna visa chefens löfte senare.', True,
     'Därför ber Aiko chefen att skriva ner löftet i ett mejl.', 'アイコは{上司|じょうし}に{約束|やくそく}をメールで{書|か}いてもらいます。あとで{見|み}せられるようにするためです。'),
 ])
conv = ('Ni pratar om hur man beskriver och löser ett problem på jobbet eller hemma.',
 ['Vad har du svårt att stå ut med på en arbetsplats eller i skolan?', 'Hur tar du upp ett problem med en chef eller en granne?',
  'När vill du ha något svart på vitt?', 'Vad tar du med en nypa salt?'])
v2(72, 'beskriva-ett-problem', 'Beskriva ett problem', '{問題|もんだい}を{説明|せつめい}する',
   'Lär dig beskriva ett problem lugnt och tydligt, berätta vad som har hänt och se till att ett löfte blir skrivet.',
   '{問題|もんだい}を{落|お}ち{着|つ}いてはっきり{説明|せつめい}し、{何|なに}が{起|お}きたかを{話|はな}し、{約束|やくそく}を{書面|しょめん}にしてもらえるようになります。',
   'B2', reading, conv, tags=['konflikt', 'kommunikation'])
