import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.berg-och-dal-bana.1',
    defSv='Ett litet tåg med vagnar som åker snabbt upp och ner och runt, för att det ska vara roligt och spännande.',
    defJa='{小|ちい}さな{車両|しゃりょう}がレールの{上|うえ}を{上|あ}がったり{下|さ}がったり{回|まわ}ったりしながら{速|はや}く{走|はし}る、{楽|たの}しくてどきどきする{乗|の}り{物|もの}。')
fix('s.kalori.1',
    explanation={'sv': 'En kalori är ett mått på hur mycket energi det finns i mat. Mat med mycket fett och socker har många kalorier. På mat som man köper i affären står det hur många kalorier det finns i 100 gram.',
                 'ja': '「kalori」は、{食|た}べ{物|もの}にどれだけエネルギーがあるかを{表|あらわ}す{単位|たんい}です。{脂肪|しぼう}や{砂糖|さとう}が{多|おお}い{食|た}べ{物|もの}はカロリーが{高|たか}いです。お{店|みせ}で{買|か}う{食品|しょくひん}には、100グラムあたりのカロリーが{書|か}いてあります。'},
    usageNote={'sv': 'På mat i affären står energin i kilokalorier, men i vardagen säger man bara kalorier.',
               'ja': 'お{店|みせ}の{食品|しょくひん}にはエネルギーがキロカロリーで{書|か}かれていますが、ふだんは{単|たん}に「kalorier（カロリー）」と{言|い}います。'})
fix('s.förbruka.1', examples=[
    {'sv': 'Vi förbrukar mer el på vintern.', 'ja': '{冬|ふゆ}は、より{多|おお}くの{電気|でんき}を{消費|しょうひ}します。'},
    {'sv': 'Bilen förbrukade nästan en liter bensin på tio kilometer.', 'ja': 'その{車|くるま}は、10キロメートルでガソリンをほぼ1リットル{消費|しょうひ}しました。'}])
fix('s.vattenkraft.1', explanation={
    'sv': 'Vattenkraft är kraften i vatten som faller eller rinner. Vid en damm får vattnet falla genom stora rör och snurra ett slags hjul, och då blir det el. Vattenkraft ger nästan inga utsläpp, men dammarna förändrar naturen i floderna.',
    'ja': '「vattenkraft」は、{落|お}ちたり{流|なが}れたりする{水|みず}の{力|ちから}、つまり「{水力|すいりょく}」です。ダムでは、{水|みず}が{大|おお}きな{管|くだ}を{通|とお}って{落|お}ち、{羽根車|はねぐるま}を{回|まわ}して{電気|でんき}を{作|つく}ります。{水力|すいりょく}は{排出|はいしゅつ}がほとんどありませんが、ダムは{川|かわ}の{自然|しぜん}を{変|か}えてしまいます。'})
fix('s.rörelsemängd.1',
    examples=[{'sv': 'Ett tungt tåg har stor rörelsemängd även när det kör långsamt.', 'ja': '{重|おも}い{列車|れっしゃ}は、ゆっくり{走|はし}っていても{運動量|うんどうりょう}が{大|おお}きいです。'},
              {'sv': 'Om hastigheten blir dubbelt så stor, blir också rörelsemängden dubbelt så stor.', 'ja': '{速度|そくど}が2{倍|ばい}になると、{運動量|うんどうりょう}も2{倍|ばい}になります。'}],
    explanation={'sv': 'Rörelsemängden räknas som massa gånger hastighet (p = m · v). Den har en riktning, precis som hastigheten. När två föremål krockar är summan av deras rörelsemängder lika stor före och efter. Den ändras alltså inte, om inga andra krafter påverkar dem.',
                 'ja': '{運動量|うんどうりょう}は「{質量|しつりょう}×{速度|そくど}」（p = m · v）で{計算|けいさん}します。{速度|そくど}と{同|おな}じように{向|む}きがあります。ふたつの{物|もの}が{衝突|しょうとつ}しても、{運動量|うんどうりょう}の{合計|ごうけい}は{衝突|しょうとつ}の{前|まえ}と{後|あと}で{同|おな}じです。ほかの{力|ちから}がはたらかなければ、{合計|ごうけい}は{変|か}わらないのです（{運動量|うんどうりょう}の{保存|ほぞん}）。'})
fix('s.impuls.2', explanation={
    'sv': 'I fysiken är impuls kraft gånger tid. Samma förändring av rörelsemängden kan ske med en stor kraft under kort tid eller med en liten kraft under lång tid. Därför skyddar en krockkudde: den gör att stöten varar längre, så att kraften blir mindre. I vardagen betyder impuls en plötslig vilja att göra något.',
    'ja': '{物理|ぶつり}では{力積|りきせき}＝{力|ちから}×{時間|じかん}です。{運動量|うんどうりょう}の{同|おな}じ{変化|へんか}は、{大|おお}きな{力|ちから}が{短|みじか}い{時間|じかん}はたらいても、{小|ちい}さな{力|ちから}が{長|なが}い{時間|じかん}はたらいても{起|お}こります。エアバッグが{体|からだ}を{守|まも}るのはそのためで、{衝撃|しょうげき}の{時間|じかん}を{長|なが}くして{力|ちから}を{小|ちい}さくします。ふだんの{言葉|ことば}では「impuls」は「{衝動|しょうどう}」という{意味|いみ}です。'})
