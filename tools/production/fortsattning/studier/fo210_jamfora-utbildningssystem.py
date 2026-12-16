import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Vilket land har bäst skola?', [
 'Det är svårt att jämföra utbildningssystem. Länderna har olika skolformer, olika betyg och olika regler, och resultaten är inte alltid jämförbara. Därför finns det internationella kunskapsmätningar, där elever i många länder gör samma prov.',
 'Den mest kända kunskapsmätningen görs med några års mellanrum. Där testas elever som är 15 år i läsförståelse, matematik och naturvetenskap. Efter varje kunskapsmätning gör tidningarna en lista där länderna står i ordning. Länder i Asien, till exempel Japan, brukar ligga högt. När Finland fick mycket goda skolresultat i början av 2000-talet ville många lära sig av landets skola.',
 'Utbildningssystemen styrs på olika sätt. Frankrike har ett centraliserat system, där staten bestämmer mycket. Sverige blev mer decentraliserat 1991, när skolan blev kommunal. I Tyskland delas eleverna in i olika skolor redan efter fyra år, men i Sverige och Finland går alla i samma skola i nio år, och det är ovanligt att eleverna delas in efter nivå.',
 'Man jämför också hur många elever det går i en klass, hur många lärare det finns per elev och om utbildningen är avgiftsfri eller avgiftsbelagd. I en del länder finns elitskolor för de bästa eleverna. I Sverige ska skolan vara likvärdig, men skolsegregationen har ökat.',
 'Det bästa sättet att förstå ett annat utbildningssystem är kanske att uppleva det. Många studenter gör en utbytestermin på ett partneruniversitet utomlands, och ofta börjar terminen med en språkkurs. – I Japan hade vi fler föreläsningar och färre seminarier än hemma, berättar Elsa, som läste en termin i Osaka. En sådan erfarenhet visar något som en lista över länder aldrig kan visa.',
 ], [
 ch('q1', 'detail', 'Varför finns det internationella kunskapsmätningar?', ['För att resultaten från olika länder inte alltid är jämförbara', 'För att eleverna ska få högre betyg', 'För att lärarna ska få högre lön', 'För att skolorna ska bli kommunala'],
    'Länderna har olika skolformer, olika betyg och olika regler, och resultaten är inte alltid jämförbara.',
    '{国|くに}によって{結果|けっか}を{比較|ひかく}できないことがあるからです。', correct=2),
 ch('q2', 'detail', 'Vad hände med den svenska skolan 1991?', ['Den blev kommunal', 'Den blev avgiftsbelagd', 'Den blev centraliserad', 'Den fick elitskolor'],
    'Sverige blev mer decentraliserat 1991, när skolan blev kommunal.',
    '{学校|がっこう}が{市町村|しちょうそん}の{管理|かんり}になりました。', correct=0),
 ch('q3', 'usage', 'Vad betyder det att ett system är centraliserat?', ['Att staten bestämmer mycket', 'Att varje skola bestämmer själv', 'Att det inte finns några regler', 'Att skolan kostar pengar'],
    'Frankrike har ett centraliserat system, där staten bestämmer mycket.',
    '{国|くに}が{多|おお}くのことを{決|き}めるということです。', correct=1),
 tf('q4', 'detail', 'I Tyskland delas eleverna in i olika skolor efter fyra år.', True,
    'I Tyskland delas eleverna in i olika skolor redan efter fyra år, men i Sverige och Finland går alla i samma skola i nio år, och det är ovanligt att eleverna delas in efter nivå.',
    'ドイツでは4{年|ねん}{後|ご}に{別|べつ}の{学校|がっこう}に{分|わ}かれます。'),
 tf('q5', 'inference', 'Enligt texten kan en lista över länder visa allt om ett lands skola.', False,
    'En sådan erfarenhet visar något som en lista över länder aldrig kan visa.',
    '{実際|じっさい}の{経験|けいけん}からは、ランキングではわからないことがわかります。'),
 ])
conv = ('Ni jämför utbildningssystem i olika länder.', ['Hur många elever gick i din klass?', 'Är det bra eller dåligt att dela in elever efter nivå?', 'Vad kan Sverige lära sig av skolan i ditt land?', 'Vilket land skulle du vilja göra en utbytestermin i?'])
fo(210, 'jamfora-utbildningssystem', 'Jämföra utbildningssystem', '{教育制度|きょういくせいど}を{比|くら}べる',
   'Du lär dig att jämföra olika länders utbildningssystem: hur de styrs, hur man mäter elevers kunskaper, vad avgifter och skolsegregation betyder och vad man kan lära sig av en termin utomlands.',
   '{国|くに}ごとの{教育制度|きょういくせいど}を{比|くら}べる{方法|ほうほう}を{学|まな}びます。どのように{運営|うんえい}されているか、{生徒|せいと}の{学力|がくりょく}をどう{測|はか}るか、{学費|がくひ}や{学校間|がっこうかん}の{格差|かくさ}がどんな{意味|いみ}を{持|も}つか、そして{海外|かいがい}での{一学期|いちがっき}から{何|なに}が{学|まな}べるかを{扱|あつか}います。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[{'text': 'PISA testar 15-åringar i läsförståelse, matematik och naturvetenskap och har i regel gjorts vart tredje år. Östasiatiska länder som Japan brukar ligga högt, och Finland fick mycket goda resultat i PISA 2000–2006.', 'source': 'OECD, PISA', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Frankrike har ett centraliserat skolsystem med nationella läroplaner och statligt anställda lärare.', 'source': 'Europeiska kommissionen/Eurydice, Frankrike', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Ansvaret för den svenska skolan kommunaliserades 1991, när huvudmannaskapet gick över från staten till kommunerna.', 'source': 'Skolverket; Nationalencyklopedin, uppslagsordet ”kommunalisering”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'I de flesta tyska delstater delas eleverna in i olika skolformer, till exempel Gymnasium, efter fyra års grundskola. Sverige och Finland har en nioårig sammanhållen grundskola.', 'source': 'Kultusministerkonferenz (KMK); Europeiska kommissionen/Eurydice', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Utbildningen ska vara likvärdig, men skolsegregationen i Sverige har ökat sedan 1990-talet.', 'source': 'Skollagen (2010:800) 1 kap. 9 §; Skolverket', 'checked': '2026-12-03', 'recheck': 'årligen'}])
