import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.rätt-till-utbildning.1', examples=[{'sv': 'Enligt FN har alla barn rätt till utbildning.', 'ja': '{国連|こくれん}によれば、すべての{子|こ}どもに{教育|きょういく}を{受|う}ける{権利|けんり}があります。'}],
    explanation={'sv': 'Rätt till utbildning är en mänsklig rättighet, och den finns i FN:s avtal om barns rättigheter, som nästan alla länder har skrivit under. Det betyder att staten måste se till att alla barn kan gå i skolan, oavsett om familjen är rik eller fattig.',
    'ja': '{教育|きょういく}を{受|う}ける{権利|けんり}は{人権|じんけん}の{一|ひと}つで、ほとんどすべての{国|くに}が{署名|しょめい}した{国連|こくれん}の「{子|こ}どもの{権利条約|けんりじょうやく}」に{書|か}かれています。{家族|かぞく}が{豊|ゆた}かでも{貧|まず}しくても、すべての{子|こ}どもが{学校|がっこう}に{通|かよ}えるようにすることは、{国|くに}の{責任|せきにん}です。'})

reading = ('Första skoldagen i olika länder', [
 'Skolstarten ser olika ut i olika länder. I Sverige börjar barnen skolan i augusti det år de fyller sex år. Då börjar de i förskoleklass, och skolplikten gäller i tio år. Skolan är avgiftsfri. Den drivs oftast av kommunen, och bara några få skolor är statliga.',
 'I Finland börjar barnen i skolan när de är sju år, men året innan måste de gå i förskolan. Finland har läroplikt i stället för skolplikt. Det betyder att barnen måste lära sig samma saker, men de får också lära sig hemma. Hemundervisning är alltså tillåten. Sedan 2021 gäller läroplikten tills den unga fyller 18 år.',
 'I Japan börjar skolåret i april. Barnen börjar skolan i april året efter att de har fyllt sex år, och skolgången är obligatorisk i nio år. På högstadiet har de flesta elever skoluniform.',
 'I USA börjar de flesta barn skolan när de är fem år. Skolan är avgiftsfri, men en del familjer betalar skolavgift och låter barnen gå i en privatskola. Några elever bor på en internatskola under terminen och åker hem på loven.',
 'Enligt FN har alla barn rätt till utbildning. Ändå finns det i dag många barn i skolåldern som inte går i skolan, och många måste hoppa av skolan för att arbeta. Därför finns det fortfarande vuxna som är analfabeter. Men de flesta människor i världen är i dag läskunniga.',
 ], [
 ch('q1', 'detail', 'När börjar barnen skolan i Japan?', ['I april', 'I augusti', 'I januari', 'I september'],
    'I Japan börjar skolåret i april.',
    '{日本|にほん}では4{月|がつ}に{学年|がくねん}が{始|はじ}まります。', correct=0),
 ch('q2', 'usage', 'Vad betyder det att Finland har läroplikt?', ['Barnen måste lära sig, men inte alltid i en skola', 'Barnen måste gå i skolan i tio år', 'Skolan kostar pengar', 'Barnen får sluta skolan när de vill'],
    'Det betyder att barnen måste lära sig samma saker, men de får också lära sig hemma.',
    '{学|まな}ぶ{義務|ぎむ}はありますが、{家庭|かてい}で{学|まな}ぶこともできます。', correct=0),
 ch('q3', 'detail', 'Vilka barn går i en privatskola i USA?', ['Barn vars familjer betalar skolavgift', 'Alla barn', 'Bara barn som är fem år', 'Barn som bor utomlands'],
    'Skolan är avgiftsfri, men en del familjer betalar skolavgift och låter barnen gå i en privatskola.',
    '{学費|がくひ}を{払|はら}う{家族|かぞく}の{子|こ}どもです。', correct=3),
 tf('q4', 'detail', 'Skolan i Sverige är avgiftsfri.', True,
    'Skolan är avgiftsfri.',
    'スウェーデンの{学校|がっこう}は{無料|むりょう}です。'),
 tf('q5', 'inference', 'Alla barn i världen går i skolan i dag.', False,
    'Ändå finns det i dag många barn i skolåldern som inte går i skolan, och många måste hoppa av skolan för att arbeta.',
    '{学校|がっこう}に{通|かよ}っていない{子|こ}どもがまだ{多|おお}くいます。'),
 ])
conv = ('Ni jämför skolstarten och skolplikten i olika länder.', ['Hur gammal var du när du började skolan?', 'Hade du skoluniform? Vad tycker du om skoluniformer?', 'Vad tycker du om hemundervisning?', 'Borde skolan alltid vara avgiftsfri?'])
fo(186, 'skolstart-och-skolplikt', 'Skolstart och skolplikt', '{入学|にゅうがく}と{就学義務|しゅうがくぎむ}',
   'Du lär dig hur skolstarten och skolplikten ser ut i Sverige, Finland, Japan och USA, och om barns rätt till utbildning i världen.',
   'スウェーデン、フィンランド、{日本|にほん}、アメリカで、{入学|にゅうがく}と{就学義務|しゅうがくぎむ}がどうなっているかを{学|まな}び、{世界|せかい}の{子|こ}どもの{教育|きょういく}を{受|う}ける{権利|けんり}についても{学|まな}びます。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[{'text': 'Skolplikten i Sverige börjar höstterminen det år barnet fyller sex år och omfattar förskoleklass och grundskola, totalt tio år. Hemundervisning medges bara om det finns synnerliga skäl.', 'source': 'Skollagen (2010:800) 7 kap. och 24 kap. 23 §', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I Finland börjar den grundläggande utbildningen det år barnet fyller sju. Förskoleundervisning året innan är obligatorisk sedan 2015. Finland har läroplikt, som sedan 2021 gäller tills den unga fyller 18 år, och hemundervisning är tillåten.', 'source': 'Läropliktslagen (1214/2020); Utbildningsstyrelsen (Finland)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I Japan börjar skolåret den 1 april. Skolplikten omfattar sex år i grundskolan och tre år i högstadiet, och barnen börjar i april efter att de har fyllt sex år.', 'source': 'Gakkō kyōiku-hō (lagen om skolutbildning); Monbukagakushō (Japans utbildningsministerium)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I Japan har de flesta högstadieskolor skoluniform.', 'source': 'Monbukagakushō (Japans utbildningsministerium)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'I USA börjar de flesta barn i kindergarten vid fem års ålder. Offentliga skolor är avgiftsfria, medan privatskolor tar ut avgifter och en del av dem är internatskolor. Hemundervisning är laglig i alla delstater.', 'source': 'U.S. Department of Education; National Center for Education Statistics', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Enligt FN:s barnkonvention (artikel 28) har varje barn rätt till utbildning. Många barn i skolåldern går ändå inte i skolan, men de flesta vuxna i världen är läskunniga.', 'source': 'FN:s konvention om barnets rättigheter; UNESCO Institute for Statistics', 'checked': '2026-12-03', 'recheck': 'årligen'}])
