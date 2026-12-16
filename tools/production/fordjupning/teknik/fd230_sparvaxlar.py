import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.växel.4', explanation={'sv': 'En växel har delar av spåret som kan röra sig. När man lägger om växeln flyttas de, och tåget kan köra in på ett annat spår. På vintern kan snö och is göra att växeln inte går att flytta, och då blir det växelfel.',
 'ja': 'ポイントには{動|うご}くレールの{部分|ぶぶん}があります。ポイントを{切|き}り{替|か}えるとその{部分|ぶぶん}が{動|うご}き、{列車|れっしゃ}は{別|べつ}の{線路|せんろ}に{入|はい}れます。{冬|ふゆ}は{雪|ゆき}や{氷|こおり}で{動|うご}かなくなることがあり、そうなると「växelfel（ポイント{故障|こしょう}）」になります。'})
fix('s.växeltunga.1', examples=[
 {'sv': 'Snö mellan växeltungan och spåret gör att växeln inte kan läggas om.', 'ja': 'トングレールとレールの{間|あいだ}に{雪|ゆき}があると、ポイントを{切|き}り{替|か}えられません。'},
 {'sv': 'Växeltungorna flyttas av en elektrisk motor.', 'ja': 'トングレールは{電気|でんき}モーターで{動|うご}かされます。'}],
 explanation={'sv': 'Varje växel har två växeltungor. När växeln läggs om, flyttas tungorna åt sidan, och då leds tåget in på det ena eller det andra spåret. Om snö, is eller en sten fastnar mellan tungan och den fasta delen av spåret, kan växeln inte låsas, och då blir det växelfel.',
 'ja': 'ポイントには2{本|ほん}のトングレールがあります。ポイントを{切|き}り{替|か}えるとトングレールが{横|よこ}に{動|うご}き、{列車|れっしゃ}はどちらかの{線路|せんろ}に{導|みちび}かれます。トングレールと{固定|こてい}されたレールの{間|あいだ}に{雪|ゆき}や{氷|こおり}、{石|いし}がはさまると、ポイントを{固定|こてい}できず、ポイントの{故障|こしょう}になります。'})
reading = ('Där spåren delar sig', [
 'Ett tåg kan inte svänga som en bil. För att komma från ett spår till ett annat måste det köra genom en växel, en plats där spåret delar sig. Utan växlar skulle varje tåg bara kunna köra fram och tillbaka på ett enda spår.',
 'Den viktigaste delen av en växel är de två växeltungorna. Det är spetsiga delar av spåret som kan flyttas åt sidan. När trafikledaren lägger om växeln flyttar en elektrisk motor tungorna, och tåget kan byta spår. I dag görs det nästan alltid på distans. Om motorn inte fungerar kan personal behöva gå ut och veva om växeln för hand.',
 'På vintern är växlarna en svag punkt. Om snö eller is fastnar mellan växeltungan och resten av spåret går växeln inte att låsa, och tåget får inte köra. Därför har många växlar värme som smälter snön.',
 'Växlar leder också till spår vid sidan av huvudspåret. Ett sidospår hänger ihop med huvudspåret i båda ändarna, så att ett långsamt tåg kan köra in där och släppa förbi ett snabbare. Ett stickspår hänger bara ihop i ena änden. Där kan vagnar stå parkerade, men tåget måste köra tillbaka samma väg.',
 'På stora stationer används växlar också när man vill ändra ett tåg. Två tågsätt kan kopplas ihop till ett långt tåg, och längre fram kan personalen koppla isär dem, så att de fortsätter åt olika håll. På vissa sträckor kör dubbeldäckare med två våningar för att få plats med fler resenärer. På spår utan kontaktledning börjar man i stället använda batteritåg, som laddar under kontaktledningen och sedan kör vidare på batterierna.'],
 [ch('q1', 'detail', 'Vad flyttar växeltungorna när man lägger om en växel?', ['En elektrisk motor', 'Tåget självt', 'Snön', 'Batterierna i tåget'],
     'När trafikledaren lägger om växeln flyttar en elektrisk motor tungorna, och tåget kan byta spår.', '{指令員|しれいいん}がポイントを{切|き}り{替|か}えると、{電気|でんき}モーターがトングレールを{動|うご}かし、{列車|れっしゃ}は{別|べつ}の{線路|せんろ}に{移|うつ}れます。'),
  tf('q2', 'detail', 'Ett stickspår hänger ihop med huvudspåret i båda ändarna.', False,
     'Ett stickspår hänger bara ihop i ena änden.', '{行|ゆ}き{止|ど}まりの{側線|そくせん}は、{片方|かたほう}の{端|はし}だけで{本線|ほんせん}とつながっています。'),
  ch('q3', 'usage', 'Vad kan personal göra om motorn i en växel inte fungerar?', ['Veva om växeln för hand', 'Koppla isär tåget', 'Köra in på ett stickspår', 'Ladda batterierna'],
     'Om motorn inte fungerar kan personal behöva gå ut och veva om växeln för hand.', 'モーターが{動|うご}かないときは、{係員|かかりいん}が{外|そと}に{出|で}て、{手|て}でハンドルを{回|まわ}してポイントを{切|き}り{替|か}えなければならないことがあります。'),
  ch('q4', 'inference', 'Varför kör ett långsamt tåg in på ett sidospår?', ['För att ett snabbare tåg ska komma förbi', 'För att ladda batterierna', 'För att byta förare', 'För att växeln har frusit'],
     'Ett sidospår hänger ihop med huvudspåret i båda ändarna, så att ett långsamt tåg kan köra in där och släppa förbi ett snabbare.', '{側線|そくせん}は{両端|りょうたん}で{本線|ほんせん}とつながっているので、{遅|おそ}い{列車|れっしゃ}がそこに{入|はい}って、{速|はや}い{列車|れっしゃ}を{先|さき}に{行|い}かせることができます。'),
  tf('q5', 'inference', 'Snö kan göra att tågen blir försenade på vintern.', True,
     'Om snö eller is fastnar mellan växeltungan och resten av spåret går växeln inte att låsa, och tåget får inte köra.', 'トングレールとほかのレールの{間|あいだ}に{雪|ゆき}や{氷|こおり}がはさまると、ポイントを{固定|こてい}できず、{列車|れっしゃ}は{走|はし}れません。')])
conv = ('Ni pratar om tåg, förseningar och hur järnvägen fungerar.',
 ['Har ditt tåg någon gång blivit försenat på grund av växelfel?', 'Har du åkt i en dubbeldäckare? Var satt du helst?',
  'Varför tror du att tågen i Japan sällan är försenade?', 'Vad borde man göra för att tågen ska fungera bättre på vintern?'])
fd(230, 'sparvaxlar', 'Spårväxlar', '{鉄道|てつどう}のポイント',
   'Lär dig förklara hur ett tåg byter spår, varför växlarna kan krångla på vintern och hur man ändrar ett tåg på stationen.',
   '{列車|れっしゃ}がどうやって{線路|せんろ}を{移|うつ}るか、{冬|ふゆ}にポイントが{故障|こしょう}しやすい{理由|りゆう}、{駅|えき}で{列車|れっしゃ}の{編成|へんせい}をどう{変|か}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'järnväg'])
