import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.envishet.1', synonyms=[{'senseId': 's.ihärdig.1', 'relation': 'near'}, {'senseId': 's.uthållig.1', 'relation': 'near'}], explanation={'sv': 'Envishet betyder att man inte ger upp och inte ändrar sig, även när det är svårt. Det kan vara positivt, när någon fortsätter tills de lyckas, men också negativt, när någon inte vill lyssna på andra. Många som har lyckats i livet säger att envishet har varit viktigt för dem.',
 'ja': '「envishet」は、{難|むずか}しくてもあきらめず、{考|かんが}えを{変|か}えないことです。うまくいくまで{続|つづ}けるというよい{意味|いみ}のことも、ほかの{人|ひと}の{言|い}うことを{聞|き}かないという{悪|わる}い{意味|いみ}のこともあります。{人生|じんせい}で{成功|せいこう}した{人|ひと}の{多|おお}くは、{粘|ねば}り{強|づよ}さが{大切|たいせつ}だったと{言|い}います。'},
 usageNote={'sv': 'Envishet kan vara både bra och dåligt. Den som är envis fortsätter mot sitt mål, men lyssnar kanske inte alltid på andra.',
 'ja': '「envishet」はよい{意味|いみ}にも{悪|わる}い{意味|いみ}にもなります。{頑固|がんこ}な{人|ひと}は{目標|もくひょう}に{向|む}かって{続|つづ}けますが、いつもほかの{人|ひと}の{話|はなし}を{聞|き}くとは{限|かぎ}りません。'})

reading = ('Karin tar körkort', [
 'Karin övar för att ta körkort. Hennes lärare Lars är mycket tålmodig. Han förklarar samma sak många gånger och blir aldrig arg.',
 'Karin är mer otålig. Hon vill kunna allt direkt. När bilen stannar i en backe börjar hon stressa. Hennes otålighet gör det svårare.',
 'En dag är Lars nära att tappa tålamodet, när Karin kör mot rött ljus. Hon får dåligt samvete. – Förlåt, jag tänkte på något annat, säger hon. – Det kan hända alla, säger Lars lugnt. Men det är bra att ditt samvete säger ifrån.',
 'Karin har också skuldkänslor mot sin familj, för hon övar mycket och är sällan hemma på kvällarna. Men hon är envis, och hennes envishet hjälper henne.',
 'Kvällen före provet känner hon sig rastlös. Hon kan inte sitta still, så hon går ut och springer för att bli av med sin rastlöshet. Nästa dag klarar hon provet och får sitt körkort.'],
 [ch('q1', 'detail', 'Hur är Karins lärare?', ['Mycket tålmodig', 'Otålig', 'Arg', 'Tyst'],
     'Hennes lärare Lars är mycket tålmodig.', '{先生|せんせい}のラーシュはとても{我慢強|がまんづよ}い{人|ひと}です。'),
  tf('q2', 'detail', 'Karin vill lära sig långsamt.', False,
     'Hon vill kunna allt direkt.', 'カーリンはすぐに{何|なん}でもできるようになりたいと{思|おも}っています。'),
  ch('q3', 'usage', 'Varför får Karin dåligt samvete?', ['Hon har kört mot rött ljus', 'Hon har glömt sitt körkort', 'Hon har varit sjuk', 'Hon har kört för långsamt'],
     'En dag är Lars nära att tappa tålamodet, när Karin kör mot rött ljus.', '{赤信号|あかしんごう}を{無視|むし}して{走|はし}ってしまったので、{後|うし}ろめたく{感|かん}じます。'),
  ch('q4', 'inference', 'Varför har Karin skuldkänslor mot sin familj?', ['Hon är sällan hemma på kvällarna', 'Hon har lånat deras bil', 'Hon har glömt en födelsedag', 'Hon har varit arg på dem'],
     'Karin har också skuldkänslor mot sin familj, för hon övar mycket och är sällan hemma på kvällarna.', 'たくさん{練習|れんしゅう}して{夜|よる}はあまり{家|いえ}にいないので、{家族|かぞく}に{罪悪感|ざいあくかん}を{感|かん}じています。'),
  tf('q5', 'detail', 'Karin springer kvällen före provet.', True,
     'Hon kan inte sitta still, så hon går ut och springer för att bli av med sin rastlöshet.', 'じっとしていられないので、{落|お}ち{着|つ}かない{気持|きも}ちをなくすために{走|はし}りに{行|い}きます。'),
 ])
conv = ('Ni pratar om tålamod, otålighet och dåligt samvete.',
 ['Är du tålmodig eller otålig? När märks det?', 'Vad gör du när du känner dig rastlös?',
  'När fick du dåligt samvete senast?', 'Är envishet något bra eller dåligt, tycker du?'])
v2(181, 'talamod-och-daligt-samvete', 'Tålamod och dåligt samvete', '{我慢強|がまんづよ}さと{後|うし}ろめたさ',
   'Lär dig beskriva hur tålmodig, otålig eller envis någon är, och säga att du har dåligt samvete för något.',
   '{我慢強|がまんづよ}いか、せっかちか、{頑固|がんこ}かを{説明|せつめい}し、{何|なに}かについて{後|うし}ろめたく{思|おも}っていると{言|い}えるようになります。',
   'B1', reading, conv, tags=['personlighet', 'känslor'])
