import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.fritt-fall.1',
    defSv='När något faller bara för att jorden drar det nedåt, och inget annat bromsar det.',
    defJa='{地球|ちきゅう}が{下|した}に{引|ひ}っ{張|ぱ}るためだけに{物|もの}が{落|お}ちていき、ほかに{何|なに}もブレーキにならないこと。',
    examples=[{'sv': 'Stenen är i fritt fall tills den slår i vattnet.', 'ja': '{石|いし}は{水|みず}に{当|あ}たるまで{自由落下|じゆうらっか}します。'},
              {'sv': 'Ett äpple som faller från ett träd är nästan i fritt fall.', 'ja': '{木|き}から{落|お}ちるりんごは、ほぼ{自由落下|じゆうらっか}しています。'}],
    explanation={'sv': 'Fritt fall betyder att något faller och att det bara är jorden som drar i det. Då ökar hastigheten med ungefär 9,8 meter per sekund varje sekund. I verkligheten bromsar luften lite, men för en sten som faller en kort bit kan man räkna med fritt fall.',
                 'ja': '「fritt fall」は、{物|もの}が{落|お}ちるとき、{地球|ちきゅう}が{引|ひ}っ{張|ぱ}る{力|ちから}だけがはたらいていることです。そのとき{速度|そくど}は1{秒|びょう}ごとにおよそ{秒速|びょうそく}9.8メートルずつ{増|ふ}えます。{実際|じっさい}には{空気|くうき}が{少|すこ}しブレーキになりますが、{石|いし}が{短|みじか}い{距離|きょり}を{落|お}ちる{場合|ばあい}は{自由落下|じゆうらっか}と{考|かんが}えてかまいません。'})
fix('s.stoppur.1',
    defSv='En klocka som man trycker på när något börjar och slutar, för att mäta hur lång tid det tar.',
    defJa='{何|なに}かが{始|はじ}まるときと{終|お}わるときに{押|お}して、かかる{時間|じかん}を{測|はか}る{時計|とけい}。',
    examples=[{'sv': 'Hon tryckte på stoppuret när loppet började.', 'ja': '{彼女|かのじょ}はレースが{始|はじ}まったときにストップウォッチを{押|お}しました。'}])
fix('s.kraft.2', defSv='Det som gör att man orkar göra något, i kroppen eller med viljan.',
    defJa='{何|なに}かをするための、{体|からだ}や{心|こころ}の{力|ちから}。')
fix('s.kraft.3', defSv='El, särskilt den el som kommer till hus och byar.',
    defJa='{電気|でんき}。とくに{家|いえ}や{村|むら}に{来|く}る{電気|でんき}。')
fix('s.newton.1', defSv='Det som man mäter kraft i, på samma sätt som man mäter längd i meter.',
    defJa='{力|ちから}を{測|はか}る{単位|たんい}。{長|なが}さをメートルで{測|はか}るのと{同|おな}じように{使|つか}う。',
    explanation={'sv': 'Newton är det som man mäter kraft i, och man skriver det kort N. Det har fått sitt namn efter den engelske fysikern Isaac Newton. Ett föremål med massan 100 gram dras mot jorden med ungefär en newton, alltså ungefär lika mycket som ett litet äpple.',
                 'ja': '「newton」は{力|ちから}を{測|はか}る{単位|たんい}で、{短|みじか}くNと{書|か}きます。イギリスの{物理学者|ぶつりがくしゃ}アイザック・ニュートンにちなんだ{名前|なまえ}です。100グラムの{物|もの}が{地球|ちきゅう}に{引|ひ}っ{張|ぱ}られる{力|ちから}がおよそ1ニュートンで、{小|ちい}さなりんご1{個|こ}くらいの{重|おも}さです。'})
fix('s.vikt.1', examples=[{'sv': 'Väskans vikt är två kilo.', 'ja': 'かばんの{重|おも}さは2キロです。'}])
fix('s.normalkraft.1', explanation={
    'sv': 'Normalkraften verkar alltid rakt ut från ytan. När en kopp står på ett bord drar tyngdkraften koppen nedåt, och normalkraften från bordet trycker uppåt lika mycket. Därför står koppen still.',
    'ja': '「normalkraft」は、いつも{面|めん}から{垂直|すいちょく}にまっすぐはたらく{力|ちから}です。カップがテーブルに{置|お}いてあるとき、{重力|じゅうりょく}はカップを{下|した}に{引|ひ}き、テーブルからの{垂直抗力|すいちょくこうりょく}が{同|おな}じ{大|おお}きさで{上|うえ}に{押|お}します。だからカップは{動|うご}きません。'})
fix('s.friktion.1', examples=[
    {'sv': 'Det är friktionen som gör att skorna inte glider på marken.', 'ja': 'くつが{地面|じめん}で{滑|すべ}らないのは{摩擦|まさつ}のおかげです。'},
    {'sv': 'På isen är friktionen så liten att bilen glider.', 'ja': '{氷|こおり}の{上|うえ}では{摩擦|まさつ}がとても{小|ちい}さいので、{車|くるま}が{滑|すべ}ります。'}])
