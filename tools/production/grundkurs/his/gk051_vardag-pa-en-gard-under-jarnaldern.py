import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.myrmalm.1', explanation={
    'sv': 'Myrmalm bildas när vatten med järn rinner genom blöt mark. Järnet samlas då i små, bruna bitar i jorden. Under järnåldern tog man upp myrmalmen och värmde den i en ugn tills man fick järn. Därför kunde människorna i Norden göra sitt eget järn.',
    'ja': '「myrmalm」は、{鉄分|てつぶん}をふくむ{水|みず}が{湿|しめ}った{土地|とち}を{流|なが}れるときにできます。{鉄|てつ}が{土|つち}の{中|なか}に{小|ちい}さな{茶色|ちゃいろ}のかけらとしてたまります。{鉄器時代|てっきじだい}には、{沼鉄鉱|しょうてっこう}を{掘|ほ}り{出|だ}し、{炉|ろ}で{熱|ねっ}して{鉄|てつ}を{取|と}り{出|だ}しました。そのため、{北欧|ほくおう}の{人々|ひとびと}は{自分|じぶん}たちで{鉄|てつ}を{作|つく}ることができました。'})
fix('s.smedja.1', examples=[
    {'sv': 'Det var varmt i smedjan.', 'ja': '{鍛冶場|かじば}の{中|なか}は{暑|あつ}かったです。'},
    {'sv': 'Från smedjan hördes ljudet när smeden slog på järnet.', 'ja': '{鍛冶場|かじば}から、{鍛冶屋|かじや}が{鉄|てつ}をたたく{音|おと}が{聞|き}こえてきました。'}],
    explanation={'sv': 'I en smedja finns en eld där smeden värmer järnet, ett tungt stycke järn som man slår på och många verktyg. Förr fanns det en smedja i nästan varje by. Ordet används också i namn på platser och gator.',
                 'ja': '{鍛冶場|かじば}には、{鍛冶屋|かじや}が{鉄|てつ}を{熱|ねっ}する{火|ひ}と、その{上|うえ}で{鉄|てつ}をたたく{重|おも}い{鉄|てつ}のかたまり、そしてたくさんの{道具|どうぐ}があります。{昔|むかし}は、ほとんどどの{村|むら}にも{鍛冶場|かじば}がありました。{地名|ちめい}や{通|とお}りの{名前|なまえ}にも{使|つか}われています。'})
fix('s.hantverk.1', defSv='Ett arbete där man gör eller lagar saker med händerna och verktyg, till exempel när man bygger saker av trä.',
    defJa='{木|き}で{物|もの}を{作|つく}るときのように、{手|て}と{道具|どうぐ}を{使|つか}って{物|もの}を{作|つく}ったり{直|なお}したりする{仕事|しごと}。')
fix('s.långhus.2', defSv='Den långa huvuddelen av en kyrka, där människorna sitter.',
    defJa='{教会|きょうかい}の{長|なが}い{中心部分|ちゅうしんぶぶん}で、{人々|ひとびと}が{座|すわ}るところ。',
    examples=[{'sv': 'Långhuset är fullt av människor på julafton.', 'ja': 'クリスマスイブには、{身廊|しんろう}が{人|ひと}でいっぱいになります。'},
              {'sv': 'Långhuset i den stora kyrkan är nästan hundra meter långt.', 'ja': 'その{大|おお}きな{教会|きょうかい}の{身廊|しんろう}は、{長|なが}さが100メートル{近|ちか}くあります。'}])
fix('s.ätt.1', defSv='En stor släkt, som man räknar bakåt i lång tid.', defJa='{長|なが}い{時代|じだい}をさかのぼって{数|かぞ}える、{大|おお}きな{親族|しんぞく}。',
    explanation={'sv': 'En ätt är en släkt som man räknar bakåt i lång tid, ofta från en känd person. Under järnåldern var ätten mycket viktig. Den ägde jorden tillsammans och skulle skydda sina medlemmar. Ordet är gammalt; i dag säger man oftast släkt.',
                 'ja': '「ätt」は、{有名|ゆうめい}な{人物|じんぶつ}などから{長|なが}い{時代|じだい}をさかのぼって{数|かぞ}える{一族|いちぞく}のことです。{鉄器時代|てっきじだい}には{一族|いちぞく}がとても{大切|たいせつ}でした。{土地|とち}を{共同|きょうどう}で{所有|しょゆう}し、{一族|いちぞく}の{者|もの}を{守|まも}る{役目|やくめ}がありました。{古|ふる}い{言葉|ことば}で、{今|いま}はふつう「släkt」と{言|い}います。'})
fix('s.träl.1', explanation={
    'sv': 'Träl är ett gammalt ord i Norden för en person som inte var fri. En träl ägde ingenting och kunde köpas och säljas. Många trälar var människor som hade tagits i krig. I Sverige försvann trälarna under medeltiden.',
    'ja': '「träl」は、{自由|じゆう}のない{人|ひと}、つまり{奴隷|どれい}を{表|あらわ}す{北欧|ほくおう}の{古|ふる}い{言葉|ことば}です。{奴隷|どれい}は{何|なに}も{持|も}たず、{売|う}り{買|か}いされることもありました。{多|おお}くは{戦争|せんそう}でとらえられた{人々|ひとびと}でした。スウェーデンでは、{中世|ちゅうせい}のうちに{奴隷|どれい}はいなくなりました。'})
