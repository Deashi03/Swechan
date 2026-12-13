import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett nytt kök i ett gammalt hus', [
 'Maja och Per har köpt ett gammalt hus. Köket är fint men mycket gammalt. Kylskåpet låter högt, och det finns ingen diskmaskin. De bestämmer sig för att köpa nya vitvaror.',
 'I affären tittar de på många apparater. De väljer en stor kylfrys, för de har inte plats för både kylskåp och frys. – Vi kan ha en frysbox i källaren också, säger Per. Där får bären från trädgården plats.',
 'Maja vill ha en häll av glas och en ugn som är inbyggd i ett skåp. Över hällen ska det sitta en ny spisfläkt. Den gamla tar inte bort lukten när de steker fisk.',
 'Diskmaskinen blir också inbyggd, så att den inte syns. – Äntligen slipper vi diska för hand, säger Per glatt.',
 'Det enda de behåller är det gamla köksbordet. Det är av massiv ek och har stått i köket i många år. På bordet ställer de en ny vattenkokare, för Maja dricker te varje morgon.'],
 [ch('q1', 'detail', 'Varför köper de nya vitvaror?', ['Köket är gammalt, och det finns ingen diskmaskin.', 'De har flyttat till en liten lägenhet.', 'Kylskåpet är för stort.', 'De vill sälja huset.'],
     'Kylskåpet låter högt, och det finns ingen diskmaskin.', '{冷蔵庫|れいぞうこ}の{音|おと}がうるさく、{食器洗|しょっきあら}い{機|き}もないからです。'),
  ch('q2', 'usage', 'Vad är en kylfrys?', ['Ett kylskåp och en frys i samma apparat', 'En stor frys i källaren', 'En apparat som kokar vatten', 'En apparat över spisen'],
     'De väljer en stor kylfrys, för de har inte plats för både kylskåp och frys.', '{冷蔵庫|れいぞうこ}と{冷凍庫|れいとうこ}を{別々|べつべつ}に{置|お}く{場所|ばしょ}がないので、{一|ひと}つになった{冷凍冷蔵庫|れいとうれいぞうこ}を{選|えら}びます。'),
  tf('q3', 'detail', 'Den gamla spisfläkten fungerar bra.', False,
     'Den gamla tar inte bort lukten när de steker fisk.', '{古|ふる}い{換気扇|かんきせん}は、{魚|さかな}を{焼|や}いたときのにおいを{取|と}りません。'),
  tf('q4', 'inference', 'Per tycker inte om att diska.', True,
     '– Äntligen slipper vi diska för hand, säger Per glatt.', 'ペールは「やっと{手|て}で{洗|あら}わなくて{済|す}む」と{喜|よろこ}んでいます。'),
  ch('q5', 'detail', 'Vad behåller de från det gamla köket?', ['Köksbordet', 'Kylskåpet', 'Spisen', 'Spisfläkten'],
     'Det enda de behåller är det gamla köksbordet.', '{古|ふる}いキッチンから{残|のこ}すのは、{台所|だいどころ}のテーブルだけです。')])
conv = ('Ni pratar om köket hemma: vilka apparater ni har, vilka ni använder mest och vad ni skulle vilja byta.',
 ['Vilka apparater har du i ditt kök?', 'Har du diskmaskin? Diskar du hellre för hand?',
  'Vilken apparat använder du mest varje dag?', 'Hur ser ett vanligt kök ut i Japan? Är det annorlunda i Sverige?'])
vd(122, 'kokets-storre-apparater', 'Kökets större apparater', 'キッチンの{大型家電|おおがたかでん}',
   'Lär dig prata om stora apparater i köket, säga vad du behöver och berätta vad du väljer när du köper nya.',
   'キッチンの{大|おお}きな{家電|かでん}について{話|はな}し、{何|なに}が{必要|ひつよう}かを{言|い}い、{新|あたら}しく{買|か}うときに{何|なに}を{選|えら}ぶかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['hem', 'kök', 'apparater'])
