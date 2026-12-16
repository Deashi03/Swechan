import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett folk, en bok och många länder', [
 'Judendomen är en av världens äldsta religioner som tror på en enda Gud. Den viktigaste heliga texten är Toran. Den består av de fem Moseböckerna, som också är de fem första böckerna i den kristna Bibeln. Där berättas hur världen skapades, hur Gud lovade Abraham ett eget land och hur Mose fick lagarna av Gud.',
 'Toran är skriven på hebreiska, ett språk som skrivs från höger till vänster. Under lång tid använde judar hebreiska mest när de bad och studerade. I vardagen talade de språket i det land där de bodde.',
 'Enligt Bibeln var det utlovade landet Kanaan, vid östra Medelhavet. Där byggdes ett tempel i Jerusalem. År 586 före vår tideräkning förstördes templet, och många judar fick leva i exil i Babylon. Senare byggdes ett nytt tempel, men romarna förstörde det år 70.',
 'Efter det bodde de flesta judar i diasporan, i många länder runt Medelhavet, i Mellanöstern och i Europa. De behöll sin religion och sina högtider. I Central- och Östeuropa talade många jiddisch, ett språk som bygger på tyska men skrivs med hebreiska bokstäver. Men judar fick ofta inte samma rättigheter som andra, och i en del städer måste de bo i getton. Ordet kommer från Venedig, där judarna på 1500-talet måste bo i ett eget område.',
 'Under andra världskriget mördades omkring sex miljoner judar. Det kallas Förintelsen. År 1948 grundades staten Israel, där modern hebreiska i dag är det största språket. I Sverige har det funnits judiska församlingar sedan slutet av 1700-talet, och jiddisch är ett av Sveriges fem nationella minoritetsspråk.',
 ], [
  ch('q1', 'detail', 'Vad består Toran av?', ['De fem Moseböckerna', 'Alla böcker i Bibeln', 'Lagar från Babylon', 'Texter på jiddisch'],
     'Den består av de fem Moseböckerna, som också är de fem första böckerna i den kristna Bibeln.', 'トーラーはモーセ{五書|ごしょ}からできていて、キリスト{教|きょう}の{聖書|せいしょ}の{最初|さいしょ}の{五|いつ}つの{書|しょ}でもあります。'),
  tf('q2', 'detail', 'Hebreiska skrivs från vänster till höger.', False,
     'Toran är skriven på hebreiska, ett språk som skrivs från höger till vänster.', 'ヘブライ{語|ご}は{右|みぎ}から{左|ひだり}へ{書|か}きます。'),
  ch('q3', 'detail', 'Varför fick många judar leva i exil i Babylon?', ['Templet i Jerusalem hade förstörts', 'De ville lära sig ett nytt språk', 'Romarna bjöd in dem', 'De letade efter det utlovade landet'],
     'År 586 före vår tideräkning förstördes templet, och många judar fick leva i exil i Babylon.', '{紀元前|きげんぜん}586{年|ねん}にエルサレムの{神殿|しんでん}が{破壊|はかい}され、{多|おお}くのユダヤ{人|じん}がバビロンで{亡命|ぼうめい}{生活|せいかつ}を{送|おく}ることになりました。'),
  ch('q4', 'usage', 'Vilket ord används om ett folk som bor i många länder utanför sitt gamla land?', ['Diaspora', 'Getto', 'Exil', 'Tora'],
     'Efter det bodde de flesta judar i diasporan, i många länder runt Medelhavet, i Mellanöstern och i Europa.', 'その{後|ご}、ほとんどのユダヤ{人|じん}は{地中海|ちちゅうかい}{周辺|しゅうへん}、{中東|ちゅうとう}、ヨーロッパの{多|おお}くの{国|くに}に{散|ち}らばって{暮|く}らしました。これを「diaspora」と{言|い}います。'),
  tf('q5', 'inference', 'Judar i diasporan använde ofta mer än ett språk.', True,
     'Under lång tid använde judar hebreiska mest när de bad och studerade. I vardagen talade de språket i det land där de bodde.', '{祈|いの}りや{学問|がくもん}にはヘブライ{語|ご}を、{日常|にちじょう}には{住|す}んでいる{国|くに}の{言葉|ことば}を{使|つか}っていました。'),
 ])
conv = ('Ni pratar om religioner, språk och folk som har levt i många länder.',
 ['Vad visste du om judisk historia innan du läste texten?', 'Finns det grupper i Japan som har ett eget språk eller en egen kultur?', 'Vad tror du är svårast för ett folk som lever i diasporan?', 'Varför tror du att det är viktigt att minnas Förintelsen?'])
fd(248, 'judisk-historia', 'Judisk historia', 'ユダヤの{歴史|れきし}',
   'Lär dig berätta om judendomens heliga text, om hebreiska och jiddisch och om hur judar kom att leva i många olika länder. Du kan också förklara på svenska vad exil och diaspora betyder i historien.',
   'ユダヤ{教|きょう}の{聖典|せいてん}、ヘブライ{語|ご}とイディッシュ{語|ご}、そしてユダヤ{人|じん}がさまざまな{国|くに}で{暮|く}らすようになった{経緯|けいい}について{説明|せつめい}できるようになります。また、{歴史|れきし}の{中|なか}で「{亡命|ぼうめい}」と「ディアスポラ」が{何|なに}を{意味|いみ}するかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'judendom'])