fix('s.spinna.1', examples=[
    {'sv': 'Hon spann tråd av ull hela kvällen.', 'ja': '{彼女|かのじょ}は{一晩中|ひとばんじゅう}、{羊毛|ようもう}で{糸|いと}を{紡|つむ}ぎました。'},
    {'sv': 'Förr spann man tråd på en spinnrock.', 'ja': '{昔|むかし}は{糸車|いとぐるま}で{糸|いと}を{紡|つむ}いでいました。'}],
    frame={'subject': 'Hon', 'complement': 'tråd'})

reading = ('Vardag på en gård under järnåldern', [
 'Under järnåldern lärde sig människorna i Norden att göra sitt eget järn. De använde myrmalm, ett slags järn som har samlats i blöt mark. Man värmde myrmalmen i en ugn tills man fick järn.',
 'Smeden var en viktig person. I sin smedja värmde han järnet och slog på det tills det fick rätt form. Så gjorde han knivar, yxor och andra redskap. Det var ett hantverk som man måste lära sig under lång tid.',
 'De flesta bodde på gårdar. Familjen bodde i ett långhus, ett långt hus av trä. I ena delen bodde människorna runt härden, och i den andra delen stod boskapen på vintern. Över elden hängde en kittel, där man kokade gröt och soppa.',
 'Alla hade sina uppgifter. Kvinnorna spann tråd av ull och lin, och av tråden gjorde de tyg till kläder. Lin är en växt med blå blommor. Andra arbetade på åkern eller tog hand om djuren.',
 'Gården tillhörde ofta en ätt, alltså en stor släkt. Släkten var mycket viktig och skulle skydda sina medlemmar. Men alla på gården var inte fria. Trälar fick göra det tunga arbetet och kunde köpas och säljas.'],
 [ch('q1', 'detail', 'Vad gjorde man järnet av?', ['Myrmalm', 'Lin', 'Bärnsten', 'Brons'],
     'De använde myrmalm, ett slags järn som har samlats i blöt mark.', '{湿|しめ}った{土地|とち}にたまった{沼鉄鉱|しょうてっこう}を{使|つか}いました。'),
  tf('q2', 'detail', 'Människorna och boskapen bodde i samma långhus.', True,
     'I ena delen bodde människorna runt härden, och i den andra delen stod boskapen på vintern.', '{片側|かたがわ}では{人々|ひとびと}が{炉|ろ}のまわりで{暮|く}らし、もう{片側|かたがわ}には{冬|ふゆ}の{間|あいだ}{家畜|かちく}がいました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Smeden arbetar i sin …”', ['smedja', 'kittel', 'ätt', 'träl'],
     'I sin smedja värmde han järnet och slog på det tills det fick rätt form.', '{鍛冶屋|かじや}が{働|はたら}く{場所|ばしょ}は「smedja（{鍛冶場|かじば}）」です。'),
  ch('q4', 'inference', 'Vad skilde en träl från de andra på gården?', ['Trälen var inte fri', 'Trälen var smed', 'Trälen ägde gården', 'Trälen kom från en rik ätt'],
     'Men alla på gården var inte fria.', '{農場|のうじょう}にいる{人|ひと}が{全員|ぜんいん}{自由|じゆう}だったわけではありません。{奴隷|どれい}は{売|う}り{買|か}いされました。'),
  tf('q5', 'inference', 'Alla kunde arbeta som smed utan att lära sig först.', False,
     'Det var ett hantverk som man måste lära sig under lång tid.', '{鍛冶|かじ}は、{長|なが}い{時間|じかん}をかけて{学|まな}ばなければならない{手仕事|てしごと}でした。')])
conv = ('Ni pratar om hur människor levde på en gård under järnåldern.',
 ['Vilken uppgift på gården hade du helst haft? Varför?', 'Vad är bra och dåligt med att bo med djuren under samma tak?',
  'Vilka hantverk finns fortfarande i dag i ditt land?', 'Är släkten viktig för dig? På vilket sätt?'])
gk(51, 'vardag-pa-en-gard-under-jarnaldern', 'Vardag på en gård under järnåldern', '{鉄器時代|てっきじだい}の{農場|のうじょう}の{暮|く}らし',
   'Lär dig hur människorna på järnåldern gjorde järn, hur de bodde och arbetade på gården och hur släkten och de ofria hade olika plats.',
   '{鉄器時代|てっきじだい}の{人々|ひとびと}がどのように{鉄|てつ}を{作|つく}り、{農場|のうじょう}でどう{暮|く}らし{働|はたら}いたか、そして{一族|いちぞく}と{自由|じゆう}のない{人々|ひとびと}がそれぞれどんな{立場|たちば}にあったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria', 'järnåldern'],
   factSources=[('Under järnåldern framställdes järn i Norden av myrmalm.', 'Nationalencyklopedin, ”myrmalm”', 'aldrig'),
                ('Järnålderns långhus i Skandinavien hade ofta bostad och fähus under samma tak.', 'Statens historiska museer (historiska.se), ”Järnåldern”', 'aldrig'),
                ('Trälar fanns i Norden under järnåldern och vikingatiden; träldomen avskaffades i Sverige under medeltiden.', 'Nationalencyklopedin, ”träl”', 'aldrig')])
