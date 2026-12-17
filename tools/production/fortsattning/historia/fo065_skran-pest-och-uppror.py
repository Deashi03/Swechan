import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.gesäll.1', explanation={'sv': 'I hantverk fanns förr tre steg. Först var man lärling och lärde sig yrket. När lärlingen klarade ett prov blev hen gesäll och fick arbeta själv för lön, ofta i olika städer. Till det högsta steget kom man först efter ännu ett svårt prov.',
    'ja': '{昔|むかし}の{手仕事|てしごと}には{三|みっ}つの{段階|だんかい}がありました。まず「lärling（{見習|みなら}い）」として{仕事|しごと}を{学|まな}びます。{見習|みなら}いが{試験|しけん}に{合格|ごうかく}すると「gesäll（{職人|しょくにん}）」になり、{給料|きゅうりょう}をもらって{一人|ひとり}で{働|はたら}けるようになりました。いろいろな{町|まち}で{働|はたら}くことも{多|おお}かったです。{一番|いちばん}{上|うえ}の{段階|だんかい}には、もう{一|ひと}つ{難|むずか}しい{試験|しけん}に{合格|ごうかく}して、はじめて{上|あ}がることができました。'})
fix('s.mästare.1', defSv='En person som är mycket bra på något.')
fix('s.mästarprov.1', defSv='Ett prov där en gesäll visar att han kan sitt yrke så bra att han kan bli mästare.')
fix('s.monopol.1', examples=[{'sv': 'I Sverige har staten monopol på att sälja vin i butik.', 'ja': 'スウェーデンでは、{店|みせ}でワインを{売|う}るのは{国|くに}の{独占|どくせん}です。'},
    {'sv': 'Tidigare hade staten monopol på att sälja medicin.', 'ja': '{以前|いぜん}は、{薬|くすり}を{売|う}ることは{国|くに}が{独占|どくせん}していました。'}])
fix('s.pest.1', explanation={'sv': 'Pest är en sjukdom som orsakas av en bakterie. Bakterien kan gå över från djur till människor, och sedan mellan människor. Utan medicin dör många av pesten. I dag finns det medicin som hjälper, men sjukdomen finns fortfarande i några delar av världen.',
    'ja': '「pest」は{細菌|さいきん}によって{起|お}こる{病気|びょうき}です。{細菌|さいきん}は{動物|どうぶつ}から{人|ひと}へ、そして{人|ひと}から{人|ひと}へとうつります。{薬|くすり}がなければ、{多|おお}くの{人|ひと}がペストで{亡|な}くなります。{今|いま}は{効|き}く{薬|くすり}がありますが、{世界|せかい}の{一部|いちぶ}の{地域|ちいき}には{今|いま}もこの{病気|びょうき}があります。'})
fix('s.digerdöden.1', defSv='Den stora pesten som dödade en mycket stor del av människorna i Europa i mitten av 1300-talet.',
    explanation={'sv': 'Digerdöden var pest som spred sig över hela Europa åren 1347–1351, och mellan en tredjedel och hälften av alla människor dog. Ordet diger är gammal svenska och betyder stor. Ordet skrivs med liten bokstav och används bara i bestämd form.',
    'ja': '「digerdöden」は、1347{年|ねん}から1351{年|ねん}にかけてヨーロッパ{全体|ぜんたい}に{広|ひろ}がったペストで、{人口|じんこう}の3{分|ぶん}の1から{半分|はんぶん}が{亡|な}くなりました。「diger」は{古|ふる}いスウェーデン{語|ご}で「{大|おお}きい」という{意味|いみ}です。{小文字|こもじ}で{書|か}き、{既知形|きちけい}（-en）だけで{使|つか}います。'})
fix('s.bojkott.1', defSv='När man inte vill köpa något, delta i något eller ha kontakt med någon, för att protestera.',
    defJa='{抗議|こうぎ}のために、{何|なに}かを{買|か}ったり、{参加|さんか}したり、{関|かか}わったりしないこと。',
    usageNote={'sv': 'Bojkott är ett substantiv: en bojkott, bojkotten. Man gör en bojkott av något eller är med i en bojkott.',
    'ja': '「bojkott」は{名詞|めいし}です（en bojkott、bojkotten）。「göra en bojkott av något（{何|なに}かをボイコットする）」「vara med i en bojkott（ボイコットに{加|くわ}わる）」のように{使|つか}います。'})

