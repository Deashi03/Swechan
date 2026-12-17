import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.sträng.1', defSv='Som har höga krav och inte tillåter mycket, eller som ger hårda straff.')
fix('s.uthållighet.1',
    synonyms=[{'senseId': 's.kondition.1', 'relation': 'near'}],
    examples=[{'sv': 'För långa lopp behöver man uthållighet.', 'ja': '{長|なが}いレースには{持久力|じきゅうりょく}が{必要|ひつよう}です。'},
              {'sv': 'Hon visade stor uthållighet när hon lärde sig svenska.', 'ja': '{彼女|かのじょ}はスウェーデン{語|ご}を{学|まな}ぶときに、とてもねばり{強|づよ}さを{見|み}せました。'}],
    usageNote={'sv': 'Uthållighet kan handla om kroppen, till exempel hur länge man orkar springa eller cykla. Men ordet är bredare än så och kan också betyda att man inte ger upp med ett svårt arbete.',
               'ja': '「uthållighet」は、どれだけ{長|なが}く{走|はし}ったり{自転車|じてんしゃ}をこいだりできるかという{体|からだ}のことにも{使|つか}います。でも、もっと{広|ひろ}い{意味|いみ}があり、{難|むずか}しい{仕事|しごと}をあきらめないことも{表|あらわ}します。'})
fix('s.mod.1',
    examples=[{'sv': 'Det behövs mod för att säga nej.', 'ja': '{断|ことわ}るには{勇気|ゆうき}がいります。'}],
    explanation={'sv': 'Det behövs mod för att göra något svårt, till exempel säga vad man tycker eller hoppa i vattnet från en hög plats. Man kan också tappa modet.',
                 'ja': 'たとえば{自分|じぶん}の{考|かんが}えを{言|い}ったり、{高|たか}いところから{水|みず}に{飛|と}び{込|こ}んだりする{難|むずか}しいことには{勇気|ゆうき}がいります。{勇気|ゆうき}をなくす（tappa modet）こともあります。'})
fix('s.uppfostran.1', defSv='Det sätt som föräldrar lär sina barn hur de ska vara mot andra och hur de ska leva.',
    defJa='{親|おや}が{子|こ}どもに、ほかの{人|ひと}へのふるまい{方|かた}や{生|い}き{方|かた}を{教|おし}える{方法|ほうほう}。しつけ。')
fix('s.härda.1', defSv='Göra någon starkare, så att han eller hon klarar mer av kyla, att ha ont och svåra saker.',
    explanation={'sv': 'Att härda någon betyder att man gör personen starkare genom att låta den uppleva svåra saker. Man kan också härda sig själv, till exempel genom att bada i kallt vatten på vintern. Den som har blivit härdad bryr sig inte så mycket om kyla eller problem. Ordet används också om metall, som blir hårdare när man härdar den.',
                 'ja': '「härda」は、つらいことを{経験|けいけん}させて、{人|ひと}をもっと{強|つよ}くすることです。{冬|ふゆ}に{冷|つめ}たい{水|みず}で{泳|およ}ぐなどして、{自分|じぶん}を{鍛|きた}える（härda sig）こともできます。{鍛|きた}えられた（härdad）{人|ひと}は、{寒|さむ}さや{問題|もんだい}をあまり{気|き}にしません。{金属|きんぞく}を{焼|や}き{入|い}れして{硬|かた}くすることにも{使|つか}います。'})
fix('s.härda.2', defSv='Göra metall hårdare genom att värma den mycket och sedan kyla den snabbt.',
    defJa='{金属|きんぞく}をとても{熱|あつ}くしてから{急|きゅう}に{冷|ひ}やし、より{硬|かた}くする。',
    examples=[{'sv': 'Smeden härdar kniven i kallt vatten.', 'ja': 'かじ{屋|や}は{冷|つめ}たい{水|みず}でナイフに{焼|や}き{入|い}れをします。'},
              {'sv': 'Smeden härdade yxan, så att den blev hårdare.', 'ja': 'かじ{屋|や}は{斧|おの}に{焼|や}き{入|い}れをして、より{硬|かた}くしました。'}])
fix('s.tapper.1', defSv='Som har mod och inte ger upp, fast det är farligt.',
    explanation={'sv': 'Tapper betyder att man har mycket mod, men ordet är lite högtidligt och gammaldags. Man talar ofta om tappra soldater eller om någon som är tapper när han eller hon är svårt sjuk. Substantivet är tapperhet.',
                 'ja': '「tapper」は{勇気|ゆうき}がたくさんあるという{意味|いみ}ですが、{少|すこ}しあらたまった{古風|こふう}な{言葉|ことば}です。「tappra soldater（{勇敢|ゆうかん}な{兵士|へいし}たち）」や、{重|おも}い{病気|びょうき}に{勇敢|ゆうかん}に{立|た}ち{向|む}かう{人|ひと}について、よく{使|つか}います。{名詞|めいし}は「tapperhet」です。'})

