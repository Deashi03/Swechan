import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Integralen mellan två gränser', [
 'En bestämd integral visar hur mycket något har samlats mellan två värden på x. Man skriver integraltecknet ∫ med en undre gräns nere och en övre gräns uppe. I integralen av 2x från 1 till 3 är 1 den undre gränsen och 3 den övre gränsen.',
 'För att räkna ut integralen använder man en primitiv funktion. En primitiv funktion till 2x är x². Man sätter in den övre gränsen och drar bort värdet för den undre: 3² − 1² = 9 − 1 = 8. Integrationskonstanten C behövs inte här, eftersom den försvinner när man drar det ena värdet från det andra.',
 'Om funktionen är positiv visar integralen arean av det område som kurvan, x-axeln och linjerna x = 1 och x = 3 avgränsar. Man kan också uppskatta arean med rektanglar. Rektanglar som ligger helt under kurvan underskattar arean, och rektanglar som går upp över kurvan överskattar den. Ju smalare rektanglar, desto bättre blir uppskattningen.',
 'Integraler används mycket i fysik. Om man vet hastigheten vid varje tidpunkt, är den tillryggalagda sträckan integralen av hastigheten. En cyklist med hastigheten v(t) = 0,6t meter per sekund har efter tio sekunder kommit 0,3 · 10² = 30 meter.',
 'Svåra integraler kan man räkna ut med en grafräknare eller en dator. Den ger ett närmevärde, som oftast räcker gott.'],
 [ch('q1', 'detail', 'Vilken är den övre gränsen i integralen av 2x från 1 till 3?', ['3', '1', '2', '8'],
     'I integralen av 2x från 1 till 3 är 1 den undre gränsen och 3 den övre gränsen.', '1 から 3 までの{積分|せきぶん}では、{上端|じょうたん}は 3 です。'),
  tf('q2', 'inference', 'I en bestämd integral måste man skriva + C i svaret.', False,
     'Integrationskonstanten C behövs inte här, eftersom den försvinner när man drar det ena värdet från det andra.', '{引|ひ}き{算|ざん}で{消|き}えるので、{定積分|ていせきぶん}では{積分定数|せきぶんていすう}は{要|い}りません。'),
  ch('q3', 'usage', 'Vad gör rektanglar som ligger helt under kurvan?', ['De underskattar arean', 'De överskattar arean', 'De ger exakt rätt area', 'De avgränsar kurvan'],
     'Rektanglar som ligger helt under kurvan underskattar arean, och rektanglar som går upp över kurvan överskattar den.', '{曲線|きょくせん}の{下|した}にある{長方形|ちょうほうけい}では、{面積|めんせき}が{実際|じっさい}より{小|ちい}さくなります。'),
  ch('q4', 'detail', 'Hur långt har cyklisten kommit efter tio sekunder?', ['30 meter', '6 meter', '60 meter', '100 meter'],
     'En cyklist med hastigheten v(t) = 0,6t meter per sekund har efter tio sekunder kommit 0,3 · 10² = 30 meter.', '0.3 × 10² ＝ 30 メートルです。'),
  tf('q5', 'detail', 'En grafräknare ger ett närmevärde för svåra integraler.', True,
     'Den ger ett närmevärde, som oftast räcker gott.', 'グラフ{電卓|でんたく}は{近似値|きんじち}を{出|だ}し、たいていはそれで{十分|じゅうぶん}です。')])
conv = ('Ni pratar om att räkna ut sträckor, areor och mängder som samlas över tid.',
 ['Vilka saker i vardagen samlas över tid, som el, vatten eller pengar?', 'Har du någon gång underskattat hur lång tid något skulle ta?',
  'Vad tycker du om att använda grafräknare på prov?', 'Hur skulle du förklara skillnaden mellan en primitiv funktion och en bestämd integral?'])
fo(55, 'bestamd-integral', 'Bestämd integral', '{定積分|ていせきぶん}',
   'Lär dig räkna ut en integral mellan två gränser, förklara hur den hänger ihop med arean under en kurva och använda den för att räkna ut en sträcka.',
   '2つの{端|はし}の{間|あいだ}の{積分|せきぶん}を{計算|けいさん}し、それが{曲線|きょくせん}の{下|した}の{面積|めんせき}とどう{関係|かんけい}するかを{説明|せつめい}し、{距離|きょり}の{計算|けいさん}に{使|つか}えるようになります。',
   'B2', reading, conv, tags=['matematik', 'analys'])
