import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.tågvärd.1', examples=[{'sv': 'Tågvärden visade oss till våra platser.', 'ja': '{客室|きゃくしつ}{乗務員|じょうむいん}が{私|わたし}たちを{席|せき}まで{案内|あんない}してくれました。'}])
reading = ('Tåget norrut', [
 'Kenji och Yuki ska åka från Stockholm till fjällen i Abisko. De gör en resplan med hjälp av en reseplanerare på nätet. Resan tar många timmar, så de väljer ett tåg som går på natten.',
 'På centralstationen tittar de på skärmen med alla avgående tåg. Det finns ett problem med tågtrafiken norr om Stockholm. – Den första delsträckan går med buss, säger en röst i högtalaren. Kenji och Yuki tar bussen till Uppsala och byter till tåget där.',
 'På perrongen i Uppsala står de bakom säkerhetslinjen när tåget kommer in. En tågvärd kontrollerar deras biljetter och visar dem till deras platser. – Vill ni ha väckning i morgon tidigt? frågar hon. – Ja, gärna klockan sju, svarar Yuki.',
 'På kvällen äter de middag i restaurangvagnen. Utanför fönstret ser de skog och sjöar i det sista ljuset. Sedan går de och lägger sig.',
 'Klockan sju knackar tågvärden på dörren. Tåget är en timme försenat, men det gör inget. – Om vi hade missat det här tåget hade nästa avgång varit i morgon kväll, säger Kenji. Vi hade tur.'],
 [ch('q1', 'detail', 'Hur gör Kenji och Yuki sin resplan?', ['Med en reseplanerare på nätet', 'Med hjälp av en tågvärd', 'På en karta på stationen', 'De frågar en vän.'],
     'De gör en resplan med hjälp av en reseplanerare på nätet.', 'インターネットの{経路|けいろ}{検索|けんさく}を{使|つか}って{旅程|りょてい}を{立|た}てます。'),
  tf('q2', 'detail', 'Hela resan går med tåg.', False,
     '– Den första delsträckan går med buss, säger en röst i högtalaren.', '{最初|さいしょ}の{区間|くかん}はバスで{行|い}きます。'),
  ch('q3', 'usage', 'Varför står man bakom säkerhetslinjen?', ['För att det är farligt nära tåget', 'För att köpa biljetter', 'För att vänta på bussen', 'För att se skärmen bättre'],
     'På perrongen i Uppsala står de bakom säkerhetslinjen när tåget kommer in.', '{電車|でんしゃ}が{入|はい}ってくるとき、{近|ちか}くにいると{危|あぶ}ないので{安全線|あんぜんせん}の{後|うし}ろに{立|た}ちます。'),
  ch('q4', 'detail', 'Vad gör tågvärden klockan sju?', ['Hon knackar på dörren och väcker dem.', 'Hon säljer frukost.', 'Hon kontrollerar biljetterna.', 'Hon säger att tåget är framme.'],
     'Klockan sju knackar tågvärden på dörren.', '{頼|たの}んだとおり、7{時|じ}にドアをノックして{起|お}こします。'),
  tf('q5', 'inference', 'Det går inte många tåg till Abisko.', True,
     '– Om vi hade missat det här tåget hade nästa avgång varit i morgon kväll, säger Kenji.', '{次|つぎ}の{便|びん}が{翌日|よくじつ}の{夜|よる}なので、{本数|ほんすう}は{少|すく}ないと{分|わ}かります。')])
conv = ('Ni pratar om långa resor med tåg.',
 ['Har du åkt nattåg? Hur var det?', 'Hur planerar du en lång resa?',
  'Äter du i restaurangvagnen eller tar du med dig mat?', 'Vad gör du om tågtrafiken inte fungerar?'])
v4(87, 'med-tag-genom-natten', 'Med tåg genom natten', '{夜|よる}を{走|はし}る{列車|れっしゃ}で',
   'Lär dig planera en lång tågresa och förstå vad som händer på stationen och ombord på ett tåg som går på natten.',
   '{長|なが}い{列車|れっしゃ}の{旅|たび}を{計画|けいかく}し、{駅|えき}や{夜行列車|やこうれっしゃ}の{中|なか}で{起|お}こることが{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'tåg'])
