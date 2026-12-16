import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Två byten till Uppsala', [
 'Emma bor i en liten ort utanför Norrköping och ska hälsa på sin bror i Uppsala. Det finns inget direkttåg, så hon måste byta tåg två gånger.',
 'Först tar hon lokaltåget in till Norrköping. Det stannar på varje liten station, och det tar en halvtimme. Där ska hon byta till ett snabbtåg mot Stockholm. Hon har bara åtta minuter på sig.',
 'Men lokaltåget står still en stund i skogen. Emma tittar oroligt på klockan. Hon är rädd att hon ska missa anslutningen. Då hör hon ett utrop: ”Snabbtåget mot Stockholm inväntar resenärer från lokaltåget.”',
 'När hon kommer fram springer hon till spår 2, där anslutningståget står och väntar. Hon hinner precis. Snabbtåget är ett fjärrtåg som kommer ända från Malmö, och det är nästan fullt.',
 'I Stockholm byter hon igen, till ett regionaltåg som går till Uppsala. Hon hittar en plats vid fönstret och skickar ett meddelande till sin bror: ”Jag fick min anslutning. Vi ses snart!”',
 ], [
  ch('q1', 'detail', 'Hur många gånger måste Emma byta tåg?', ['Två gånger', 'En gång', 'Tre gånger', 'Inte alls'],
     'Det finns inget direkttåg, så hon måste byta tåg två gånger.', '{直通|ちょくつう}{列車|れっしゃ}がないので、2{回|かい}{乗|の}り{換|か}えます。'),
  ch('q2', 'usage', 'Varför tar lokaltåget en halvtimme?', ['Det stannar på varje liten station.', 'Det kör en lång väg.', 'Det är ett snabbtåg.', 'Det har ett signalfel.'],
     'Det stannar på varje liten station, och det tar en halvtimme.', '{普通|ふつう}{列車|れっしゃ}は{小|ちい}さな{駅|えき}ごとに{止|と}まるので{時間|じかん}がかかります。'),
  tf('q3', 'inference', 'Snabbtåget väntar på Emma och de andra från lokaltåget.', True,
     '”Snabbtåget mot Stockholm inväntar resenärer från lokaltåget.”', 'アナウンスによると、{特急|とっきゅう}は{普通|ふつう}{列車|れっしゃ}から{乗|の}り{換|か}える{客|きゃく}を{待|ま}っています。'),
  tf('q4', 'detail', 'Snabbtåget börjar sin resa i Norrköping.', False,
     'Snabbtåget är ett fjärrtåg som kommer ända från Malmö, och det är nästan fullt.', 'その{特急|とっきゅう}はマルメから{来|き}た{長距離|ちょうきょり}{列車|れっしゃ}です。'),
  ch('q5', 'detail', 'Vilket tåg tar Emma sist?', ['Ett regionaltåg', 'Ett lokaltåg', 'Ett direkttåg', 'Ett fjärrtåg'],
     'I Stockholm byter hon igen, till ett regionaltåg som går till Uppsala.', 'ストックホルムで{地域|ちいき}{列車|れっしゃ}に{乗|の}り{換|か}えます。'),
 ])
conv = ('Ni pratar om att resa med tåg och byta.',
 ['När åkte du tåg senast? Fick du byta?', 'Har du någon gång missat en anslutning? Vad gjorde du?', 'Vad är skillnaden mellan tågen i Japan och i Sverige?', 'Åker du hellre direkttåg, även om det tar längre tid?'])
v3(221, 'byten-och-anslutningar', 'Byten och anslutningar', '{乗|の}り{換|か}えと{接続|せつぞく}',
   'Lär dig förstå olika sorters tåg och planera en resa där du måste byta, även när tåget är sent.',
   'いろいろな{種類|しゅるい}の{列車|れっしゃ}を{理解|りかい}し、{列車|れっしゃ}が{遅|おく}れても{乗|の}り{換|か}えのある{旅|たび}を{計画|けいかく}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'tåg', 'resa'])
