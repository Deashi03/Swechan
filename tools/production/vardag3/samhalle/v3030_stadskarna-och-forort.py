import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.stadsdelscentrum.1', defSv='Ett litet centrum i en stadsdel eller förort, med butiker, en vårdcentral och ofta en station.',
    defJa='{地区|ちく}や{郊外|こうがい}にある{小|ちい}さな{中心地|ちゅうしんち}。{店|みせ}や{診療所|しんりょうじょ}があり、よく{駅|えき}もある。',
    examples=[{'sv': 'I stadsdelscentrumet finns en matbutik, ett bibliotek och en pizzeria.', 'ja': '{地区|ちく}センターには、スーパーと{図書館|としょかん}とピザ{屋|や}があります。'},
              {'sv': 'Biblioteket flyttar till ett nytt stadsdelscentrum.', 'ja': '{図書館|としょかん}は{新|あたら}しい{地区|ちく}センターに{移|うつ}ります。'}])
fix('s.tätort.1', explanation={'sv': 'Tätort är ett ord som myndigheterna använder i statistiken. En tätort är en grupp hus där det bor minst 200 personer och där husen normalt inte ligger mer än 200 meter från varandra. Både en liten by och Stockholm räknas alltså som tätorter. Motsatsen är landsbygd eller glesbygd.',
 'ja': '「tätort」は、スウェーデンの{役所|やくしょ}が{統計|とうけい}で{使|つか}う{言葉|ことば}です。200{人|にん}{以上|いじょう}が{住|す}み、{家|いえ}と{家|いえ}の{間|あいだ}がふつう200メートル{以内|いない}の{家|いえ}の{集|あつ}まりを{指|さ}します。つまり、{小|ちい}さな{村|むら}もストックホルムも tätort に{数|かぞ}えられます。{反対|はんたい}の{言葉|ことば}は「landsbygd（{田舎|いなか}）」や「glesbygd（{過疎|かそ}{地域|ちいき}）」です。'})
reading = ('Från innerstaden till förorten', [
 'Sofia har vuxit upp i en småstad i Småland. Där fanns en liten stadskärna med ett torg, en kyrka och några gamla gator. På lördagarna åkte alla in till centrum för att handla. Staden var en tätort med ungefär 8 000 invånare.',
 'När Sofia började studera flyttade hon till en storstad. Först bodde hon i innerstaden. Den var tätbebyggd, med höga hus nära varandra, och det fanns alltid mycket folk på gatorna. Men hyran var hög, och lägenheten var bara 25 kvadratmeter.',
 'Nu bor Sofia och hennes familj i en förort långt från centrum. Området byggdes under miljonprogrammet, och de flesta bor i stora hyreshus. Mitt i stadsdelen finns ett stadsdelscentrum med en matbutik, en vårdcentral och en station för pendeltåget.',
 'Varje morgon pendlar Sofia in till sitt jobb i stadshuset, där hon förbereder kommunens sammanträden i sessionssalen. På samma gata ligger flera myndighetskontor. En del säger att förorten är en sovstad, eftersom så många bara sover där. Men Sofia håller inte med. – Här finns föreningar, idrottsplatser och massor av barn, säger hon.',
 'På helgerna åker familjen ibland till ett stort köpcentrum utanför staden. Men oftast stannar de hemma i stadsdelen. – Jag trodde att jag skulle sakna innerstaden, säger Sofia. Men här har vi mer plats och mer natur.'],
 [ch('q1', 'detail', 'Var växte Sofia upp?', ['I en småstad i Småland', 'I innerstaden i en storstad', 'I en förort', 'På landsbygden i Norrland'],
     'Sofia har vuxit upp i en småstad i Småland.', 'ソフィアはスモーランドの{小|ちい}さな{町|まち}で{育|そだ}ちました。'),
  ch('q2', 'inference', 'Varför var det svårt att bo i innerstaden?', ['Hyran var hög och lägenheten liten.', 'Det fanns inga butiker.', 'Det var för långt till jobbet.', 'Det var för tyst.'],
     'Men hyran var hög, och lägenheten var bara 25 kvadratmeter.', '{家賃|やちん}が{高|たか}く、{部屋|へや}が{狭|せま}かったからです。'),
  ch('q3', 'usage', 'Varför kallar en del förorten för en sovstad?', ['Många bara sover där och arbetar någon annanstans.', 'Alla går och lägger sig tidigt.', 'Det finns många hotell.', 'Det är mörkt på kvällarna.'],
     'En del säger att förorten är en sovstad, eftersom så många bara sover där.', '{多|おお}くの{人|ひと}がそこでは{寝|ね}るだけで、{仕事|しごと}はほかの{場所|ばしょ}でしているからです。'),
  tf('q4', 'detail', 'Sofia arbetar i stadshuset.', True,
     'Varje morgon pendlar Sofia in till sitt jobb i stadshuset, där hon förbereder kommunens sammanträden i sessionssalen.', 'ソフィアは{市庁舎|しちょうしゃ}で{働|はたら}いていて、{議場|ぎじょう}での{会議|かいぎ}の{準備|じゅんび}をしています。'),
  tf('q5', 'inference', 'Sofia vill helst flytta tillbaka till innerstaden.', False,
     'Men här har vi mer plats och mer natur.', 'ソフィアは{今|いま}の{郊外|こうがい}の{生活|せいかつ}に{満足|まんぞく}しています。')])
conv = ('Ni jämför att bo i stadskärnan och att bo i en förort.',
 ['Bor du nära centrum eller i en förort?', 'Vad finns i ditt stadsdelscentrum?',
  'Pendlar du till jobbet eller skolan? Hur lång tid tar det?', 'Vad är bäst med innerstaden, och vad är bäst med förorten?'])
v3(30, 'stadskarna-och-forort', 'Stadskärna och förort', '{町|まち}の{中心部|ちゅうしんぶ}と{郊外|こうがい}',
   'Du lär dig jämföra livet i stadens mitt med livet i en förort, berätta var du bor och prata om pendling, bostäder och kommunens hus i olika delar av staden.',
   '{町|まち}の{中心|ちゅうしん}と{郊外|こうがい}の{暮|く}らしを{比|くら}べ、{自分|じぶん}がどこに{住|す}んでいるかを{説明|せつめい}し、{町|まち}のいろいろな{地区|ちく}の{通勤|つうきん}、{住宅|じゅうたく}、{市|し}の{建物|たてもの}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'stad', 'samhälle'],
   factSources=[('En tätort har minst 200 invånare och normalt högst 200 meter mellan husen.', 'SCB, Tätorter – definition', 'aldrig')])
