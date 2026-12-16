import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ettårig.1',
    defSv='Om en växt: som växer upp ur ett frö, blommar, får frön och dör på ett och samma år.',
    defJa='{植物|しょくぶつ}が、{同|おな}じ{一年|いちねん}のうちに{種|たね}から{育|そだ}ち、{花|はな}を{咲|さ}かせ、{種|たね}をつけて{枯|か}れる。',
    explanation={'sv': 'En ettårig växt lever bara en sommar. Den måste därför sätta frön innan hösten, och nästa år kommer nya plantor från fröna. Många sommarblommor och grönsaker är ettåriga. Motsatsen är växter som lever i många år.',
                 'ja': '「ettårig」の{植物|しょくぶつ}は、ひと{夏|なつ}しか{生|い}きません。そのため{秋|あき}までに{種|たね}をつけなければならず、{次|つぎ}の{年|とし}はその{種|たね}から{新|あたら}しい{苗|なえ}が{出|で}てきます。{夏|なつ}の{花|はな}や{野菜|やさい}の{多|おお}くは{一年草|いちねんそう}です。{反対|はんたい}は、{何年|なんねん}も{生|い}きる{植物|しょくぶつ}です。'})
fix('s.urinvägsinfektion.1',
    defSv='När bakterier kommer in i urinröret eller urinblåsan, så att det svider och man måste kissa ofta.',
    defJa='{細菌|さいきん}が{尿道|にょうどう}や{膀胱|ぼうこう}に{入|はい}って、しみるように{痛|いた}み、{何度|なんど}もトイレに{行|い}きたくなること。')
reading = ('Hur länge lever en organism?', [
 'Livslängd är mycket olika i naturen. Vissa insekter lever bara några dagar, medan en del träd kan bli flera tusen år gamla. Livslängden beror på hur organismen får sin energi, hur den förökar sig och vilka risker den möter.',
 'Bland växterna finns ettåriga och fleråriga arter. En ettårig växt, som solrosen, växer upp ur ett frö, blommar och dör samma år. Bara fröna lever vidare till nästa vår. En flerårig växt, som rabarbern, har en rot som lever kvar under jorden. Ormbunkar är också fleråriga. De har inga blommor utan förökar sig med sporer, och de fanns på jorden långt innan de första blommorna.',
 'Hos laxen hänger livslängden ihop med lekvandringen. Laxen växer upp i havet, men för att lägga ägg simmar den upp i den älv där den själv föddes. Under vandringen äter den inte, och många laxar dör efter leken.',
 'Människans livslängd har blivit mycket längre de senaste hundra åren. En orsak är att kroppen får hjälp när den inte fungerar. Vid varje inandning lyfts bröstkorgen, och luften går ner i lungorna. Lungorna syresätter blodet, som sedan för syret ut i kroppen. Om lungorna inte fungerar, kan läkaren ge extra syre.',
 'En annan orsak är att vi kan bota infektioner. Förr kunde en enkel urinvägsinfektion bli farlig. I dag får man medicin från läkaren och hämtar den på ett apotek. Därför är det viktigt att bakterierna inte blir resistenta mot medicinen.'],
 [ch('q1', 'detail', 'Hur förökar sig ormbunkar?', ['Med sporer', 'Med blommor', 'Med frön', 'Med rötter'],
     'De har inga blommor utan förökar sig med sporer, och de fanns på jorden långt innan de första blommorna.', 'シダには{花|はな}がなく、{胞子|ほうし}で{増|ふ}えます。'),
  tf('q2', 'detail', 'En ettårig växt lever kvar under jorden på vintern.', False,
     'Bara fröna lever vidare till nästa vår.', '{一年草|いちねんそう}は{同|おな}じ{年|とし}に{枯|か}れ、{次|つぎ}の{春|はる}まで{生|い}き{残|のこ}るのは{種|たね}だけです。'),
  ch('q3', 'inference', 'Varför dör många laxar efter leken?', ['De äter inte under vandringen', 'Vattnet i älven är för varmt', 'De blir fångade av fåglar', 'De simmar tillbaka till havet för snabbt'],
     'Under vandringen äter den inte, och många laxar dör efter leken.', 'サケは{遡上|そじょう}の{間|あいだ}は{何|なに}も{食|た}べないので、{多|おお}くは{産卵|さんらん}のあとに{死|し}にます。'),
  ch('q4', 'usage', 'Var syresätts blodet?', ['I lungorna', 'I bröstkorgen', 'I urinblåsan', 'I magen'],
     'Lungorna syresätter blodet, som sedan för syret ut i kroppen.', '{肺|はい}で{血液|けつえき}に{酸素|さんそ}が{送|おく}られ、{血液|けつえき}がその{酸素|さんそ}を{体中|からだじゅう}に{運|はこ}びます。'),
  tf('q5', 'detail', 'Man hämtar medicin från läkaren på ett apotek.', True,
     'I dag får man medicin från läkaren och hämtar den på ett apotek.', '{今|いま}は{医者|いしゃ}に{薬|くすり}を{出|だ}してもらい、{薬局|やっきょく}で{受|う}け{取|と}ります。')])
conv = ('Ni pratar om hur länge växter, djur och människor lever.',
 ['Vilka växter har du hemma eller i trädgården? Är de ettåriga eller fleråriga?', 'Varför tror du att människor lever längre i dag än förr?',
  'Har du sett laxar som simmar uppför en älv?', 'Hur skiljer sig ett apotek i Sverige från ett i Japan?'])
fd(475, 'livslangd-andning-och-halsa', 'Livslängd, andning och hälsa', '{寿命|じゅみょう}、{呼吸|こきゅう}、{健康|けんこう}',
   'Lär dig jämföra hur länge olika växter och djur lever och förklara hur andningen och medicin hjälper människor att leva längre.',
   'さまざまな{植物|しょくぶつ}や{動物|どうぶつ}の{寿命|じゅみょう}を{比|くら}べ、{呼吸|こきゅう}のしくみや{薬|くすり}が{人|ひと}の{長生|ながい}きにどう{役立|やくだ}つかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])
