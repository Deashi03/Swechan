import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.jämvikt.1', explanation={
    'sv': 'Jämvikt är ett lite formellt ord. Man talar om jämvikt i naturen, i kroppen, i ekonomin och i fysiken. Om krafterna på ett föremål är i jämvikt, står det still eller rör sig med samma fart. Ordet passar också bra för den kinesiska tanken om yin och yang.',
    'ja': '「jämvikt」は{少|すこ}しかたい{言葉|ことば}です。{自然|しぜん}や{体|からだ}、{経済|けいざい}、{物理|ぶつり}のつり{合|あ}いについて{使|つか}います。{物|もの}にはたらく{力|ちから}がつり{合|あ}っていれば、その{物|もの}は{止|と}まったままか、{同|おな}じ{速|はや}さで{動|うご}き{続|つづ}けます。{陰陽|いんよう}という{中国|ちゅうごく}の{考|かんが}え{方|かた}にもよく{合|あ}う{言葉|ことば}です。'})
fix('s.arbete.1', examples=[
    {'sv': 'Det krävs ett arbete för att lyfta väskan upp på hyllan.', 'ja': 'かばんを{棚|たな}に{持|も}ち{上|あ}げるには{仕事|しごと}が{必要|ひつよう}です。'},
    {'sv': 'Om du bär väskan upp för trappan gör du ett arbete.', 'ja': 'かばんを{持|も}って{階段|かいだん}を{上|のぼ}ると、あなたは{仕事|しごと}をしたことになります。'}])
fix('s.lägesenergi.1', explanation={
    'sv': 'Ju högre upp och ju tyngre ett föremål är, desto större lägesenergi har det. När föremålet faller blir lägesenergin till rörelseenergi. Vattenkraft bygger på lägesenergin i vatten som ligger högt.',
    'ja': '{物|もの}が{高|たか}いところにあるほど、また{重|おも}いほど、{位置|いち}エネルギーは{大|おお}きくなります。{物|もの}が{落|お}ちると、{位置|いち}エネルギーは{運動|うんどう}エネルギーに{変|か}わります。{水力発電|すいりょくはつでん}は、{高|たか}いところにある{水|みず}の{位置|いち}エネルギーを{利用|りよう}しています。'})
fix('s.rörelseenergi.1', explanation={
    'sv': 'Rörelseenergin beror på massan och på hastigheten. Om hastigheten blir dubbelt så stor blir rörelseenergin fyra gånger så stor. Därför blir en olycka i 100 kilometer i timmen mycket värre än en olycka i 50.',
    'ja': '{運動|うんどう}エネルギーは{質量|しつりょう}と{速度|そくど}で{決|き}まります。{速度|そくど}が2{倍|ばい}になると、{運動|うんどう}エネルギーは4{倍|ばい}になります。そのため、{時速|じそく}100キロでの{事故|じこ}は{時速|じそく}50キロでの{事故|じこ}よりずっと{深刻|しんこく}です。'})
fix('s.dynamo.1', explanation={
    'sv': 'En dynamo gör om rörelseenergi till elektrisk energi. Förr hade nästan alla cyklar en dynamo som låg mot hjulet. I dag har många cyklar en dynamo inne i framhjulet eller lampor som inte behöver någon dynamo.',
    'ja': 'ダイナモは{運動|うんどう}エネルギーを{電気|でんき}エネルギーに{変|か}えます。{昔|むかし}はほとんどの{自転車|じてんしゃ}に、{車輪|しゃりん}に{当|あ}てるダイナモがついていました。{今|いま}は{前輪|ぜんりん}の{中|なか}に{組|く}み{込|こ}まれたダイナモや、ダイナモのいらないライトも{多|おお}いです。'})
