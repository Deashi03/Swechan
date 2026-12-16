import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.besöksnäring.1', examples=[
    {'sv': 'Besöksnäringen behöver mycket personal på sommaren.', 'ja': '{観光産業|かんこうさんぎょう}は{夏|なつ}にたくさんの{人手|ひとで}を{必要|ひつよう}とします。'},
    {'sv': 'En regnig sommar är dålig för besöksnäringen.', 'ja': '{雨|あめ}の{多|おお}い{夏|なつ}は、{観光産業|かんこうさんぎょう}にとってよくありません。'}])
fix('s.storföretag.1', explanation={'sv': 'I ett storföretag arbetar många människor, och det säljer ofta i flera länder. I statistiken räknas ett företag som stort när minst 250 personer arbetar där. Motsatsen är småföretag.',
    'ja': '{大企業|だいきぎょう}では{多|おお}くの{人|ひと}が{働|はたら}いていて、いくつもの{国|くに}で{商品|しょうひん}を{売|う}っていることがよくあります。{統計|とうけい}では、250{人|にん}{以上|いじょう}が{働|はたら}いている{会社|かいしゃ}を{大企業|だいきぎょう}とします。{反対|はんたい}は「småföretag（{小|ちい}さな{会社|かいしゃ}）」です。'})
reading = ('Var arbetar svenskarna?', [
 'Ungefär sju av tio som arbetar i Sverige jobbar i privat sektor, alltså i företag och organisationer som inte ägs av stat, regioner eller kommuner. Några av dem arbetar på ett storföretag med kontor i många länder, men de flesta företag i Sverige är små.',
 'Länge var industrin den viktigaste delen av den svenska ekonomin. Skogsindustrin gör papper och trävaror av träd från de stora skogarna. Gruvindustrin i norr, till exempel i Kiruna, tar upp järn ur marken. Tillverkningsindustrin bygger bilar, maskiner och möbler.',
 'Industrin säljer fortfarande mycket till andra länder. Men i dag behövs färre människor i fabrikerna, eftersom maskiner gör mer av arbetet.',
 'De flesta arbetar i stället i tjänstesektorn. Där säljer man tjänster i stället för saker, till exempel vård, transporter och utbildning. Handeln är en stor del av tjänstesektorn. Partihandeln köper stora mängder varor och säljer dem vidare till butiker. I detaljhandeln säljs varorna sedan till vanliga människor, i butik eller på nätet.',
 'En annan del som har vuxit är besöksnäringen, med hotell, restauranger och museer. Den ger många jobb på sommaren, och i norra Sverige även på vintern.'],
 [ch('q1', 'detail', 'Hur många av dem som arbetar i Sverige jobbar i privat sektor?', ['Ungefär sju av tio', 'Ungefär tre av tio', 'Nästan alla', 'Ungefär hälften'],
     'Ungefär sju av tio som arbetar i Sverige jobbar i privat sektor, alltså i företag och organisationer som inte ägs av stat, regioner eller kommuner.', 'スウェーデンで{働|はたら}く{人|ひと}のおよそ10{人|にん}に7{人|にん}が{民間部門|みんかんぶもん}で{働|はたら}いています。'),
  tf('q2', 'detail', 'Gruvindustrin i norr tar upp järn ur marken.', True,
     'Gruvindustrin i norr, till exempel i Kiruna, tar upp järn ur marken.', '{北部|ほくぶ}の{鉱業|こうぎょう}は、たとえばキルナで{鉄|てつ}を{掘|ほ}り{出|だ}しています。'),
  ch('q3', 'usage', 'Vilken del av handeln säljer varor till butiker?', ['Partihandeln', 'Detaljhandeln', 'Besöksnäringen', 'Skogsindustrin'],
     'Partihandeln köper stora mängder varor och säljer dem vidare till butiker.', '{店|みせ}に{商品|しょうひん}を{売|う}るのは{卸売業|おろしうりぎょう}です。'),
  ch('q4', 'inference', 'Varför behövs färre människor i industrin i dag?', ['Maskiner gör mer av arbetet', 'Industrin säljer inget till andra länder', 'Alla fabriker har stängt', 'Besöksnäringen tar alla jobb'],
     'Men i dag behövs färre människor i fabrikerna, eftersom maskiner gör mer av arbetet.', '{機械|きかい}が{仕事|しごと}の{多|おお}くをするので、{工場|こうじょう}で{働|はたら}く{人|ひと}は{少|すく}なくてすみます。'),
  tf('q5', 'inference', 'En lärare och en sjuksköterska arbetar i tjänstesektorn.', True,
     'Där säljer man tjänster i stället för saker, till exempel vård, transporter och utbildning.', '{医療|いりょう}や{教育|きょういく}はサービスなので、サービス{部門|ぶもん}に{入|はい}ります。')])
conv = ('Ni jämför vilka branscher som är viktiga i Sverige och i Japan.',
 ['Vilken industri är viktigast i ditt land?', 'Skulle du hellre arbeta på ett storföretag eller i ett litet företag? Varför?',
  'Varför tror du att tjänstesektorn har vuxit så mycket?', 'Vad gör besöksnäringen för en stad eller en region?'])
fo(138, 'industri-handel-och-tjanster', 'Industri, handel och tjänster', '{工業|こうぎょう}・{商業|しょうぎょう}・サービス',
   'Lär dig beskriva de stora delarna av den svenska ekonomin och var människor arbetar.',
   'スウェーデン{経済|けいざい}の{主|おも}な{部分|ぶぶん}と、{人々|ひとびと}がどこで{働|はたら}いているかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['ekonomi', 'arbete'])
