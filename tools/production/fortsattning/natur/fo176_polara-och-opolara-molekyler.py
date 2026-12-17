import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.ammoniak.1', usageNote={'sv': 'Ammoniak finns också löst i vatten i en del medel som man städar med.',
 'ja': 'アンモニアは、{水|みず}に{溶|と}かした{形|かたち}で{一部|いちぶ}の{掃除用|そうじよう}の{洗剤|せんざい}にも{入|はい}っています。'})
fix('s.ballong.1', examples=[{'sv': 'Barnen gnider en ballong mot håret.', 'ja': '{子|こ}どもたちは{風船|ふうせん}を{髪|かみ}にこすりつけています。'}])
reading = ('Molekyler med plus och minus', [
 'I en kovalent bindning delar två atomer på elektroner, men de delar inte alltid lika. Elektronegativitet är ett mått på hur starkt en atom drar till sig elektronerna i en bindning. Syre har till exempel högre elektronegativitet än väte.',
 'I vatten drar syreatomen elektronerna mot sig. Därför blir syresidan lite negativ och vätesidan lite positiv. En sådan molekyl kallas polär. Ammoniak, som luktar starkt och består av en kväveatom och tre väteatomer, är också polär.',
 'En molekyl kan ha polära bindningar och ändå vara opolär. Koldioxid är rak och symmetrisk, så laddningarna tar ut varandra. I en kulstavsmodell, där atomerna är kulor och bindningarna stavar, ser man formen tydligt. En kalottmodell, med stora kulor som går in i varandra, visar i stället hur mycket plats molekylen tar.',
 'Man kan se att vatten är polärt med ett enkelt försök. Gnid en ballong mot håret och håll den nära en tunn vattenstråle från kranen. Strålen böjer sig mot ballongen, eftersom vattenmolekylerna dras mot laddningen.',
 'Polära och opolära ämnen blandar sig inte gärna. Socker och salt löser sig i vatten, men olja gör det inte. Därför lägger sig oljan överst om man skakar olja och vatten i en burk. Man brukar säga: lika löser lika.'],
 [ch('q1', 'usage', 'Vad är elektronegativitet?', ['Hur starkt en atom drar till sig elektronerna i en bindning', 'Hur tung en atom är', 'Hur många atomer en molekyl har', 'Hur snabbt en molekyl rör sig'],
     'Elektronegativitet är ett mått på hur starkt en atom drar till sig elektronerna i en bindning.', '{電気陰性度|でんきいんせいど}は、{原子|げんし}が{結合|けつごう}の{電子|でんし}をどれだけ{強|つよ}く{引|ひ}きつけるかを{表|あらわ}します。'),
  ch('q2', 'detail', 'Varför är koldioxid opolär?', ['Molekylen är rak och symmetrisk', 'Den har inga bindningar', 'Den luktar starkt', 'Den löser sig i vatten'],
     'Koldioxid är rak och symmetrisk, så laddningarna tar ut varandra.', '{二酸化炭素|にさんかたんそ}はまっすぐで{対称|たいしょう}なので、{電荷|でんか}が{打|う}ち{消|け}し{合|あ}います。'),
  tf('q3', 'detail', 'En kalottmodell visar hur mycket plats molekylen tar.', True,
     'En kalottmodell, med stora kulor som går in i varandra, visar i stället hur mycket plats molekylen tar.', '{空間充填|くうかんじゅうてん}モデルは、{分子|ぶんし}がどれくらい{場所|ばしょ}をとるかを{示|しめ}します。'),
  tf('q4', 'inference', 'En stråle av olja skulle böja sig lika mycket mot ballongen som vatten.', False,
     'Strålen böjer sig mot ballongen, eftersom vattenmolekylerna dras mot laddningen.', '{水|みず}が{曲|ま}がるのは{分子|ぶんし}に{極性|きょくせい}があるからです。{無極性|むきょくせい}の{油|あぶら}はほとんど{曲|ま}がりません。'),
  ch('q5', 'detail', 'Vad händer om man skakar olja och vatten i en burk?', ['Oljan lägger sig överst', 'Oljan löser sig i vattnet', 'Vattnet lägger sig överst', 'Allt blir till gas'],
     'Därför lägger sig oljan överst om man skakar olja och vatten i en burk.', '{油|あぶら}と{水|みず}は{混|ま}ざらないので、{油|あぶら}が{上|うえ}に{浮|う}きます。')])
conv = ('Ni pratar om försök och kemi i köket.',
 ['Har du provat försöket med ballongen och vattnet? Vad hände?', 'Vilka ämnen i köket löser sig i vatten, och vilka gör det inte?',
  'Hur tar du bort en fettfläck från en tröja?', 'Vilken molekylmodell tycker du är lättast att förstå?'])
fo(176, 'polara-och-opolara-molekyler', 'Polära och opolära molekyler', '{極性分子|きょくせいぶんし}と{無極性分子|むきょくせいぶんし}',
   'Lär dig förklara varför vissa molekyler har en positiv och en negativ sida och varför olja och vatten inte blandar sig.',
   'なぜ{一部|いちぶ}の{分子|ぶんし}にプラスとマイナスの{側|がわ}があるのか、そしてなぜ{油|あぶら}と{水|みず}が{混|ま}ざらないのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'molekyler'])