fix('s.kollidera.1', examples=[
    {'sv': 'När två plattor kolliderar trycks marken uppåt, och det bildas berg.', 'ja': '{二|ふた}つのプレートが{衝突|しょうとつ}すると、{地面|じめん}が{上|うえ}へ{押|お}し{上|あ}げられ、{山|やま}ができます。'},
    {'sv': 'Två bilar kolliderade på vägen i morse.', 'ja': '{今朝|けさ}、{道路|どうろ}で{二台|にだい}の{車|くるま}が{衝突|しょうとつ}しました。'}])
reading = ('Energi och krockar', [
 'Karin åker berg-och-dal-bana med sina barn. Vagnen dras upp till toppen och åker sedan snabbt ner. Uppe på toppen har vagnen mycket lägesenergi, och på vägen ner blir den till rörelseenergi. Vagnen förbrukar ingen el på vägen ner, men det krävs el för att dra upp den.',
 'Den elen kommer kanske från vattenkraft. I Sverige finns många dammar där vatten faller genom stora rör och gör el. Hemma använder Karin el från väggen och från batterier, och kroppen får energi från maten. Energin i mat mäter man ofta i kalorier.',
 'Ett föremål som rör sig har också rörelsemängd. Den är massan gånger hastigheten. Ett tungt tåg har stor rörelsemängd även när det kör långsamt. När två föremål kolliderar, är summan av deras rörelsemängder lika stor före och efter.',
 'Det syns tydligt i biljard. När den vita bollen träffar en röd boll rakt, kan den vita stanna, och den röda rullar vidare med nästan samma fart. Rörelsemängden har gått över från den ena bollen till den andra.',
 'Vid en krock i en bil ändras rörelsemängden mycket snabbt. Det som ändrar den kallas impuls: kraft gånger tid. En krockkudde gör att stöten varar längre. Då blir kraften på kroppen mindre, fast impulsen är lika stor.'],
 [ch('q1', 'detail', 'Vad mäter man ofta energin i mat i, enligt texten?', ['Kalorier', 'Batterier', 'Meter', 'Procent'],
     'Energin i mat mäter man ofta i kalorier.', '{食|た}べ{物|もの}のエネルギーは、よくカロリーで{測|はか}ります。'),
  tf('q2', 'inference', 'Berg-och-dal-banan behöver el när vagnen dras upp till toppen.', True,
     'Vagnen förbrukar ingen el på vägen ner, men det krävs el för att dra upp den.', '{下|くだ}りでは{電気|でんき}を{使|つか}いませんが、{上|うえ}まで{引|ひ}き{上|あ}げるのに{電気|でんき}が{必要|ひつよう}です。'),
  ch('q3', 'detail', 'Vad kan hända när den vita bollen träffar en röd boll rakt?', ['Den vita stannar, och den röda rullar vidare', 'Båda bollarna stannar', 'Den vita bollen rullar fortare', 'Den röda bollen rullar mot den vita'],
     'När den vita bollen träffar en röd boll rakt, kan den vita stanna, och den röda rullar vidare med nästan samma fart.', '{白|しろ}い{玉|たま}は{止|と}まり、{赤|あか}い{玉|たま}がほぼ{同|おな}じ{速|はや}さで{転|ころ}がっていくことがあります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Två bilar … på vägen i morse.”', ['kolliderade', 'förbrukade', 'glömde', 'byggde'],
     'När två föremål kolliderar, är summan av deras rörelsemängder lika stor före och efter.', '「kollidera」は「{衝突|しょうとつ}する」という{意味|いみ}です。'),
  tf('q5', 'inference', 'En krockkudde gör impulsen mindre.', False,
     'Då blir kraften på kroppen mindre, fast impulsen är lika stor.', 'エアバッグで{小|ちい}さくなるのは{力|ちから}で、{力積|りきせき}は{同|おな}じです。')])
conv = ('Ni pratar om energi och om krockar i vardagen och i lek.',
 ['Tycker du om att åka berg-och-dal-bana? Varför eller varför inte?', 'Tänker du på hur många kalorier det finns i maten som du äter?',
  'Har du spelat biljard? Vad är svårast i spelet?', 'Var kommer elen ifrån i ditt land: vattenkraft, sol, vind eller något annat?'])
facts = [
 ('Rörelsemängd p = m · v; vid en kollision är den totala rörelsemängden densamma före och efter om inga yttre krafter verkar. Impuls = kraft · tid = ändringen av rörelsemängden.', 'Nationalencyklopedin, uppslagen ”rörelsemängd” och ”impuls”', 'aldrig'),
 ('Vid en rak, nästan elastisk stöt mellan två lika tunga biljardbollar stannar den stötande bollen och den andra rullar vidare med nästan samma fart.', 'Encyclopædia Britannica, ”collision” (elastic collision)', 'aldrig'),
 ('Sverige har många vattenkraftverk med dammar; vattenkraft står för en stor del av Sveriges elproduktion.', 'Energimyndigheten, ”Energiläget”', 'årligen'),
]
gk(145, 'rorelsemangd-krockar-och-energi', 'Rörelsemängd, krockar och energi', '{運動量|うんどうりょう}、{衝突|しょうとつ}、エネルギー',
   'Lär dig hur energin i vardagen går över mellan olika former, och hur rörelsemängd och impuls förklarar vad som händer när saker krockar.',
   '{日常|にちじょう}のエネルギーがどのように{形|かたち}を{変|か}えるか、そして{物|もの}がぶつかるときに{何|なに}が{起|お}こるかを{運動量|うんどうりょう}と{力積|りきせき}で{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'mekanik', 'energi'], factSources=facts)
