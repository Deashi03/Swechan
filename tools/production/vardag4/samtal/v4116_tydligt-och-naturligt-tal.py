import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Yuki övar på sin presentation', [
 'Yuki ska hålla en kort presentation på jobbet på fredag. På kvällen övar hon hemma, och hennes vän Karin lyssnar.',
 'Yuki läser för snabbt. – Gör en paus mellan fraserna, säger Karin. Då hinner vi som lyssnar förstå. Och lyft fram det viktigaste, så att alla hör vad som är nytt.',
 'Några ord är svåruttalade för Yuki, till exempel sjuksköterska. Hon har skrivit ljudskrift över dem i sitt papper. Karin påminner henne också om att det lilla ordet är betonat i ett partikelverb, som om i tycka om.',
 '– Orden flyter ihop när du pratar snabbt, säger Karin. Det gör alla svenskar, och det är helt normalt. Det är inte samma sak som att sluddra.',
 'Plötsligt knackar någon på dörren. Det är grannen med en tårta, för Yuki fyller år. – Oj! säger Yuki. Karin skrattar: – Där kom ett utrop med perfekt satsmelodi!'],
 [ch('q1', 'detail', 'Vad ska Yuki göra på fredag?', ['Hålla en presentation på jobbet', 'Fylla år', 'Gå till en kurs i uttal', 'Hälsa på Karin'],
     'Yuki ska hålla en kort presentation på jobbet på fredag.', 'ユキは{金曜日|きんようび}に{職場|しょくば}で{短|みじか}い{発表|はっぴょう}をします。'),
  ch('q2', 'usage', 'Varför ska Yuki göra en paus mellan fraserna?', ['Så att de som lyssnar hinner förstå', 'Så att hon kan dricka vatten', 'Så att orden flyter ihop', 'Så att hon låter trött'],
     'Då hinner vi som lyssnar förstå.', 'フレーズの{間|あいだ}に{間|ま}を{置|お}くと、{聞|き}いている{人|ひと}が{理解|りかい}する{時間|じかん}ができます。'),
  tf('q3', 'detail', 'Yuki har skrivit ljudskrift över de svåra orden.', True,
     'Hon har skrivit ljudskrift över dem i sitt papper.', 'ユキは{発音|はつおん}しにくい{単語|たんご}の{上|うえ}に{発音記号|はつおんきごう}を{書|か}いています。'),
  tf('q4', 'inference', 'Karin tycker att det är fel när orden flyter ihop.', False,
     'Det gör alla svenskar, och det är helt normalt.', 'カリンは、{単語|たんご}がつながるのはふつうのことで、ろれつが{回|まわ}らないのとは{違|ちが}うと{言|い}っています。'),
  ch('q5', 'detail', 'Vem knackar på dörren?', ['Grannen', 'Yukis chef', 'Karins bror', 'En sjuksköterska'],
     'Det är grannen med en tårta, för Yuki fyller år.', 'ドアをノックしたのは、ケーキを{持|も}ってきた{隣|となり}の{人|ひと}です。')])
conv = ('Du pratar med en vän om hur man låter tydlig och naturlig när man talar svenska.',
 ['Vilka svenska ord är svåruttalade för dig?', 'Hur förbereder du dig när du ska prata inför andra?',
  'Vilka utrop använder du på svenska och på japanska?', 'Vad gör du när svenskar pratar så snabbt att orden flyter ihop?'])
v4(116, 'tydligt-och-naturligt-tal', 'Tydligt och naturligt tal', 'はっきりと{自然|しぜん}な{話|はな}し{方|かた}',
   'Lär dig tänka på pauser, betoning och svåra ljud när du ska tala inför andra, så att du låter både tydlig och naturlig.',
   '{人前|ひとまえ}で{話|はな}すときに{間|ま}や{強勢|きょうせい}、{難|むずか}しい{音|おと}に{気|き}をつけて、はっきりと{自然|しぜん}に{話|はな}せるようになります。',
   'B2', reading, conv, tags=['samtal', 'uttal', 'presentation'])
