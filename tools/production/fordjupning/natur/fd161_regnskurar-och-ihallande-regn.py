import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bymoln.1', explanation={'sv': 'Ett bymoln är det största av alla moln. Det börjar som ett stackmoln, men växer högt upp, ibland mer än tio kilometer. Toppen blir ofta platt och bred. Bymoln ger kraftigt regn, hårda vindar och åska. Därför kallas de också åskmoln.',
 'ja': '「bymoln（{積乱雲|せきらんうん}）」は、いちばん{大|おお}きな{雲|くも}です。{積雲|せきうん}から{始|はじ}まり、{高|たか}く{成長|せいちょう}して、{十|じゅう}キロメートルを{超|こ}えることもあります。{上|うえ}の{部分|ぶぶん}は{平|たい}らに{広|ひろ}がることが{多|おお}いです。{激|はげ}しい{雨|あめ}、{強|つよ}い{風|かぜ}、{雷|かみなり}をもたらすので、「åskmoln（{雷雲|らいうん}）」とも{呼|よ}ばれます。'})
fix('s.regnområde.1', explanation={'sv': 'Ett regnområde är en stor yta där det regnar samtidigt, ofta flera hundra kilometer bred. På väderkartor och på bilder från väderradarn syns regnområden som blå eller gröna fält som flyttar sig. Ett regnområde ger oftast ihållande regn, inte korta skurar.',
 'ja': '「regnområde」は、{同時|どうじ}に{雨|あめ}が{降|ふ}っている{広|ひろ}い{地域|ちいき}で、{幅|はば}が{何百|なんびゃく}キロメートルにもなることがあります。{天気図|てんきず}や{気象|きしょう}レーダーの{画像|がぞう}では、{動|うご}いていく{青|あお}や{緑|みどり}の{部分|ぶぶん}として{見|み}えます。{雨域|ういき}はたいてい、にわか{雨|あめ}ではなく{長|なが}く{降|ふ}り{続|つづ}く{雨|あめ}をもたらします。'})
reading = ('Skurar och ihållande regn', [
 'Regn kan komma på olika sätt, och meteorologer skiljer mellan två huvudtyper: skurar och ihållande regn. Skillnaden beror på vilka moln regnet kommer från.',
 'En solig sommardag värmer solen marken, och varm luft stiger uppåt. Luften kyls av, och det bildas vita stackmoln. Om luften är varm och fuktig kan molnen växa snabbt. De tornar upp sig högt på himlen och blir till bymoln, som kan vara över tio kilometer höga. Från ett bymoln kommer en regnskur: det börjar regna plötsligt, och efter en kort stund slutar det.',
 'En regnskur är ofta lokal. Det kan vara ösregn på en gata och torrt på nästa. Ibland blir regnet så kraftigt att avloppen inte hinner ta emot vattnet. Ett sådant skyfall kan fylla källare och tunnlar på några minuter. Därför planerar många städer i dag ytor där vattnet kan samlas.',
 'Ihållande regn ser annorlunda ut. Då ligger ett tjockt molntäcke över himlen, och man ser varken solen eller den blå himlen. Regnet är sällan lika kraftigt som en skur, men det håller på länge. Det kommer från ett regnområde som kan vara flera hundra kilometer brett och som långsamt rör sig över landet.',
 'När meteorologen säger att det blir dagsregn, betyder det alltså att ett regnområde ligger kvar över oss från morgonen till kvällen. Säger hon i stället att det blir skurar, kan man ofta ta en promenad mellan dem, men det är bra att ha ett paraply med sig.'],
 [ch('q1', 'detail', 'Vilka moln ger regnskurar, enligt texten?', ['Bymoln', 'Tunna moln högt upp', 'Ett tjockt molntäcke', 'Moln över havet'],
     'Från ett bymoln kommer en regnskur: det börjar regna plötsligt, och efter en kort stund slutar det.', 'にわか{雨|あめ}は{積乱雲|せきらんうん}から{降|ふ}ります。{急|きゅう}に{降|ふ}り{出|だ}し、しばらくするとやみます。'),
  tf('q2', 'detail', 'Ihållande regn är oftast mer kraftigt än en skur.', False,
     'Regnet är sällan lika kraftigt som en skur, men det håller på länge.', '{長|なが}く{降|ふ}り{続|つづ}く{雨|あめ}は、にわか{雨|あめ}ほど{激|はげ}しくないことが{多|おお}いですが、{長|なが}い{時間|じかん}{続|つづ}きます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Molnen … över bergen.”', ['tornade upp sig', 'låg stilla', 'föll ner', 'gick sönder'],
     'De tornar upp sig högt på himlen och blir till bymoln, som kan vara över tio kilometer höga.', '「torna upp sig」は{雲|くも}が{塔|とう}のように{高|たか}く{盛|も}り{上|あ}がることです。'),
  ch('q4', 'inference', 'Varför kan ett skyfall fylla källare med vatten?', ['Avloppen hinner inte ta emot vattnet', 'Det regnar hela dagen', 'Molntäcket är tjockt', 'Regnområdet rör sig långsamt'],
     'Ibland blir regnet så kraftigt att avloppen inte hinner ta emot vattnet.', '{雨|あめ}があまりに{激|はげ}しいと、{下水|げすい}が{水|みず}を{受|う}け{止|と}めきれません。'),
  tf('q5', 'inference', 'En dag med skurar kan man ofta vara ute en stund utan att bli blöt.', True,
     'Säger hon i stället att det blir skurar, kan man ofta ta en promenad mellan dem, men det är bra att ha ett paraply med sig.', 'にわか{雨|あめ}の{日|ひ}は、{雨|あめ}と{雨|あめ}の{間|あいだ}に{散歩|さんぽ}できることがよくあります。')])
conv = ('Ni pratar om regn och väder i Sverige och i Japan.',
 ['Vilket väder tycker du bäst om, skurar eller dagsregn? Varför?', 'Har du varit ute i ett ösregn? Vad hände?',
  'Hur skiljer sig regnperioden i Japan från regnet i Sverige?', 'Vad kan en stad göra för att klara ett skyfall?'])
fd(161, 'regnskurar-och-ihallande-regn', 'Regnskurar och ihållande regn', 'にわか{雨|あめ}と{降|ふ}り{続|つづ}く{雨|あめ}',
   'Lär dig förklara hur skurar och ihållande regn bildas, beskriva olika moln och förstå vad meteorologen menar i en väderprognos.',
   'にわか{雨|あめ}と{降|ふ}り{続|つづ}く{雨|あめ}がどのようにできるかを{説明|せつめい}し、いろいろな{雲|くも}を{描写|びょうしゃ}し、{天気予報|てんきよほう}の{意味|いみ}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'väder'])
