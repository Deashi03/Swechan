import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Olika sorters batterier', [
 'Batterier finns i nästan allt vi använder: mobiler, klockor, leksaker och bilar. Men alla batterier är inte likadana. Den största skillnaden är om man kan ladda dem eller inte.',
 'Ett engångsbatteri använder man tills det är slut, och sedan måste man byta det. Sådana batterier sitter ofta i fjärrkontroller och små lampor. Man öppnar batterifacket, tar ut de gamla batterierna och sätter i nya. Ett litet, runt och platt batteri, till exempel i en klocka eller en bilnyckel, kallas knappcell. Knappceller är farliga för små barn, som kan svälja dem.',
 'Ett uppladdningsbart batteri kan man ladda hundratals gånger. Det kostar mer än ett engångsbatteri, men det blir billigare i längden. I mobiler, datorer och elbilar sitter ett litiumjonbatteri. Det är lätt och rymmer mycket energi, men det tål inte värme och slag så bra.',
 'När ett batteri inte har någon ström kvar är det urladdat. När det är laddat så mycket det går är det fulladdat. Med en särskild laddare kan man snabbladda många mobiler på en halvtimme. Men om man alltid snabbladdar, kan batteriet tappa kraft snabbare med åren.',
 'Den som bygger något själv med batterier, till exempel en byggsats till en liten radio, måste vända batterierna åt rätt håll. En felkoppling kan göra att apparaten inte fungerar eller att något går sönder. Gamla batterier ska inte slängas bland vanliga sopor, utan lämnas i en särskild låda, som ofta finns i butiker som säljer batterier.'],
 [ch('q1', 'detail', 'Vad kallas ett litet, runt och platt batteri?', ['Knappcell', 'Engångsbatteri', 'Litiumjonbatteri', 'Batterifack'],
     'Ett litet, runt och platt batteri, till exempel i en klocka eller en bilnyckel, kallas knappcell.', '{小|ちい}さくて{丸|まる}く{平|たい}らな{電池|でんち}は「knappcell（ボタン{電池|でんち}）」です。'),
  tf('q2', 'detail', 'Ett uppladdningsbart batteri blir dyrare i längden än ett engångsbatteri.', False,
     'Det kostar mer än ett engångsbatteri, men det blir billigare i längden.', '{充電式|じゅうでんしき}の{電池|でんち}は{最初|さいしょ}は{高|たか}いですが、{長|なが}い{目|め}で{見|み}ると{安|やす}くなります。'),
  ch('q3', 'usage', 'Vad säger man om en mobil som inte har någon ström kvar?', ['Den är urladdad', 'Den är fulladdad', 'Den är uppladdningsbar', 'Den har en felkoppling'],
     'När ett batteri inte har någon ström kvar är det urladdat.', '{電気|でんき}が{残|のこ}っていない{電池|でんち}は「urladdad（{充電|じゅうでん}が{切|き}れた）」と{言|い}います。'),
  tf('q4', 'inference', 'Det kan vara bättre för batteriet att inte alltid snabbladda.', True,
     'Men om man alltid snabbladdar, kan batteriet tappa kraft snabbare med åren.', 'いつも{急速充電|きゅうそくじゅうでん}すると、{電池|でんち}が{早|はや}く{弱|よわ}くなることがあります。'),
  ch('q5', 'inference', 'Vad kan hända om man vänder batterierna åt fel håll i en byggsats?', ['Apparaten fungerar inte eller går sönder', 'Batterierna blir fulladdade', 'Apparaten snabbladdar', 'Batterierna blir uppladdningsbara'],
     'En felkoppling kan göra att apparaten inte fungerar eller att något går sönder.', '{誤配線|ごはいせん}があると、{機器|きき}が{動|うご}かなかったり{壊|こわ}れたりします。')])
conv = ('Ni pratar om batterier och laddning i vardagen.',
 ['Hur ofta laddar du din mobil? Brukar den bli urladdad?', 'Använder du uppladdningsbara batterier hemma?',
  'Vad gör du med gamla batterier?', 'Har du byggt något själv med en byggsats? Vad var det?'])
fo(219, 'batterier-och-laddare', 'Batterier och laddare', '{電池|でんち}と{充電器|じゅうでんき}',
   'Lär dig förklara skillnaden mellan olika sorters batterier, hur man laddar dem och hur man hanterar dem säkert.',
   'いろいろな{電池|でんち}の{違|ちが}い、{充電|じゅうでん}のしかた、そして{電池|でんち}を{安全|あんぜん}に{扱|あつか}う{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'el', 'batterier'])
