import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.stadsstat.1', explanation={
    'sv': 'En stadsstat är en stat som bara består av en stad och området runt den. I det gamla Grekland fanns det hundratals stadsstater, som på det gamla språket i Grekland kallades polis. I dag finns det bara några få stadsstater kvar i världen.',
    'ja': '「stadsstat」は、{一|ひと}つの{都市|とし}とそのまわりの{地域|ちいき}だけでできている{国|くに}です。{古代|こだい}ギリシャには{何百|なんびゃく}もの{都市国家|としこっか}があり、{古代|こだい}ギリシャの{言葉|ことば}で「ポリス」と{呼|よ}ばれていました。{今|いま}でも、{世界|せかい}にはいくつかの{都市国家|としこっか}が{残|のこ}っています。'})
fix('s.halvö.1', examples=[{'sv': 'Grekland ligger på en halvö vid Medelhavet.', 'ja': 'ギリシャは{地中海|ちちゅうかい}に{面|めん}した{半島|はんとう}にあります。'}])
fix('s.sjöfart.1', defSv='När människor och varor reser med fartyg på havet.',
    explanation={'sv': 'Sjöfart betyder all trafik med fartyg på havet: handel och resor. Ordet används både om historia och om i dag, till exempel när man talar om att sjöfarten är dålig för miljön. Ett land med mycket sjöfart har ofta många hamnar.',
                 'ja': '「sjöfart」は、{交易|こうえき}や{旅行|りょこう}など、{海|うみ}の{上|うえ}の{船|ふね}の{行|い}き{来|き}すべてを{表|あらわ}します。{歴史|れきし}の{話|はなし}にも、「{海運|かいうん}は{環境|かんきょう}に{悪|わる}い」のような{現代|げんだい}の{話|はなし}にも{使|つか}います。{海運|かいうん}のさかんな{国|くに}には、たいてい{港|みなと}がたくさんあります。'})
fix('s.styrelseskick.1', defSv='Det sätt som ett land eller en stat styrs på, till exempel med en kung eller som en demokrati.',
    defJa='{王|おう}がいる{国|くに}や{民主制|みんしゅせい}のような、{国|くに}の{治|おさ}め{方|かた}。',
    explanation={'sv': 'Styrelseskick är ett formellt ord för hur makten i ett land är ordnad: vem som bestämmer och hur ledarna får sin makt. Exempel på styrelseskick är diktatur och demokrati, eller att en kung bestämmer. Ett annat ord med nästan samma betydelse är statsskick.',
                 'ja': '「styrelseskick」は、{国|くに}の{権力|けんりょく}がどう{組|く}み{立|た}てられているか、つまり{誰|だれ}が{決|き}めるのか、{指導者|しどうしゃ}がどうやって{権力|けんりょく}を{得|え}るのかを{表|あらわ}すかたい{言葉|ことば}です。{独裁|どくさい}、{民主制|みんしゅせい}、{王|おう}が{決|き}める{体制|たいせい}などがその{例|れい}です。ほとんど{同|おな}じ{意味|いみ}の{言葉|ことば}に「statsskick」があります。'})
fix('s.monarki.1', explanation={
    'sv': 'I en monarki är kungen eller drottningen landets statschef. Sverige, Norge och Danmark är monarkier, men kungen eller drottningen bestämmer inte över landet.',
    'ja': '{君主制|くんしゅせい}では、{国王|こくおう}や{女王|じょおう}が{国家元首|こっかげんしゅ}です。スウェーデン、ノルウェー、デンマークは{君主国|くんしゅこく}ですが、{国王|こくおう}や{女王|じょおう}に{国|くに}を{治|おさ}める{権力|けんりょく}はありません。{日本|にほん}の{天皇|てんのう}も{政治的|せいじてき}な{権力|けんりょく}を{持|も}ちません。'})

