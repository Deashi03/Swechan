import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett nytt hem för familjen', [
 'Aiko och Erik bor i en lägenhet i ett hyreshus i centrum. Den ligger på fjärde våningen och har en liten balkong. Nu har Mia och Leo blivit större, och familjen vill flytta till något större.',
 'De åker runt och tittar på olika hus. Först tittar de på en lägenhet i ett höghus. – Utsikten är fin, men det är så högt, säger Aiko.',
 'Sedan åker de till ett område utanför stan. Där finns radhus som sitter ihop i långa rader, och några parhus. – I ett radhus har man grannar på båda sidor, säger Erik. I ett parhus har man bara en granne.',
 'Längre bort ligger villor med stora tomter. Eriks föräldrar bor i en gammal villa där. De har ett garage för bilen och en uteplats bakom huset. – En villa är dyr, och man måste klippa gräset, säger Erik. – Men barnen kan leka på tomten, säger Aiko.',
 'Till slut hittar de ett radhus med tre våningar, en liten tomt och en uteplats. Hemma tittar de länge på ritningen. – Här kan Mia och Leo få var sitt rum, säger Aiko. – Perfekt, säger Erik.'],
 [ch('q1', 'detail', 'Var bor Aiko och Erik nu?', ['I en lägenhet på fjärde våningen', 'I en villa', 'I ett radhus', 'I ett höghus utanför stan'],
     'Den ligger på fjärde våningen och har en liten balkong.', '{今|いま}は{賃貸|ちんたい}アパートの4{階|かい}に{住|す}んでいます。'),
  ch('q2', 'detail', 'Vad har man i ett radhus, enligt Erik?', ['Grannar på båda sidor', 'En stor tomt', 'Ett stort garage', 'Utsikt över hela stan'],
     '– I ett radhus har man grannar på båda sidor, säger Erik.', 'エリックは、テラスハウスでは{両側|りょうがわ}に{隣人|りんじん}がいると{言|い}っています。'),
  tf('q3', 'usage', 'I ett parhus har man grannar på båda sidor.', False,
     'I ett parhus har man bara en granne.', '{二戸建|にこだ}て{住宅|じゅうたく}では、{隣人|りんじん}は1{軒|けん}だけです。'),
  ch('q4', 'detail', 'Vad tycker Erik inte om med en villa?', ['Den är dyr, och man måste klippa gräset.', 'Den är för liten.', 'Den ligger för nära centrum.', 'Den har ingen tomt.'],
     '– En villa är dyr, och man måste klippa gräset, säger Erik.', '{一戸建|いっこだ}ては{高|たか}く、{芝|しば}を{刈|か}らなければならないからです。'),
  tf('q5', 'inference', 'I det nya huset får barnen var sitt rum.', True,
     '– Här kan Mia och Leo få var sitt rum, säger Aiko.', '{図面|ずめん}を{見|み}て、アイコはミアとレオがそれぞれ{自分|じぶん}の{部屋|へや}を{持|も}てると{言|い}っています。')])
conv = ('Ni pratar om olika sorters bostäder: lägenheter, villor och radhus i Sverige och i Japan, och hur du bor eller skulle vilja bo.',
 ['Bor du i en lägenhet eller i ett hus?', 'Hur ser ett vanligt bostadsområde ut i Japan?',
  'Vad är bra och dåligt med att bo i en villa?', 'Hur skulle ditt drömhus se ut?'])
vd(5, 'hus-och-lagenheter', 'Hus och lägenheter', '{一戸建|いっこだ}てとアパート',
   'Lär dig berätta vilken sorts bostad du bor i, i stan eller utanför, och vad som finns runt huset.',
   '{自分|じぶん}が{町|まち}の{中|なか}や{郊外|こうがい}のどんな{住|す}まいに{住|す}んでいるか、{家|いえ}のまわりに{何|なに}があるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet', 'bostad'])