reading = ('Skrån, pest och uppror', [
 'I medeltidens städer var hantverkarna med i skrån. Ett skrå bestämde vem som fick arbeta i ett yrke. En ung person började som lärling. Efter några år kunde lärlingen bli gesäll och arbeta för lön. För att bli mästare måste gesällen göra ett mästarprov, till exempel ett fint skåp. Bara en mästare fick ha en egen verkstad.',
 'Skråna hade alltså ett slags monopol. Ingen utanför skrået fick sälja samma varor i staden. Det skyddade hantverkarna, men priserna kunde bli höga.',
 'År 1347 kom en epidemi till Europa. Det var pest, och den kallas i dag digerdöden. Pesten följde med fartyg från hamn till hamn, och år 1350 kom den till Sverige. Man tror att mellan en tredjedel och hälften av alla människor i Europa dog.',
 'Efter pesten fanns det för få människor som kunde arbeta. Bönderna ville ha mer betalt, men kungar och herrar ville att allt skulle vara som förut. I England beslutade man år 1380 att beskatta varje vuxen person. Året efter gjorde tusentals bönder uppror. Rebellerna kom in i London, men efter några veckor var upproret över.',
 'Ett uppror är inte det enda sättet att protestera. Man kan också göra en bojkott, alltså sluta köpa av någon eller arbeta för någon. Ordet är mycket yngre än pesten. Det kommer från namnet på en engelsk man som bodde på Irland. År 1880 slutade människorna där att arbeta för honom och handla med honom.',
 ], [
 ch('q1', 'detail', 'Vad måste en gesäll göra för att bli mästare?', ['Göra ett mästarprov', 'Betala skatt till kungen', 'Resa till London', 'Arbeta tio år som lärling'],
    'För att bli mästare måste gesällen göra ett mästarprov, till exempel ett fint skåp.',
    '{親方|おやかた}になるには、{職人|しょくにん}は{親方|おやかた}{試験|しけん}として、たとえば{立派|りっぱ}な{戸棚|とだな}を{作|つく}らなければなりませんでした。'),
 ch('q2', 'usage', 'Vad betyder det att skråna hade ett slags monopol?', ['Bara de fick sälja vissa varor i staden', 'De sålde billigare än andra', 'De köpte varor från andra länder', 'De betalade ingen skatt'],
    'Ingen utanför skrået fick sälja samma varor i staden.',
    'ギルドに{入|はい}っていない{人|ひと}は、{町|まち}で{同|おな}じ{商品|しょうひん}を{売|う}ることができませんでした。つまり{独占|どくせん}です。'),
 tf('q3', 'detail', 'Digerdöden kom till Sverige samma år som den kom till Europa.', False,
    'Pesten följde med fartyg från hamn till hamn, och år 1350 kom den till Sverige.',
    'ペストがヨーロッパに{来|き}たのは1347{年|ねん}で、スウェーデンに{来|き}たのは1350{年|ねん}です。'),
 ch('q4', 'inference', 'Varför ville bönderna ha mer betalt efter pesten?', ['Det fanns för få som kunde arbeta', 'Maten blev billigare', 'Kungen bad dem om det', 'Skråna hjälpte dem'],
    'Efter pesten fanns det för få människor som kunde arbeta.',
    '{働|はたら}ける{人|ひと}が{少|すく}なくなったので、{農民|のうみん}の{仕事|しごと}の{価値|かち}が{上|あ}がったと{考|かんが}えられます。'),
 tf('q5', 'inference', 'Ordet bojkott fanns redan på medeltiden.', False,
    'Ordet är mycket yngre än pesten.',
    '「bojkott」という{言葉|ことば}は1880{年|ねん}のアイルランドの{出来事|できごと}から{生|う}まれたので、{中世|ちゅうせい}にはまだありませんでした。'),
 ])
conv = ('Ni pratar om hur stora sjukdomar och protester har förändrat samhället.',
 ['Finns det yrken i dag som liknar skråna, med lärlingar och prov?', 'Varför tror du att pesten spred sig så snabbt?',
  'När är en bojkott ett bra sätt att protestera?', 'Hur förändras ett samhälle när många människor dör på kort tid?'])
fo(65, 'skran-pest-och-uppror', 'Skrån, pest och uppror', '{同業組合|どうぎょうくみあい}、ペストと{反乱|はんらん}',
   'Lär dig berätta hur hantverkarna arbetade i medeltidens städer, vad digerdöden ledde till och hur människor har protesterat mot makten.',
   '{中世|ちゅうせい}の{町|まち}で{職人|しょくにん}がどのように{働|はたら}いていたか、{黒死病|こくしびょう}が{何|なに}をもたらしたか、そして{人々|ひとびと}が{権力|けんりょく}にどう{抗議|こうぎ}してきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'sjukdom'],
   factSources=[('Digerdöden var en pestpandemi som spred sig över Europa 1347–1351 och nådde Sverige 1350. Mellan en tredjedel och hälften av Europas befolkning dog.', 'Nationalencyklopedin, artikeln digerdöden', 'aldrig'),
    ('Den engelska skatten per person (poll tax) från 1380 utlöste bondeupproret 1381, då rebellerna tog sig in i London; upproret slogs ned inom några veckor.', 'Encyclopaedia Britannica, Peasants’ Revolt', 'aldrig'),
    ('Ordet bojkott kommer från Charles Boycott, en engelsk godsförvaltare på Irland som 1880 utsattes för en bojkott av arrendatorer och arbetare.', 'Nationalencyklopedin, artikeln bojkott', 'aldrig')])
