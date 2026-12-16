import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.rovfågel.1', defSv='En fågel som jagar och äter andra djur, till exempel en örn.',
    defJa='ワシなど、ほかの{動物|どうぶつ}を{狩|か}って{食|た}べる{鳥|とり}。')
fix('s.örn.1', explanation={'sv': 'En örn är en stor, stark fågel som jagar andra djur. I Rom var örnen symbolen för hela riket och för armén. Varje stor grupp soldater hade en örn av metall högst upp på sitt viktigaste fälttecken. Att förlora sin örn var en mycket stor skam, och romarna kunde kriga i många år för att få tillbaka den.',
    'ja': '「örn」は、ほかの{動物|どうぶつ}を{狩|か}る{大|おお}きくて{強|つよ}い{鳥|とり}です。ローマでは、{鷲|わし}は{国全体|くにぜんたい}と{軍|ぐん}のしるしでした。{兵士|へいし}の{大|おお}きな{部隊|ぶたい}はそれぞれ、いちばん{大切|たいせつ}な{軍旗|ぐんき}のてっぺんに{金属|きんぞく}の{鷲|わし}をつけていました。{鷲|わし}を{失|うしな}うことは{非常|ひじょう}に{大|おお}きな{恥|はじ}で、ローマ{人|じん}はそれを{取|と}り{戻|もど}すために{何年|なんねん}も{戦|たたか}うことがありました。'})
fix('s.falk.1', examples=[{'sv': 'Borgherren jagade med sin falk.', 'ja': '{城主|じょうしゅ}は{自分|じぶん}のハヤブサで{狩|か}りをしました。'},
    {'sv': 'Falken flög snabbt ner mot en liten fågel.', 'ja': 'ハヤブサは{小|ちい}さな{鳥|とり}に{向|む}かってすばやく{急降下|きゅうこうか}しました。'}])

reading = ('Havsörnen kommer tillbaka', [
 'En kall dag i februari tar Johan med sin dotter Maja till kusten. De har en kamera med sig, för Johan vill visa henne en havsörn. – Det är Sveriges största rovfågel, säger han. Vingbredden är över två meter!',
 'På 1960- och 70-talen var havsörnen nästan borta från Sverige. Miljögifter som DDT och PCB kom ut i havet och samlades i fiskarna som örnarna åt. Äggen blev så tunna att de gick sönder, och nästan inga ungar kom ut.',
 'År 1971 började Naturskyddsföreningen ett projekt för att rädda havsörnen. På vintern lade man ut ren mat åt örnarna, och de farligaste gifterna blev förbjudna. I dag får ingen jaga havsörnen, och det finns åter flera hundra par i landet.',
 'Plötsligt pekar Maja upp mot himlen. En stor fågel flyger runt, runt högt över vattnet. Den har vit stjärt och stor gul näbb. Sedan störtdyker den, och när den flyger upp igen har den en fisk i klorna.',
 'På vägen hem ser de en ormvråk på en stolpe vid vägen. – Den väntar på ett bytesdjur, säger Johan. Kanske en mus. Han berättar om andra rovfåglar: kungsörnen i fjällen och gladan med sin kluvna stjärt. Pilgrimsfalken är en falk som är snabbare än alla andra fåglar när den störtdyker.',
 'Maja vill komma tillbaka nästa vinter. Hon vill se en uggla också, gärna en berguv, för den är Europas största uggla.',
 ], [
  ch('q1', 'detail', 'Varför var havsörnen nästan borta på 1960- och 70-talen?', ['På grund av miljögifter i havet', 'För att folk jagade den', 'För att det var för kallt på vintern', 'För att det fanns för lite fisk'],
     'Miljögifter som DDT och PCB kom ut i havet …', '{海|うみ}に{出|で}た{有害化学物質|ゆうがいかがくぶっしつ}のせいです。'),
  ch('q2', 'detail', 'Vad gjorde man för att rädda havsörnen?', ['Man lade ut ren mat på vintern', 'Man flyttade örnarna till fjällen', 'Man byggde stora burar', 'Man slutade fiska'],
     'På vintern lade man ut ren mat åt örnarna …', '{冬|ふゆ}に{汚染|おせん}されていない{餌|えさ}を{置|お}きました。'),
  ch('q3', 'usage', 'Vad gjorde örnen när den störtdök?', ['Den flög snabbt rakt ner mot vattnet', 'Den satte sig på en stolpe', 'Den flög långsamt i cirklar', 'Den gömde sig i skogen'],
     'Sedan störtdyker den, och när den flyger upp igen har den en fisk i klorna.', '{急降下|きゅうこうか}とは、まっすぐ{下|した}へ{速|はや}く{飛|と}ぶことです。'),
  tf('q4', 'detail', 'Havsörnen som Maja ser har en vit stjärt.', True,
     'Den har vit stjärt och stor gul näbb.', '{尾|お}が{白|しろ}く、くちばしが{黄色|きいろ}いです。'),
  tf('q5', 'inference', 'Man får jaga havsörn i Sverige i dag.', False,
     'I dag får ingen jaga havsörnen …', '{今|いま}は{法律|ほうりつ}で{保護|ほご}されているので、{狩|か}ってはいけません。'),
 ])
conv = ('Ni pratar om rovfåglar och om hur man skyddar dem.',
 ['Har du sett en örn eller en uggla i naturen?', 'Vilken rovfågel tycker du är mest spännande?', 'Varför är det viktigt att skydda rovfåglar?', 'Finns det rovfåglar i staden där du bor?'])
v3(77, 'rovfaglar', 'Rovfåglar', '{猛禽類|もうきんるい}',
   'Lär dig om Sveriges rovfåglar och ugglor, hur de jagar och hur havsörnen räddades när miljögifter nästan hade utrotat den.',
   'スウェーデンの{猛禽類|もうきんるい}とフクロウについて、どのように{狩|か}りをするのか、そして{有害化学物質|ゆうがいかがくぶっしつ}でほとんどいなくなったオジロワシがどのように{救|すく}われたのかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'fåglar'],
   factSources=[{'text': 'Havsörnen minskade kraftigt i Sverige på 1960- och 70-talen, eftersom miljögifter som DDT och PCB gav tunna äggskal. Naturskyddsföreningens Projekt Havsörn startade 1971 och lade bland annat ut giftfri mat på vintern.', 'source': 'Naturskyddsföreningen, ”Projekt Havsörn”', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'I dag finns minst 800 häckande par havsörnar i Sverige. Havsörnen har en vingbredd på omkring 2–2,5 meter och är Sveriges största rovfågel.', 'source': 'SVT, ”Fågelarter som ökar och minskar i Sverige”; Nationalencyklopedin, ”havsörn”', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Alla rovfåglar och ugglor är fridlysta i Sverige.', 'source': 'Jaktlagen (1987:259); Artskyddsförordningen (2007:845)', 'checked': '2026-12-02', 'recheck': 'aldrig'}, {'text': 'Pilgrimsfalken kan nå över 300 km/h när den störtdyker. Berguven är Europas största uggla.', 'source': 'Nationalencyklopedin, ”pilgrimsfalk”, ”berguv”', 'checked': '2026-12-02', 'recheck': 'aldrig'}])