fix('s.energiomvandling.1', explanation={
    'sv': 'Energi kan aldrig försvinna eller skapas, bara gå över till en annan form. Det kallas energiprincipen. När du cyklar sker flera energiomvandlingar: energin i maten blir till rörelseenergi, och när du bromsar blir rörelseenergin till värme.',
    'ja': 'エネルギーは{消|き}えることも{新|あたら}しく{生|う}まれることもなく、{別|べつ}の{形|かたち}に{変|か}わるだけです。これを「energiprincipen（エネルギー{保存|ほぞん}の{法則|ほうそく}）」と{言|い}います。{自転車|じてんしゃ}をこぐと、{食|た}べ{物|もの}のエネルギーが{運動|うんどう}エネルギーになり、ブレーキをかけると{運動|うんどう}エネルギーが{熱|ねつ}に{変|か}わる、というように{何度|なんど}も{変換|へんかん}が{起|お}こります。'})
fix('s.omvandla.1', explanation={
    'sv': 'Att omvandla något betyder att ändra det så att det blir något helt annat, ofta i en annan form. Man omvandlar ljus till el, eller en gammal fabrik till bostäder. Långt nere i jorden omvandlar hetta och tryck en sorts sten till en ny. Ordet är lite formellt.',
    'ja': '「omvandla」は、{何|なに}かを{変|か}えてまったく{別|べつ}のもの、{別|べつ}の{形|かたち}にすることです。{光|ひかり}を{電気|でんき}に{変|か}えたり、{古|ふる}い{工場|こうじょう}を{住宅|じゅうたく}に{変|か}えたりします。{地下深|ちかふか}くでは、{熱|ねつ}と{圧力|あつりょく}がある{種類|しゅるい}の{石|いし}を{新|あたら}しい{石|いし}に{変|か}えます。{少|すこ}しかたい{言葉|ことば}です。'})
fix('s.verkningsgrad.1',
    examples=[{'sv': 'Den nya maskinen har en hög verkningsgrad.', 'ja': '{新|あたら}しい{機械|きかい}は{効率|こうりつ}が{高|たか}いです。'},
              {'sv': 'En lampa med låg verkningsgrad blir varm men ger lite ljus.', 'ja': '{効率|こうりつ}の{低|ひく}い{電球|でんきゅう}は、{熱|あつ}くなりますが、{光|ひかり}はあまり{出|だ}しません。'}],
    explanation={'sv': 'Verkningsgraden visar hur bra en maskin gör om energin till det man vill ha. En gammal lampa med en tunn tråd som blir het gör om bara cirka fem procent av elen till ljus, och resten blir värme. En motor som går på el kan ha en verkningsgrad på över 90 procent. Ingen maskin kan ha en verkningsgrad på 100 procent.',
                 'ja': '「verkningsgrad」は、{機械|きかい}がエネルギーをどれだけうまく{目的|もくてき}のものに{変|か}えるかを{示|しめ}します。{細|ほそ}い{線|せん}が{熱|あつ}くなる{古|ふる}い{電球|でんきゅう}（{白熱電球|はくねつでんきゅう}）は、{電気|でんき}の{約|やく}5パーセントしか{光|ひかり}に{変|か}えられず、{残|のこ}りは{熱|ねつ}になります。{電気|でんき}モーターの{効率|こうりつ}は90パーセントを{超|こ}えることもあります。{効率|こうりつ}が100パーセントの{機械|きかい}はありません。'})