reading = ('Spartas hårda uppfostran', [
 'I Sparta var uppfostran mycket sträng. När en pojke var sju år lämnade han sin familj och bodde med andra pojkar. Där skulle han lära sig att lyda sina ledare och följa reglerna utan att fråga varför.',
 'Pojkarna fick lite mat och bara enkla kläder, även på vintern. De gick ofta utan skor. Allt detta skulle härda dem, så att de klarade kyla och hunger. De tränade varje dag och fick stor uthållighet.',
 'Folket i Sparta levde ett enkelt liv utan dyra saker. I dag kallar vi något som är mycket enkelt för spartanskt, till exempel ett rum med bara en säng och en stol. Folket i Sparta talade också kort och rakt. Ett kort svar utan känslor kallas därför lakoniskt, efter Lakonien, området där Sparta låg.',
 'Det viktigaste en man i Sparta kunde visa i krig var mod. En tapper soldat fick stor respekt, men ingen ville vara vän med den som var feg. Enligt en gammal berättelse ville mammorna hellre se sina barn döda än fega.',
 'Men medborgarna i Sparta var få. Det mesta arbetet på åkrarna gjordes av människor som inte var fria. Medborgarna styrde dem hårt och var rädda att de en dag skulle slåss mot dem.'],
 [ch('q1', 'detail', 'Hur gammal var en pojke i Sparta när han lämnade sin familj?', ['Sju år', 'Tre år', 'Tolv år', 'Tjugo år'],
     'När en pojke var sju år lämnade han sin familj och bodde med andra pojkar.', '{少年|しょうねん}は7{歳|さい}になると{家族|かぞく}のもとを{離|はな}れ、ほかの{少年|しょうねん}たちと{暮|く}らしました。'),
  ch('q2', 'inference', 'Varför fick pojkarna lite mat och enkla kläder?', ['Det skulle härda dem', 'Sparta var ett fattigt land', 'Föräldrarna ville inte ha dem hemma', 'Det fanns inga kläder i Sparta'],
     'Allt detta skulle härda dem, så att de klarade kyla och hunger.', '{寒|さむ}さや{空腹|くうふく}に{耐|た}えられるように、{少年|しょうねん}たちを{鍛|きた}えるためでした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Han svarade bara ’Nej’. Svaret var …”', ['lakoniskt', 'tappert', 'fegt', 'strängt'],
     'Ett kort svar utan känslor kallas därför lakoniskt, efter Lakonien, området där Sparta låg.', '{短|みじか}くて{感情|かんじょう}を{見|み}せない{答|こた}えは「lakonisk（そっけない）」と{言|い}います。'),
  tf('q4', 'detail', 'I Sparta fick en feg soldat stor respekt.', False,
     'En tapper soldat fick stor respekt, men ingen ville vara vän med den som var feg.', '{尊敬|そんけい}されたのは{勇敢|ゆうかん}な{兵士|へいし}で、{臆病|おくびょう}な{人|ひと}とはだれも{友達|ともだち}になろうとしませんでした。'),
  tf('q5', 'inference', 'Medborgarna i Sparta gjorde själva det mesta arbetet på åkrarna.', False,
     'Det mesta arbetet på åkrarna gjordes av människor som inte var fria.', '{畑|はたけ}の{仕事|しごと}のほとんどは、{自由|じゆう}のない{人々|ひとびと}がしていました。')])
conv = ('Ni pratar om uppfostran, förr i Sparta och i dag.',
 ['Vad tycker du om uppfostran i Sparta? Fanns det något bra med den?', 'Är det bra att barn lär sig att lyda, eller ska de få fråga varför?',
  'När har du behövt uthållighet?', 'Känner du någon som brukar svara lakoniskt?'])
gk(88, 'spartas-harda-uppfostran', 'Spartas hårda uppfostran', 'スパルタの{厳|きび}しい{教育|きょういく}',
   'Lär dig hur pojkarna i Sparta växte upp, vilka ideal samhället byggde på och vilka svenska ord som fortfarande påminner om Sparta.',
   'スパルタの{少年|しょうねん}たちがどのように{育|そだ}ったか、その{社会|しゃかい}がどんな{理想|りそう}の{上|うえ}に{成|な}り{立|た}っていたか、そして{今|いま}もスパルタを{思|おも}い{出|だ}させるスウェーデン{語|ご}の{言葉|ことば}を{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'grekland'],
   factSources=[('Spartanska pojkar lämnade familjen vid sju års ålder för en hård uppfostran (agoge) med lite mat, enkla kläder och ständig träning.', 'Nationalencyklopedin, ”Sparta”', 'aldrig'),
                ('Ordet lakonisk kommer av Lakonien, landskapet där Sparta låg; jorden brukades av ofria heloter.', 'Svenska Akademiens ordbok, ”lakonisk”; Nationalencyklopedin, ”hilotes/heloter”', 'aldrig')])
