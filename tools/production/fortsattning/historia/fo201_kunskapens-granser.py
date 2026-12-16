import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.hermeneutik.1', explanation={'sv': 'Hermeneutik kommer från grekiska och handlade först om hur man skulle tolka gamla texter, till exempel Bibeln och lagar. I dag är det en riktning inom filosofin och i forskning om människor och samhälle. En viktig tanke är att vi alltid tolkar något med hjälp av det vi redan förstår.',
    'ja': '「hermeneutik」（{解釈学|かいしゃくがく}）はギリシャ{語|ご}に{由来|ゆらい}し、もともとは{聖書|せいしょ}や{法律|ほうりつ}などの{古|ふる}い{文章|ぶんしょう}をどう{解釈|かいしゃく}するかを{扱|あつか}っていました。{今日|こんにち}では{哲学|てつがく}や、{人間|にんげん}と{社会|しゃかい}についての{研究|けんきゅう}の{一|ひと}つの{立場|たちば}です。わたしたちはいつも、すでに{理解|りかい}していることを{手|て}がかりに{物事|ものごと}を{解釈|かいしゃく}する、というのが{大切|たいせつ}な{考|かんが}えです。'})
fix('s.relativism.1', examples=[{'sv': 'Relativismen säger att det inte finns någon sanning som gäller för alla.', 'ja': '{相対主義|そうたいしゅぎ}は、すべての{人|ひと}に{当|あ}てはまる{真理|しんり}はないと{主張|しゅちょう}します。'},
    {'sv': 'Enligt en sorts relativism beror rätt och fel på kulturen.', 'ja': 'ある{種|しゅ}の{相対主義|そうたいしゅぎ}によれば、{善悪|ぜんあく}は{文化|ぶんか}によって{変|か}わります。'}],
    explanation={'sv': 'Relativism finns i många former. En del menar att sanning beror på perspektiv, andra att det är rätt och fel som beror på kulturen. Men många menar att tanken motsäger sig själv: om ingen sanning gäller för alla, gäller ju inte heller den tanken för alla.',
    'ja': '「relativism」（{相対主義|そうたいしゅぎ}）にはいろいろな{形|かたち}があります。{真理|しんり}は{視点|してん}によって{変|か}わると{考|かんが}える{人|ひと}もいれば、{文化|ぶんか}によって{変|か}わるのは{善悪|ぜんあく}だと{考|かんが}える{人|ひと}もいます。しかし{多|おお}くの{人|ひと}は、「すべての{人|ひと}に{当|あ}てはまる{真理|しんり}がないなら、その{考|かんが}え{自体|じたい}もすべての{人|ひと}には{当|あ}てはまらない」と、この{考|かんが}えは{自己矛盾|じこむじゅん}していると{指摘|してき}します。'})
fix('s.okunnighet.1', explanation={'sv': 'Upplysningens tänkare såg okunnigheten som ett mörker som höll människorna fast i falska tankar och fördomar. Ljuset var kunskapen och förnuftet. Därför heter rörelsen upplysningen: man ville sprida ljus.',
    'ja': '{啓蒙|けいもう}{思想家|しそうか}たちは、{無知|むち}を、{人々|ひとびと}をまちがった{考|かんが}えや{偏見|へんけん}にしばりつける{暗闇|くらやみ}だと{考|かんが}えました。{光|ひかり}とは{知識|ちしき}と{理性|りせい}のことです。そのため、この{運動|うんどう}は「upplysningen（{光|ひかり}で{照|て}らすこと）」と{呼|よ}ばれます。'})
fix('s.mysterium.1', explanation={'sv': 'Ett mysterium är en gåta som är så stor eller så svår att ingen har kunnat lösa den. Man talar om världens mysterier eller om livets mysterium. Ordet kan också användas om ett brott som polisen inte har kunnat lösa.',
    'ja': '「mysterium」は、{誰|だれ}も{解|と}くことができていないほど{大|おお}きくて{難|むずか}しい{謎|なぞ}です。「världens mysterier（{世界|せかい}の{神秘|しんぴ}）」「livets mysterium（{生命|せいめい}の{神秘|しんぴ}）」のように{言|い}います。{警察|けいさつ}が{解決|かいけつ}できていない{事件|じけん}についても{使|つか}います。'})

