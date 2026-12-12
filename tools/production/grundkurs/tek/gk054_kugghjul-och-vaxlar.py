import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# "varv", "ratten" och "motorn" är ännu inte kända på vägen.
fix('s.snurra.1', examples=[{'sv': 'Bilens hjul snurrar fort på stora vägar.', 'ja': '{大|おお}きな{道路|どうろ}では、{車|くるま}のタイヤが{速|はや}く{回|まわ}ります。'}])
fix('s.utväxling.1', defSv='Hur många gånger ett kugghjul snurrar runt när ett annat kugghjul som driver det snurrar runt en gång.',
    examples=[{'sv': 'Med en låg utväxling är det lätt att cykla uppför.', 'ja': '{低|ひく}いギア{比|ひ}なら、{自転車|じてんしゃ}で{坂|さか}を{上|のぼ}るのが{楽|らく}です。'},
              {'sv': 'Utväxlingen är ett till tre, så det lilla hjulet snurrar runt tre gånger.', 'ja': 'ギア{比|ひ}は{一対三|いちたいさん}なので、{小|ちい}さい{歯車|はぐるま}は{三回転|さんかいてん}します。'}],
    explanation={'sv': 'Om ett stort kugghjul med 30 kuggar driver ett litet med 10 kuggar, snurrar det lilla runt tre gånger för varje gång som det stora snurrar runt. Då säger man att utväxlingen är ett till tre. På en cykel gör en låg utväxling det lätt att cykla uppför, och en hög utväxling ger fart på plan väg. Utväxlingen är alltså ett förhållande mellan två kugghjul, inte ett läge som man väljer.',
                 'ja': '{歯|は}が30{個|こ}ある{大|おお}きな{歯車|はぐるま}が、{歯|は}が10{個|こ}の{小|ちい}さな{歯車|はぐるま}を{回|まわ}すと、{大|おお}きな{歯車|はぐるま}が{一回転|いっかいてん}するあいだに{小|ちい}さな{歯車|はぐるま}は{三回転|さんかいてん}します。これを「utväxlingen är ett till tre（ギア{比|ひ}は{一対三|いちたいさん}）」と{言|い}います。{自転車|じてんしゃ}では、{低|ひく}いギア{比|ひ}だと{上|のぼ}り{坂|ざか}が{楽|らく}で、{高|たか}いギア{比|ひ}だと{平|たい}らな{道|みち}でスピードが{出|で}ます。つまり「utväxling」は{二|ふた}つの{歯車|はぐるま}の{比|ひ}であって、{自分|じぶん}で{選|えら}ぶギアの{段|だん}ではありません。'})
fix('s.kuggstång.1',
    examples=[{'sv': 'När man svänger med bilen flyttar kuggstången framhjulen åt sidan.', 'ja': '{車|くるま}で{曲|ま}がるとき、ラックが{前輪|ぜんりん}を{横|よこ}に{動|うご}かします。'},
              {'sv': 'Kuggstången var sliten, så verkstaden bytte den.', 'ja': 'ラックがすり{減|へ}っていたので、{整備工場|せいびこうじょう}が{交換|こうかん}しました。'}],
    explanation={'sv': 'En kuggstång gör om en rörelse runt till en rörelse rakt åt sidan. I en bil sitter en kuggstång framme vid hjulen: när du svänger snurrar ett litet kugghjul och skjuter stången åt höger eller vänster, och då vrids framhjulen. Ett kugghjul är runt och snurrar, men en kuggstång är rak och rör sig fram och tillbaka.',
                 'ja': 'ラックは、{回|まわ}る{動|うご}きを{横|よこ}にまっすぐ{動|うご}く{動|うご}きに{変|か}えます。{車|くるま}では{前輪|ぜんりん}の{近|ちか}くにラックがあり、{曲|ま}がるときに{小|ちい}さな{歯車|はぐるま}が{回|まわ}って{棒|ぼう}を{右|みぎ}や{左|ひだり}に{押|お}し、{前輪|ぜんりん}の{向|む}きが{変|か}わります。「kugghjul（{歯車|はぐるま}）」は{丸|まる}くて{回|まわ}りますが、「kuggstång」はまっすぐで、{前後|ぜんご}や{左右|さゆう}に{動|うご}きます。'})
fix('s.urverk.1', explanation={
    'sv': 'I en gammal klocka finns ett urverk med många små kugghjul. Man säger också att något går som ett urverk när det fungerar jämnt och utan problem: Flytten gick som ett urverk. Maskin är ett större ord som kan betyda många olika saker; ett urverk är bara delarna inne i en klocka.',
    'ja': '{古|ふる}い{時計|とけい}の{中|なか}には、たくさんの{小|ちい}さな{歯車|はぐるま}でできた「urverk」があります。また、{物事|ものごと}が{問題|もんだい}なく{順調|じゅんちょう}に{進|すす}むことを「gå som ett urverk（{時計|とけい}のように{正確|せいかく}に{進|すす}む）」と{言|い}います：「Flytten gick som ett urverk（{引|ひ}っ{越|こ}しはとても{順調|じゅんちょう}だった）」。「maskin（{機械|きかい}）」はもっと{広|ひろ}い{意味|いみ}の{言葉|ことば}で、「urverk」は{時計|とけい}の{中|なか}の{部品|ぶひん}だけを{指|さ}します。'})
