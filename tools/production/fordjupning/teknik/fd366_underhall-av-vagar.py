import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tjälskada.1', explanation={
 'sv': 'På vintern fryser vattnet i marken och tar mer plats, så vägen lyfts lite. På våren tinar det, marken blir mjuk och asfalten spricker. Det kallas tjälskador. Ett potthål kan vara en tjälskada, men det kan också komma av att däcken nöter på asfalten och av regn.',
 'ja': '{冬|ふゆ}には{地面|じめん}の{水|みず}が{凍|こお}って{体積|たいせき}が{増|ふ}え、{道路|どうろ}が{少|すこ}し{持|も}ち{上|あ}がります。{春|はる}に{解|と}けると{地面|じめん}がやわらかくなり、アスファルトにひびが{入|はい}ります。これを「tjälskador（{凍上被害|とうじょうひがい}）」と{言|い}います。「potthål（ポットホール）」は{凍上被害|とうじょうひがい}のこともありますが、タイヤによるすり{減|へ}りや{雨|あめ}でできることもあります。'})
fix('s.vägkant.1', examples=[
 {'sv': 'Längs vägkanten växer det höga blommor.', 'ja': '{道端|みちばた}には{背|せ}の{高|たか}い{花|はな}が{咲|さ}いています。'}])
fix('s.dikesrensning.1', defSv='När man gräver bort jord, gräs och skräp ur de långa gropar längs vägen där vattnet ska rinna, så att vattnet kan komma fram.',
 defJa='{道路|どうろ}に{沿|そ}って{水|みず}が{流|なが}れる{溝|みぞ}から、{土|つち}や{草|くさ}やごみを{掘|ほ}り{出|だ}して、{水|みず}が{流|なが}れるようにすること。',
 explanation={
 'sv': 'En grop längs vägen som är full av jord och växter kan inte ta hand om vattnet, så vägen blir blöt och får lättare skador. Vid dikesrensning kör en grävmaskin längs vägen och lyfter upp det som har samlats där. Att dränera är ett bredare ord: att ta bort vatten från marken på olika sätt.',
 'ja': '{土|つち}や{植物|しょくぶつ}でいっぱいの{溝|みぞ}は{水|みず}を{流|なが}せないので、{道路|どうろ}が{湿|しめ}って{傷|いた}みやすくなります。{溝|みぞ}さらいでは、ショベルカーが{道路|どうろ}に{沿|そ}って{進|すす}み、たまったものをすくい{上|あ}げます。「dränera（{排水|はいすい}する）」はもっと{広|ひろ}い{意味|いみ}の{言葉|ことば}で、いろいろな{方法|ほうほう}で{土地|とち}から{水|みず}を{抜|ぬ}くことです。'})
reading = ('Vägar som behöver vård', [
 'En väg är aldrig färdig. Någon måste ta hand om den hela året, och det är väghållarens ansvar. Väghållaren är den som ansvarar för vägen: Trafikverket för de stora vägarna, kommunen för gatorna i staden och ofta en vägförening för små vägar på landet.',
 'Vintern är svår för vägarna. När vattnet i marken fryser tar det mer plats, och vägen lyfts lite. På våren tinar marken och blir mjuk, och då spricker asfalten. Sådana tjälskador kan bli till potthål, djupa hål i asfalten som kan skada bilarna. Kommunerna lappar många hål varje vår, men ett lappat hål håller sällan lika länge som en ny beläggning.',
 'På vintern pågår också halkbekämpning. Bilvägar saltas, och på gångvägar och cykelvägar sprider man sand eller grus. Arbetet börjar ofta mitt i natten, så att vägarna är klara när folk ska till jobbet.',
 'På sommaren handlar arbetet mer om vatten. Om vattnet inte kan rinna bort från vägen blir den blöt och får lättare skador. Därför gör man dikesrensning: en grävmaskin tar bort jord och växter som har samlats i groparna längs vägen. Man klipper också gräset vid vägkanten, så att man ser djur som vill gå över vägen.',
 'När en gata ska grävas upp för nya rör eller kablar måste man leda om trafiken en annan väg. Om trafiken måste kunna köra där på natten, lägger man körplåtar, tunga stålplåtar, över hålet. Allt detta kostar pengar. Många kommuner har skjutit upp arbetet i flera år och har nu en stor underhållsskuld. Ju längre man väntar, desto dyrare blir det till slut att laga vägarna.'],
 [ch('q1', 'detail', 'Vem är väghållare för gatorna i staden?', ['Kommunen', 'Trafikverket', 'En vägförening', 'Polisen'],
     'Väghållaren är den som ansvarar för vägen: Trafikverket för de stora vägarna, kommunen för gatorna i staden och ofta en vägförening för små vägar på landet.', '{町|まち}の{通|とお}りの{道路管理者|どうろかんりしゃ}は{自治体|じちたい}です。'),
  tf('q2', 'detail', 'Tjälskador uppstår när marken tinar på våren.', True,
     'På våren tinar marken och blir mjuk, och då spricker asfalten.', '{春|はる}に{地面|じめん}が{解|と}けてやわらかくなると、アスファルトにひびが{入|はい}ります。'),
  ch('q3', 'usage', 'Vad gör man vid halkbekämpning?', ['Saltar eller sandar vägen', 'Tar bort gräs vid vägkanten', 'Lägger körplåtar', 'Leder om trafiken'],
     'Bilvägar saltas, och på gångvägar och cykelvägar sprider man sand eller grus.', '{凍結防止作業|とうけつぼうしさぎょう}では、{道路|どうろ}に{塩|しお}や{砂|すな}をまきます。'),
  ch('q4', 'inference', 'Varför lägger man körplåtar över ett hål i gatan?', ['För att bilarna ska kunna köra där', 'För att vattnet ska rinna bort', 'För att leda om trafiken', 'För att laga potthål'],
     'Om trafiken måste kunna köra där på natten, lägger man körplåtar, tunga stålplåtar, över hålet.', '{夜|よる}も{車|くるま}が{通|とお}れるように、{穴|あな}の{上|うえ}に{覆工板|ふっこうばん}を{置|お}きます。'),
  tf('q5', 'inference', 'Att skjuta upp underhållet sparar pengar i längden.', False,
     'Ju längre man väntar, desto dyrare blir det till slut att laga vägarna.', '{修理|しゅうり}を{先送|さきおく}りすればするほど、{最後|さいご}には{高|たか}くつきます。')])
conv = ('Ni pratar om vägarna där ni bor och om vem som ska betala för dem.',
 ['Finns det många potthål där du bor? Vad gör man åt dem?', 'Hur sköts vägarna på vintern i Japan jämfört med i Sverige?',
  'Vad tycker du är viktigast: att bygga nya vägar eller att laga de gamla?', 'Har du någon gång fått köra en annan väg för att gatan var avstängd?'])
fd(366, 'underhall-av-vagar', 'Underhåll av vägar', '{道路|どうろ}の{維持管理|いじかんり}',
   'Lär dig förklara vem som sköter vägarna, vilka skador som uppstår under året och vad som händer när underhållet skjuts upp.',
   '{誰|だれ}が{道路|どうろ}を{管理|かんり}しているか、{一年|いちねん}の{間|あいだ}にどんな{傷|いた}みが{起|お}こるか、そして{維持管理|いじかんり}を{先送|さきおく}りするとどうなるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['väg', 'underhåll'])