reading = ('Energi hela dagen', [
 'Ali cyklar till jobbet varje morgon. Kroppen får energi från maten. När han cyklar sker en energiomvandling: energin från maten blir till rörelseenergi. Det är mörkt, så han har lampan på. Den får el från en dynamo som snurrar mot hjulet.',
 'På vägen upp för backen gör Ali ett stort arbete, eftersom han måste lyfta både sig själv och cykeln till en högre höjd. Arbete är kraft gånger sträcka. Uppe på backen har Ali och cykeln mycket lägesenergi.',
 'När han rullar nedför backen omvandlas lägesenergin till rörelseenergi, och farten ökar. När han bromsar blir rörelseenergin till värme på grund av friktionen. Energin försvinner alltså inte. Den går bara över till en annan form.',
 'På jobbet står en tung låda på en hylla. Krafterna på lådan är i jämvikt: tyngdkraften drar nedåt, och hyllan trycker uppåt lika mycket. Ali och en kollega bär två likadana lådor upp för trappan. De gör lika mycket arbete, men kollegan går snabbare. Hon har alltså större effekt, eftersom effekt säger hur snabbt ett arbete görs.',
 'Hemma sätter Ali in en ny lampa. Den har hög verkningsgrad. Den omvandlar en stor del av elen till ljus, och bara lite blir värme. Hans gamla lampa blev i stället mycket varm.'],
 [ch('q1', 'detail', 'Var får lampan på Alis cykel el ifrån?', ['Från en dynamo', 'Från solen', 'Från maten', 'Från backen'],
     'Den får el från en dynamo som snurrar mot hjulet.', '{車輪|しゃりん}に{当|あ}たって{回|まわ}るダイナモから{電気|でんき}をもらいます。'),
  tf('q2', 'inference', 'Energin försvinner när Ali bromsar.', False,
     'Energin försvinner alltså inte.', 'ブレーキをかけると{運動|うんどう}エネルギーは{熱|ねつ}になります。エネルギーは{消|き}えません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Två personer gör samma arbete, men den ena är snabbare. Den snabba har större …”', ['effekt', 'höjd', 'jämvikt', 'verkningsgrad'],
     'Hon har alltså större effekt, eftersom effekt säger hur snabbt ett arbete görs.', '「effekt（{仕事率|しごとりつ}）」は、{仕事|しごと}をどれだけ{速|はや}くするかを{表|あらわ}します。'),
  ch('q4', 'detail', 'Varför ligger lådan still på hyllan?', ['Krafterna på den är i jämvikt', 'Den har ingen massa', 'Den har mycket rörelseenergi', 'Ali håller i den'],
     'Krafterna på lådan är i jämvikt: tyngdkraften drar nedåt, och hyllan trycker uppåt lika mycket.', '{重力|じゅうりょく}が{下|した}に{引|ひ}き、{棚|たな}が{同|おな}じだけ{上|うえ}に{押|お}すので、{力|ちから}がつり{合|あ}っています。'),
  tf('q5', 'inference', 'En lampa med hög verkningsgrad blir mindre varm än en lampa med låg verkningsgrad.', True,
     'Den omvandlar en stor del av elen till ljus, och bara lite blir värme.', '{効率|こうりつ}が{高|たか}いと、{電気|でんき}の{多|おお}くが{光|ひかり}になり、{熱|ねつ}になるのは{少|すこ}しだけです。')])
conv = ('Ni pratar om energi i er vardag.',
 ['Vilka energiomvandlingar sker hemma hos dig under en vanlig dag?', 'Har du en cykel med dynamo eller med lampor som har batteri?',
  'Vad tänker du på när du köper en ny lampa eller en ny maskin till hemmet?', 'Var i ditt land kommer elen ifrån?'])
facts = [
 {'text': 'Arbete = kraft · sträcka, lägesenergi = m · g · h och rörelseenergi = m · v²/2. Om hastigheten fördubblas blir rörelseenergin fyra gånger så stor.', 'source': 'Nationalencyklopedin, uppslagen ”arbete” och ”kinetisk energi”; Skolverket, kursplan i fysik', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 {'text': 'En glödlampa omvandlar bara omkring 5 procent av elen till ljus; resten blir värme. Elmotorer kan ha en verkningsgrad på över 90 procent.', 'source': 'Energimyndigheten, om belysning och elmotorer', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 ('Effekt är arbete per tidsenhet (P = W/t). Energiprincipen: energi kan inte skapas eller förstöras, bara omvandlas.', 'Nationalencyklopedin, uppslagen ”effekt” och ”energiprincipen”', 'aldrig'),
]
gk(139, 'arbete-och-energi', 'Arbete och energi', '{仕事|しごと}とエネルギー',
   'Lär dig hur fysiken beskriver arbete, energi och effekt, och hur energi går över från en form till en annan utan att försvinna.',
   '{物理|ぶつり}で{仕事|しごと}・エネルギー・{仕事率|しごとりつ}をどう{表|あらわ}すか、そしてエネルギーが{消|き}えずに{別|べつ}の{形|かたち}に{変|か}わるしくみを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'energi'], factSources=facts)
