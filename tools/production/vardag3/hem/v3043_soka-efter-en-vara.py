import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En ny vinterjacka', [
 'Leo behöver en ny vinterjacka. Familjen vill gärna handla på nätet, så Leo och Erik letar online. E-handeln är stor i Sverige, och många butiker har en nätbutik.',
 'Leo skriver ”vinterjacka” i sökfältet. Det blir 2 000 sökresultat! Han provar ett annat sökord: ”vinterjacka barn”.',
 'Sedan klickar han på kategorin ”Barn”. Där kan han filtrera på storlek och färg. Han vill ha en blå jacka i storlek 146.',
 'Han sorterar efter pris och väljer ”lägsta pris först”. En jacka kostar bara 399 kronor. Men på produktbilden ser den mer grå ut än blå.',
 'Erik tittar i storleksguiden. – Den här jackan är liten i storleken, säger han. Du behöver nog 152.',
 'Medan Leo tänker klickar Erik in på herravdelningen. Han behöver också en ny jacka. Till slut beställer de två jackor, en blå och en svart.'],
 [ch('q1', 'detail', 'Vad skriver Leo först i sökfältet?', ['Vinterjacka', 'Vinterjacka barn', 'Blå jacka', 'Storlek 146'],
     'Leo skriver ”vinterjacka” i sökfältet.', 'レオは{最初|さいしょ}に、{検索欄|けんさくらん}に「{冬|ふゆ}のジャケット」と{入力|にゅうりょく}します。'),
  ch('q2', 'usage', 'Varför filtrerar Leo på storlek och färg?', ['För att bara se de jackor som passar honom', 'För att få lägsta pris', 'För att se fler sökresultat', 'För att se jackor för män'],
     'Där kan han filtrera på storlek och färg.', 'サイズと{色|いろ}で{絞|しぼ}り{込|こ}むと、{合|あ}わないジャケットが{表示|ひょうじ}されなくなります。'),
  ch('q3', 'detail', 'Hur sorterar Leo jackorna?', ['Efter pris', 'Efter färg', 'Efter storlek', 'Efter märke'],
     'Han sorterar efter pris och väljer ”lägsta pris först”.', 'レオは{値段|ねだん}{順|じゅん}に{並|なら}べ、{安|やす}い{順|じゅん}を{選|えら}びます。'),
  tf('q4', 'inference', 'Leo behöver en större storlek än han trodde.', True,
     'Du behöver nog 152.', 'ジャケットが{小|ちい}さめなので、146ではなく152が{必要|ひつよう}です。'),
  tf('q5', 'detail', 'Erik köper ingenting till sig själv.', False,
     'Han behöver också en ny jacka.', 'エリックも{新|あたら}しいジャケットが{必要|ひつよう}で、{黒|くろ}いジャケットを{注文|ちゅうもん}します。')])
conv = ('Ni pratar om att söka efter varor på nätet: vad ni handlar online, hur ni söker och hur ni hittar rätt storlek.',
 ['Vad handlar du helst på nätet?', 'Hur gör du för att hitta rätt vara bland många sökresultat?', 'Tittar du i storleksguiden när du köper kläder online?', 'Vilka nätbutiker är stora i Japan?'])
v3(43, 'soka-efter-en-vara', 'Söka efter en vara', '{商品|しょうひん}を{検索|けんさく}する',
   'Lär dig söka efter en vara i en nätbutik, filtrera och sortera sökresultaten och välja rätt storlek.',
   'オンラインショップで{商品|しょうひん}を{検索|けんさく}し、{検索|けんさく}{結果|けっか}を{絞|しぼ}り{込|こ}んだり{並|なら}べ{替|か}えたりして、{正|ただ}しいサイズを{選|えら}べるようになります。',
   'B1', reading, conv, tags=['handel', 'internet'],
   factSources=[{'text': 'E-handeln är stor i Sverige: år 2024 stod den för ungefär 15 procent av detaljhandelns försäljning.', 'source': 'Svensk Handel: rapporten ”Läget i handeln” (2025)', 'checked': '2026-12-02', 'recheck': 'årligen'}])
