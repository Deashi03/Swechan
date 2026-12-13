import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.slav.3', defSv='En person som tillhör en stor grupp av folk i Europa, främst i öst.',
    defJa='おもに{東|ひがし}ヨーロッパに{住|す}む、{大|おお}きな{民族|みんぞく}グループに{属|ぞく}する{人|ひと}。',
    examples=[{'sv': 'Många av slaverna bor i Polen och Ryssland.', 'ja': 'スラブ{人|じん}の{多|おお}くはポーランドやロシアに{住|す}んでいます。'}])
fix('s.disciplin.1', examples=[{'sv': 'Man behöver disciplin för att plugga varje dag.', 'ja': '{毎日勉強|まいにちべんきょう}するには{自制心|じせいしん}が{必要|ひつよう}です。'}])
fix('s.utesluta.2', explanation={
    'sv': 'Att utesluta någon betyder att man inte låter personen vara med, eller att man tar bort personen ur en grupp. Man kan utesluta en medlem ur en förening eller ett parti. Det kan också handla om hela grupper, till exempel när kvinnor förr uteslöts från att rösta.',
    'ja': '「utesluta」は、ある{人|ひと}を{仲間|なかま}に{入|い}れない、またはグループから{外|はず}すという{意味|いみ}です。{会|かい}や{政党|せいとう}から{会員|かいいん}を{除名|じょめい}するときに{使|つか}います。{昔|むかし}{女性|じょせい}が{投票|とうひょう}から{締|し}め{出|だ}されていたように、グループ{全体|ぜんたい}について{言|い}うこともあります。'})
fix('s.krigare.1', usageNote={
    'sv': 'En soldat får ofta lön av staten för att vara med i krig. Ordet krigare används mest om historia och om folk där alla män skulle kunna slåss.',
    'ja': '「soldat（{兵士|へいし}）」はたいてい{国|くに}から{給料|きゅうりょう}をもらって{戦争|せんそう}に{参加|さんか}する{人|ひと}です。「krigare」は{主|おも}に{歴史|れきし}の{話|はなし}や、{男性|だんせい}{全員|ぜんいん}が{戦|たたか}えることになっていた{民族|みんぞく}について{使|つか}います。'})

fix('s.disciplin.2', examples=[
 {'sv': 'Maraton är en disciplin i friidrott.', 'ja': 'マラソンは{陸上競技|りくじょうきょうぎ}の{種目|しゅもく}の{一|ひと}つです。'}])
reading = ('Medborgare, slavar och krigare', [
 'I Aten fick alla medborgare vara med i folkförsamlingen. En duktig talare kunde få många att rösta som han ville. Därför var det viktigt att kunna tala väl inför många människor.',
 'Många ämbeten i staden gav man inte till den som var mest känd eller rikast. I stället lottade man om dem bland medborgarna. Så fick alla samma chans att få ett ämbete.',
 'Om folket trodde att en politiker var farlig för demokratin, kunde man landsförvisa honom i tio år. Då skrev varje medborgare ett namn på en lerskärva. Den som fick flest röster måste lämna staden.',
 'Men demokratin var inte för alla. I Aten fanns det många slavar, som ägdes av andra och arbetade utan lön. Folkförsamlingen uteslöt kvinnor, slavar och människor från andra städer.',
 'I Sparta var livet annorlunda. Alla manliga medborgare skulle vara krigare. Pojkarna lämnade sin familj när de var sju år och tränade för att bli soldater. Disciplinen var mycket hård: de skulle följa reglerna och aldrig ge upp.'],
 [ch('q1', 'detail', 'Hur fick man många ämbeten i Aten?', ['Man lottade om dem', 'Man köpte dem', 'Kungen gav dem', 'Man fick dem av sin familj'],
     'I stället lottade man om dem bland medborgarna.', '{市民|しみん}の{中|なか}からくじで{決|き}めていました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Folket kunde … en farlig politiker, så att han måste lämna staden.”', ['landsförvisa', 'lotta', 'träna', 'tala'],
     'Om folket trodde att en politiker var farlig för demokratin, kunde man landsförvisa honom i tio år.', '{危険|きけん}な{政治家|せいじか}を{国|くに}から{出|だ}すことは「landsförvisa（{国外|こくがい}に{追放|ついほう}する）」と{言|い}います。'),
  tf('q3', 'detail', 'Man skrev ett namn på en lerskärva när man röstade om att landsförvisa någon.', True,
     'Då skrev varje medborgare ett namn på en lerskärva.', 'そのとき、{市民|しみん}はそれぞれ{陶片|とうへん}に{名前|なまえ}を{書|か}きました。'),
  tf('q4', 'inference', 'Slavarna i Aten fick vara med i folkförsamlingen.', False,
     'Folkförsamlingen uteslöt kvinnor, slavar och människor från andra städer.', '{女性|じょせい}、{奴隷|どれい}、ほかの{都市|とし}の{人|ひと}は{民会|みんかい}から{締|し}め{出|だ}されていました。'),
  ch('q5', 'inference', 'Varför var det viktigt att vara en bra talare i Aten?', ['En bra talare kunde få många att rösta som han ville', 'Talarna fick lön av staden', 'Bara talare fick rösta', 'Talarna bestämde vem som fick ett ämbete'],
     'En duktig talare kunde få många att rösta som han ville.', 'すぐれた{演説者|えんぜつしゃ}は、{多|おお}くの{人|ひと}に{自分|じぶん}の{望|のぞ}むとおりに{投票|とうひょう}させることができたからです。')])
conv = ('Ni pratar om vem som fick vara med och bestämma i Aten och Sparta.',
 ['Är det en bra idé att lotta om viktiga uppdrag? Varför eller varför inte?', 'Vem skulle du ha skrivit på en lerskärva i dag, om du fick välja en idé i stället för en person?',
  'Vad tycker du om uppfostran i Sparta?', 'Vilka grupper har uteslutits från att rösta i olika länder, och när ändrades det?'])
gk(82, 'medborgare-slavar-och-krigare', 'Medborgare, slavar och krigare', '{市民|しみん}、{奴隷|どれい}、{戦士|せんし}',
   'Lär dig hur demokratin i Aten fungerade i praktiken, vilka som inte fick vara med och hur livet för männen i Sparta byggde på krig och hård disciplin.',
   'アテネの{民主政|みんしゅせい}が{実際|じっさい}にどう{機能|きのう}していたか、だれが{参加|さんか}できなかったか、そしてスパルタの{男性|だんせい}の{生活|せいかつ}がどのように{戦争|せんそう}と{厳|きび}しい{規律|きりつ}の{上|うえ}に{成|な}り{立|た}っていたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'grekland'],
   factSources=[('I Aten lottades de flesta ämbeten bland medborgarna; genom ostrakism kunde en politiker landsförvisas i tio år, och man skrev namnet på en lerskärva.', 'Nationalencyklopedin, ”ostrakism”, ”Aten”', 'aldrig'),
                ('I Sparta lämnade pojkarna familjen vid sju års ålder för en hård militär uppfostran (agoge).', 'Nationalencyklopedin, ”Sparta”', 'aldrig')])