fix('s.manuell.1', explanation={
    'sv': 'Manuell betyder att en människa gör arbetet själv, med händerna eller vid datorn, i stället för att en maskin gör det. Man talar om manuellt arbete, manuella tester och en bil med manuell växellåda. Motsatsen är automatisk. Man kan också säga: Vi räknade allt manuellt.',
    'ja': '「manuell」は、{機械|きかい}ではなく{人|ひと}が{手|て}やパソコンで{自分|じぶん}で{作業|さぎょう}することを{表|あらわ}します。「manuellt arbete（{手作業|てさぎょう}）」「manuella tester（{手動|しゅどう}テスト）」「manuell växellåda（マニュアルの{変速機|へんそくき}）」のように{使|つか}います。{反対|はんたい}は「automatisk（{自動|じどう}の）」です。「Vi räknade allt manuellt（すべて{手|て}で{計算|けいさん}した）」のようにも{言|い}えます。'})
fix('s.växellåda.1', explanation={
    'sv': 'Växellådan sitter mellan bilens motor och hjulen. I en bil med manuell växellåda byter man växel själv, och i en bil med automatisk växellåda gör växellådan det själv.',
    'ja': 'ギアボックスは{車|くるま}のエンジンと{車輪|しゃりん}のあいだにあります。マニュアル{車|しゃ}では{自分|じぶん}でギアを{変|か}え、オートマ{車|しゃ}ではギアボックスが{自動|じどう}で{変|か}えます。'})

reading = ('Hur kugghjul arbetar', [
 'En maskin är en sak med delar som rör sig och gör ett arbete åt oss. I många maskiner finns kugghjul. Ett kugghjul är ett hjul med små delar runt kanten. Varje sådan del kallas en kugge. När två kugghjul sitter mot varandra går kuggarna in i varandra. Om man snurrar det ena hjulet, driver det det andra.',
 'Två kugghjul som sitter ihop snurrar åt olika håll. Om de är olika stora snurrar de också olika fort. Om ett stort hjul med 30 kuggar driver ett litet med 10 kuggar, snurrar det lilla hjulet runt tre gånger medan det stora snurrar en gång. Förhållandet mellan hjulen kallas utväxling.',
 'På en cykel väljer man växel. Med en låg växel är det lätt att cykla uppför. Med en hög växel går det fort på plan väg. I en bil sitter kugghjulen i en växellåda. I en bil med manuell växellåda byter man växel själv med handen.',
 'En kuggstång är en rak stång med kuggar. När ett litet kugghjul snurrar mot kuggstången, flyttas stången åt sidan. Så fungerar det i många bilar: när man svänger, flyttar kuggstången framhjulen åt höger eller vänster.',
 'Mycket små kugghjul finns i ett urverk. Ett urverk är delarna inne i en klocka som får visarna att gå runt. Man säger också att något går som ett urverk när det fungerar utan problem.'],
 [ch('q1', 'detail', 'Vad kallas de små delarna runt kanten på ett kugghjul?', ['Kuggar', 'Växlar', 'Visare', 'Stänger'],
     'Varje sådan del kallas en kugge.', '{歯車|はぐるま}のふちにある{小|ちい}さな{部分|ぶぶん}を「kugge（{歯|は}）」と{呼|よ}びます。'),
  tf('q2', 'detail', 'Två kugghjul som sitter ihop snurrar åt samma håll.', False,
     'Två kugghjul som sitter ihop snurrar åt olika håll.', 'かみ{合|あ}っている{二|ふた}つの{歯車|はぐるま}は、{反対|はんたい}の{方向|ほうこう}に{回|まわ}ります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Vägen går uppför. Välj en låg …”', ['växel', 'kuggstång', 'maskin', 'urverk'],
     'Med en låg växel är det lätt att cykla uppför.', '{低|ひく}いギア（växel）なら、{上|のぼ}り{坂|ざか}でも{楽|らく}にこげます。'),
  tf('q4', 'inference', 'Om ett hjul med 20 kuggar driver ett hjul med 10 kuggar, snurrar det lilla hjulet runt två gånger medan det stora snurrar en gång.', True,
     'Om ett stort hjul med 30 kuggar driver ett litet med 10 kuggar, snurrar det lilla hjulet runt tre gånger medan det stora snurrar en gång.', '{歯|は}の{数|かず}の{比|ひ}で{決|き}まります。20{対|たい}10なら、{小|ちい}さい{歯車|はぐるま}は{二回転|にかいてん}します。'),
  ch('q5', 'inference', 'Vad gör en kuggstång med rörelsen från ett kugghjul?', ['Gör om den till en rörelse åt sidan', 'Gör den snabbare runt', 'Stoppar den helt', 'Byter växel automatiskt'],
     'När ett litet kugghjul snurrar mot kuggstången, flyttas stången åt sidan.', '{歯車|はぐるま}がラックに{当|あ}たって{回|まわ}ると、{棒|ぼう}が{横|よこ}に{動|うご}きます。{回|まわ}る{動|うご}きがまっすぐな{動|うご}きに{変|か}わるのです。')])
conv = ('Ni pratar om maskiner med kugghjul som ni använder i vardagen.',
 ['Var i ditt hem eller på din cykel finns det kugghjul?', 'Kör du helst bil med manuell eller automatisk växellåda? Varför?',
  'Vilken växel använder du när du cyklar uppför, och varför?', 'Vad betyder det att något går som ett urverk? Ge ett exempel från ditt liv.'])
gk(54, 'kugghjul-och-vaxlar', 'Kugghjul och växlar', '{歯車|はぐるま}とギア',
   'Lär dig förklara hur kugghjul för en rörelse vidare, varför hjul av olika storlek snurrar olika fort och hur växlar används på en cykel och i en bil.',
   '{歯車|はぐるま}がどのように{動|うご}きを{伝|つた}えるか、{大|おお}きさの{違|ちが}う{歯車|はぐるま}がなぜ{違|ちが}う{速|はや}さで{回|まわ}るか、そして{自転車|じてんしゃ}や{車|くるま}でギアがどのように{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'maskiner', 'fysik'])
