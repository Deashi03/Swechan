import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.mättad.3', explanation={'sv': 'En mättad färg är så stark som den kan bli: ett rent gult eller ett djupt blått, som färgerna på den svenska flaggan. Om man blandar i grått, vitt eller färgens komplementfärg blir den mindre mättad. Mättad och klar betyder nästan samma sak om färger, men mättad är vanligare när man talar om målningar och foto. Motsatsen är blek.',
    'ja': '「mättad」な{色|いろ}とは、これ{以上|いじょう}{強|つよ}くならないほどの{色|いろ}です。スウェーデンの{国旗|こっき}の{色|いろ}のような、{純粋|じゅんすい}な{青|あお}や{黄色|きいろ}がそうです。{灰色|はいいろ}や{白|しろ}、その{色|いろ}の{補色|ほしょく}を{混|ま}ぜると、{鮮|あざ}やかさが{下|さ}がります。{色|いろ}について「mättad」と「klar」はほぼ{同|おな}じ{意味|いみ}ですが、{絵|え}や{写真|しゃしん}の{話|はなし}では「mättad」のほうがよく{使|つか}われます。{反対|はんたい}は「blek（{淡|あわ}い）」です。'})

reading = ('En kväll med färger', [
 'Den andra kvällen på kursen handlar om färg. Ingrid hänger upp en stor färgcirkel på väggen. – Här är de tre grundfärgerna: röd, gul och blå, säger hon. Av dem kan man blanda nästan alla andra färger.',
 'Aiko får tre små burkar med färg. Hon blandar gult och blått och får ett klart grönt. Ingrid förklarar att grönt, orange och lila är sekundärfärger. – Färgblandning är lite som matlagning, säger hon. Man provar lite i taget.',
 'Sedan pratar de om komplementfärger, som står mitt emot varandra i färgcirkeln: röd och grön, blå och orange, gul och lila. Om man blandar två komplementfärger blir färgen dämpad och nästan grå. Med mycket vitt blir en färg blek.',
 'Ingrid visar två tavlor. Den ena är målad i varma färger, rött, orange och gult, som en solnedgång. Den andra är målad i kalla färger, blått och grönt, som havet en dag i januari. – Vilken av dem känns lugnast? frågar hon.',
 'Aiko berättar att det på japanska finns gamla namn på många nyanser, till exempel för olika slags rött och blått. Hennes egen färgskala brukar vara lugn och lite dämpad. – Men i kväll målar jag med mättade färger, säger hon. Det är roligt att vara färgglad ibland.',
 ], [
  ch('q1', 'detail', 'Vilka är grundfärgerna enligt Ingrid?', ['Röd, gul och blå', 'Röd, grön och blå', 'Svart, vit och grå', 'Orange, grön och lila'],
     'Här är de tre grundfärgerna: röd, gul och blå, säger hon.', '{原色|げんしょく}は{赤|あか}、{黄|き}、{青|あお}です。'),
  ch('q2', 'detail', 'Vad får Aiko när hon blandar gult och blått?', ['Grönt', 'Orange', 'Lila', 'Brunt'],
     'Hon blandar gult och blått och får ett klart grönt.', '{黄色|きいろ}と{青|あお}を{混|ま}ぜると{緑|みどり}になります。'),
  ch('q3', 'usage', 'Vad händer om man blandar två komplementfärger?', ['Färgen blir dämpad och nästan grå', 'Färgen blir mer mättad', 'Färgen blir vit', 'Färgen blir varmare'],
     'Om man blandar två komplementfärger blir färgen dämpad och nästan grå.', '{補色|ほしょく}どうしを{混|ま}ぜると、くすんだ{灰色|はいいろ}に{近|ちか}い{色|いろ}になります。'),
  tf('q4', 'detail', 'Den andra tavlan är målad i varma färger.', False,
     'Den andra är målad i kalla färger, blått och grönt …', '{二|ふた}つ{目|め}の{絵|え}は{寒色|かんしょく}で{描|か}かれています。'),
  tf('q5', 'inference', 'Aiko brukar inte måla med starka färger.', True,
     'Hennes egen färgskala brukar vara lugn och lite dämpad.', 'アイコはふだん、{落|お}ち{着|つ}いたくすんだ{色|いろ}を{使|つか}います。'),
 ])
conv = ('Ni pratar om färger, om att blanda färg och om vilka färger ni tycker om.',
 ['Vilken är din favoritfärg? Varför?', 'Tycker du mest om varma eller kalla färger i ett hem?', 'Har du blandat färger själv, till exempel när du målade som barn?', 'Finns det färger som betyder något särskilt i Japan?'])
v3(48, 'farg-och-fargblandning', 'Färg och färgblandning', '{色|いろ}と{混色|こんしょく}',
   'Lär dig tala om färg när man målar: hur man blandar färger, hur färgcirkeln fungerar och hur man beskriver färger som varma, kalla, starka eller svaga.',
   '{絵|え}をかくときの{色|いろ}について、{色|いろ}の{混|ま}ぜ{方|かた}、{色相環|しきそうかん}のしくみ、そして{色|いろ}を{暖|あたた}かい、{冷|つめ}たい、{強|つよ}い、{弱|よわ}いなどと{表|あらわ}す{方法|ほうほう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['konst', 'kultur', 'färg'],
   factSources=[{'text': 'I måleri är grundfärgerna röd, gul och blå; komplementfärger står mitt emot varandra i färgcirkeln och blir gråaktiga när man blandar dem.', 'source': 'Nationalencyklopedin, uppslagen ”färglära” och ”komplementfärger”', 'checked': '2026-11-27', 'recheck': 'aldrig'}])