fix('s.luftmotstånd.1',
    examples=[{'sv': 'Cyklisten böjer sig framåt för att minska luftmotståndet.', 'ja': '{自転車|じてんしゃ}に{乗|の}る{人|ひと}は、{空気抵抗|くうきていこう}を{減|へ}らすために{前|まえ}かがみになります。'},
              {'sv': 'Ett papper faller långsamt, eftersom det har stort luftmotstånd.', 'ja': '{紙|かみ}は{空気抵抗|くうきていこう}が{大|おお}きいので、ゆっくり{落|お}ちます。'}],
    explanation={'sv': 'Luftmotståndet blir större ju snabbare man rör sig och ju större yta man har mot luften. Därför har snabba tåg en smal form längst fram. Om man släpper ett papper och en sten samtidigt, kommer stenen ner först på grund av luftmotståndet.',
                 'ja': '{空気抵抗|くうきていこう}は、{速|はや}く{動|うご}くほど、また{空気|くうき}に{当|あ}たる{面|めん}が{大|おお}きいほど{大|おお}きくなります。そのため、{速|はや}い{列車|れっしゃ}は{先頭|せんとう}が{細|ほそ}い{形|かたち}をしています。{紙|かみ}と{石|いし}を{同時|どうじ}に{落|お}とすと、{空気抵抗|くうきていこう}のために{石|いし}が{先|さき}に{落|お}ちます。'})
reading = ('Krafter omkring oss', [
 'En kraft kan få ett föremål att börja röra sig, ändra fart eller riktning, eller ändra form. Man mäter kraft i newton. Den kraft som drar allt mot jorden kallas tyngdkraft. Ett föremål med massan ett kilo dras mot jorden med ungefär tio newton.',
 'I vardagen säger man att något har en vikt på ett kilo. I fysiken är det massan som mäts i kilo, och tyngden är den kraft som jorden drar med. På månen är tyngdkraften mycket svagare. Där har en sten samma massa som på jorden, men mycket mindre tyngd.',
 'När en kopp står på ett bord, drar tyngdkraften koppen nedåt. Samtidigt trycker bordet uppåt med en normalkraft. De två krafterna är lika stora, och därför står koppen still.',
 'Om man skjuter en låda över golvet, bromsar friktionen. På is är friktionen liten, och därför glider man lätt. När något rör sig genom luften, bromsar luften det också. Det kallas luftmotstånd.',
 'Maja släpper en sten och ett papper samtidigt och mäter tiden med ett stoppur. Stenen är nästan i fritt fall och kommer ner först. Papperet har stort luftmotstånd och faller långsamt. Utan luft skulle båda komma ner samtidigt.'],
 [ch('q1', 'detail', 'Ungefär hur stor är tyngden för ett föremål med massan ett kilo?', ['Tio newton', 'En newton', 'Hundra newton', 'Ett kilo'],
     'Ett föremål med massan ett kilo dras mot jorden med ungefär tio newton.', '{質量|しつりょう}1キロの{物|もの}は、およそ10ニュートンの{力|ちから}で{地球|ちきゅう}に{引|ひ}っ{張|ぱ}られます。'),
  tf('q2', 'inference', 'En sten har mindre massa på månen än på jorden.', False,
     'Där har en sten samma massa som på jorden, men mycket mindre tyngd.', '{月|つき}でも{石|いし}の{質量|しつりょう}は{地球|ちきゅう}と{同|おな}じです。{小|ちい}さくなるのは{重|おも}さ（{重力|じゅうりょく}の{大|おお}きさ）だけです。'),
  ch('q3', 'detail', 'Varför står koppen still på bordet?', ['Tyngdkraften och normalkraften är lika stora', 'Det finns ingen tyngdkraft på bordet', 'Friktionen drar koppen uppåt', 'Koppen har ingen massa'],
     'De två krafterna är lika stora, och därför står koppen still.', '{重力|じゅうりょく}と{垂直抗力|すいちょくこうりょく}が{同|おな}じ{大|おお}きさなので、カップは{動|うご}きません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Man glider lätt på is, eftersom … är liten där.”', ['friktionen', 'tyngden', 'vikten', 'normalkraften'],
     'På is är friktionen liten, och därför glider man lätt.', '{氷|こおり}の{上|うえ}では{摩擦|まさつ}が{小|ちい}さいので、{滑|すべ}りやすいです。'),
  tf('q5', 'detail', 'Papperet kommer ner före stenen.', False,
     'Stenen är nästan i fritt fall och kommer ner först.', '{石|いし}はほぼ{自由落下|じゆうらっか}するので、{先|さき}に{落|お}ちます。{紙|かみ}は{空気抵抗|くうきていこう}が{大|おお}きく、ゆっくり{落|お}ちます。')])
conv = ('Ni pratar om krafter som ni känner i vardagen.',
 ['Var i vardagen märker du friktion, till exempel när du går eller cyklar?', 'Hur skulle det kännas att gå på månen, där tyngdkraften är svagare?',
  'Varför tror du att cyklister böjer sig framåt när de cyklar fort?', 'Säger man vikt eller massa på japanska i vardagen? Är det samma skillnad som på svenska?'])
gk(52, 'kraft-och-massa', 'Kraft och massa', '{力|ちから}と{質量|しつりょう}',
   'Lär dig beskriva vanliga krafter i vardagen, skilja mellan massa och tyngd, och förklara varför olika saker faller olika fort i luften.',
   '{日常|にちじょう}のさまざまな{力|ちから}を{説明|せつめい}し、{質量|しつりょう}と{重|おも}さを{区別|くべつ}し、{空気|くうき}の{中|なか}でものによって{落|お}ちる{速|はや}さがちがう{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'mekanik'])