reading = ('Grekiska stadsstater', [
 'Antiken är den tid i historien då det gamla Grekland och det gamla Rom var starka. Under antiken fanns det inget land som hette Grekland. I stället fanns det hundratals stadsstater. En stadsstat var en stad med byarna och åkrarna runt omkring, och den styrde sig själv.',
 'Varför blev det så? Grekland är ett bergigt land på en halvö, med många öar. Det var svårt att resa över bergen, och därför var det lättare att resa med båt. Sjöfarten blev mycket viktig. Grekerna handlade med folk runt hela Medelhavet, och många grekiska städer byggdes långt från Grekland.',
 'Stadsstaterna hade olika styrelseskick, alltså olika sätt att styra. I en monarki styrde en kung. I en aristokrati styrde en liten grupp rika och gamla familjer som ägde mycket jord.',
 'I Aten fick med tiden fler människor vara med och bestämma. Där började man med demokrati: de fria män som kom från staden kunde rösta i viktiga frågor. Kvinnor, människor från andra städer och människor som inte var fria fick däremot inte rösta.',
 'Sparta var annorlunda. Där fanns det två kungar samtidigt, och männen måste träna för krig hela livet. Mellan stadsstaterna fanns det ofta krig. Men grekerna kände också att de hörde ihop, eftersom de talade samma språk.'],
 [tf('q1', 'detail', 'Under antiken fanns det ett land som hette Grekland.', False,
     'Under antiken fanns det inget land som hette Grekland.', '{古代|こだい}には、ギリシャという{国|くに}はありませんでした。'),
  ch('q2', 'inference', 'Varför blev sjöfarten så viktig för grekerna?', ['Det var svårt att resa över bergen', 'De hade inga städer', 'Havet var lugnt hela året', 'De ville lämna Grekland'],
     'Det var svårt att resa över bergen, och därför var det lättare att resa med båt.', '{山|やま}を{越|こ}えるのは{大変|たいへん}だったので、{船|ふね}で{移動|いどう}するほうが{楽|らく}だったからです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”När en liten grupp rika familjer styr, kallas styrelseskicket …”', ['aristokrati', 'monarki', 'stadsstat', 'sjöfart'],
     'I en aristokrati styrde en liten grupp rika och gamla familjer som ägde mycket jord.', '{少数|しょうすう}の{裕福|ゆうふく}な{古|ふる}い{家族|かぞく}が{治|おさ}める{体制|たいせい}は「aristokrati（{貴族政|きぞくせい}）」です。'),
  ch('q4', 'detail', 'Vilka fick rösta i Aten?', ['Fria män från staden', 'Alla som bodde i staden', 'Bara kungen', 'Bara kvinnorna'],
     'Där började man med demokrati: de fria män som kom från staden kunde rösta i viktiga frågor.', 'アテネでは、その{町|まち}{出身|しゅっしん}の{自由|じゆう}な{男性|だんせい}が{大切|たいせつ}な{問題|もんだい}について{投票|とうひょう}できました。'),
  tf('q5', 'inference', 'Sparta hade samma styrelseskick som Aten.', False,
     'Sparta var annorlunda.', 'スパルタには{王|おう}が{二人|ふたり}いて、アテネとは{違|ちが}う{体制|たいせい}でした。')])
conv = ('Ni pratar om de grekiska stadsstaterna och om olika sätt att styra.',
 ['Skulle du hellre ha bott i Aten eller i Sparta? Varför?', 'Hur påverkar berg och hav hur människor lever i ditt land?',
  'Vilka styrelseskick finns i världen i dag?', 'Vad är bra och dåligt med att ha en kung eller en kejsare?'])
gk(70, 'grekiska-stadsstater', 'Grekiska stadsstater', '{古代|こだい}ギリシャの{都市国家|としこっか}',
   'Lär dig varför det gamla Grekland bestod av många små stater, hur naturen gjorde havet viktigt och hur staterna styrdes på olika sätt.',
   '{古代|こだい}ギリシャがなぜ{多|おお}くの{小|ちい}さな{国|くに}に{分|わ}かれていたのか、{自然|しぜん}がなぜ{海|うみ}を{大切|たいせつ}にしたのか、そしてそれぞれの{国|くに}がどのように{違|ちが}う{方法|ほうほう}で{治|おさ}められていたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'grekland'],
   factSources=[('I det antika Grekland fanns hundratals självstyrande stadsstater (poleis).', 'Nationalencyklopedin, ”polis (stadsstat)”', 'aldrig'),
                ('I Atens demokrati fick bara fria vuxna män med medborgarskap rösta; Sparta hade två kungar samtidigt.', 'Nationalencyklopedin, ”Aten”, ”Sparta”', 'aldrig')])
