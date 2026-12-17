import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Att visa data som bilder', [
 'En tabell med tusen rader är svår att förstå. Därför brukar man visualisera data, alltså visa den som en bild. Ofta kommer datan från öppna data, som myndigheter lägger ut på nätet så att alla får använda den gratis, till exempel statistik om befolkningen eller tidtabeller för bussar.',
 'Det vanligaste sättet är ett diagram. I ett stapeldiagram visar höjden på varje stapel hur många det finns i en grupp, till exempel hur många som cyklar, åker buss eller går till jobbet. I andra diagram ritas varje datapunkt som en prick. Med många datapunkter kan man se ett mönster, till exempel att det blir varmare med åren.',
 'En värmekarta visar mängder med färger i stället för höjd. Ju mörkare färgen är, desto mer finns det där. Man kan till exempel göra en värmekarta över var i en stad det sker flest olyckor.',
 'När man vill visa flera grupper i samma bild kan man färgkoda dem. Varje grupp får en egen färg, och en liten förklaring visar vad färgerna betyder. En infografik går ännu längre: den blandar diagram, enkla figurer och korta texter för att berätta något snabbt.',
 'I dag kan man också be en chattbot att göra ett diagram. Den läser frågan i små bitar som kallas token och svarar på ett människoliknande sätt. Men den kan ha fel, så man måste alltid kontrollera siffrorna själv.'],
 [ch('q1', 'detail', 'Vad visar höjden på en stapel i ett stapeldiagram?', ['Hur många det finns i en grupp', 'Vilken färg gruppen har', 'Var gruppen bor', 'Hur gammal datan är'],
     'I ett stapeldiagram visar höjden på varje stapel hur många det finns i en grupp, till exempel hur många som cyklar, åker buss eller går till jobbet.', '{棒|ぼう}グラフでは、{棒|ぼう}の{高|たか}さがそのグループの{数|かず}を{表|あらわ}します。'),
  tf('q2', 'detail', 'Öppna data kostar pengar att använda.', False,
     'Ofta kommer datan från öppna data, som myndigheter lägger ut på nätet så att alla får använda den gratis, till exempel statistik om befolkningen eller tidtabeller för bussar.', 'オープンデータは{誰|だれ}でも{無料|むりょう}で{使|つか}えます。'),
  ch('q3', 'usage', 'Vad använder en värmekarta för att visa mängder?', ['Färger', 'Staplar', 'Korta texter', 'Token'],
     'En värmekarta visar mängder med färger i stället för höjd.', 'ヒートマップは{高|たか}さではなく{色|いろ}で{量|りょう}を{表|あらわ}します。'),
  tf('q4', 'inference', 'Utan en förklaring är det svårt att förstå ett färgkodat diagram.', True,
     'Varje grupp får en egen färg, och en liten förklaring visar vad färgerna betyder.', '{色|いろ}の{意味|いみ}を{示|しめ}す{説明|せつめい}がないと、{色分|いろわ}けされたグラフは{理解|りかい}しにくいです。'),
  ch('q5', 'inference', 'Varför ska man kontrollera ett diagram som en chattbot har gjort?', ['Chattboten kan ha fel', 'Chattboten använder inga token', 'Diagrammet blir alltid för litet', 'Chattboten kan inte färgkoda'],
     'Men den kan ha fel, så man måste alltid kontrollera siffrorna själv.', 'AIは{間違|まちが}うことがあるので、{数字|すうじ}は{自分|じぶん}で{確認|かくにん}する{必要|ひつよう}があります。')])
conv = ('Ni pratar om diagram och bilder som ni har sett i tidningar och på nätet.',
 ['Vilken sorts diagram tycker du är lättast att förstå?', 'Har du sett ett diagram som var svårt att förstå eller som lurade dig?',
  'Vad skulle du vilja visa med en värmekarta?', 'Har du låtit en chattbot hjälpa dig med siffror? Hur gick det?'])
fo(188, 'visualisering-av-data', 'Visualisering av data', 'データの{可視化|かしか}',
   'Lär dig beskriva olika sätt att visa data som bilder och välja ett sätt som passar det man vill visa.',
   'データを{図|ず}で{表|あらわ}すいろいろな{方法|ほうほう}を{説明|せつめい}し、{示|しめ}したい{内容|ないよう}に{合|あ}った{方法|ほうほう}を{選|えら}べるようになります。',
   'B2', reading, conv, tags=['teknik', 'data', 'diagram'])