reading = ('Det vi inte vet', [
 'Det finns mycket som vi inte vet. En del saker är en gåta för oss i dag, men forskningen kan kanske lösa dem i morgon. Många saker som var oförklarliga förr, till exempel varför människor blev sjuka av pest, kan vi förklara nu.',
 'Andra frågor är större. Hur livet började på jorden är fortfarande ett mysterium. När vi inte har tillräckligt med fakta kan vi bara spekulera. En spekulation kan vara klok, men den är inte kunskap.',
 'Under upplysningen såg många tänkare okunnighet som ett mörker. De menade att kunskap och förnuft kunde lysa upp mörkret och göra människorna friare.',
 'Men kunskap handlar också om tolkning. Hermeneutiken är läran om hur vi tolkar texter och människor. En viktig tanke är att vi alltid tolkar något med hjälp av det vi redan förstår. Därför kan en läsare förstå en text på ett annat sätt än en annan läsare, och förståelsen blir alltid lite individuell.',
 'Relativismen går ett steg längre. Den säger att det som är sant beror på vem man är eller vilken kultur man lever i. Många menar att den tanken motsäger sig själv. En annan fråga är vem som har tolkningsföreträde, alltså vem som får bestämma hur något ska förstås. Det handlar både om kunskap och om makt.',
 ], [
 ch('q1', 'detail', 'Vad är fortfarande ett mysterium enligt texten?', ['Hur livet började på jorden', 'Varför människor blev sjuka av pest', 'Vad upplysningen var', 'Vad hermeneutik är'],
    'Hur livet började på jorden är fortfarande ett mysterium.',
    '{地球|ちきゅう}で{生命|せいめい}がどのように{始|はじ}まったかは、いまだに{謎|なぞ}です。'),
 ch('q2', 'usage', 'Vad gör man när man spekulerar?', ['Funderar utan att ha tillräckligt med fakta', 'Visar att något är sant', 'Läser en text högt', 'Bestämmer hur en lag ska förstås'],
    'När vi inte har tillräckligt med fakta kan vi bara spekulera.',
    '「spekulera」は、{十分|じゅうぶん}な{事実|じじつ}がないまま、あれこれ{推測|すいそく}することです。'),
 tf('q3', 'detail', 'Upplysningens tänkare såg okunnighet som ett mörker.', True,
    'Under upplysningen såg många tänkare okunnighet som ett mörker.',
    '{啓蒙|けいもう}{思想家|しそうか}たちは、{無知|むち}を{暗闇|くらやみ}のようなものだと{考|かんが}えました。'),
 ch('q4', 'inference', 'Varför kan två läsare förstå samma text olika?', ['De tolkar med hjälp av det de redan förstår', 'Texten förändras', 'En av dem är lättlurad', 'Bara en av dem kan läsa'],
    'En viktig tanke är att vi alltid tolkar något med hjälp av det vi redan förstår.',
    '{人|ひと}はすでに{理解|りかい}していることを{手|て}がかりに{解釈|かいしゃく}するので、{読|よ}む{人|ひと}によって{理解|りかい}が{違|ちが}います。'),
 tf('q5', 'inference', 'Frågan om tolkningsföreträde handlar bara om kunskap.', False,
    'Det handlar både om kunskap och om makt.',
    '{誰|だれ}が{解釈|かいしゃく}を{決|き}めるかは、{知識|ちしき}だけでなく{権力|けんりょく}の{問題|もんだい}でもあります。'),
 ])
conv = ('Ni pratar om gränserna för vad vi kan veta.',
 ['Vilket mysterium skulle du helst vilja att forskningen löste?', 'När är det bra att spekulera, och när är det dåligt?',
  'Har du och någon annan förstått samma text eller film helt olika? Berätta.', 'Vem tycker du ska ha tolkningsföreträde när man berättar om ett lands historia?'])
fo(201, 'kunskapens-granser', 'Kunskapens gränser', '{知識|ちしき}の{限界|げんかい}',
   'Lär dig resonera om det vi inte vet, skillnaden mellan kunskap och spekulation och hur tolkning och makt hänger ihop.',
   '{私|わたし}たちが{知|し}らないこと、{知識|ちしき}と{推測|すいそく}の{違|ちが}い、そして{解釈|かいしゃく}と{権力|けんりょく}の{関係|かんけい}について{論|ろん}じられるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'kunskapsteori'])
