import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Stenar som minns de döda', [
 'I det svenska landskapet finns många spår av gamla gravar. De äldsta stora gravarna är från stenåldern, för mer än 5 000 år sedan. En gånggrift är byggd av stora stenblock. Den har ett rum där man lade många döda, och en lång gång in till rummet. Över allt låg en hög av jord och sten.',
 'Under bronsåldern och järnåldern blev det vanligt att bränna de döda. I en brandgrav ligger askan och benen, ibland i en kruka. Ofta finns det gravgåvor: en kniv, ett smycke eller en kam. Gravgåvorna kan visa vad den döda hade för arbete och hur rik familjen var.',
 'Runt en del gravar ställde man upp stora stenar i ett mönster. En skeppssättning har formen av ett skepp. Kanske trodde man att den döda skulle resa till en annan värld. En domarring är en ring av stora stenar runt en grav. Det kan också stå en ensam bautasten, en hög och smal sten utan text, för att minnas en död.',
 'Runor fanns redan tidigare, men under vikingatiden blev det vanligt att resa stenar med text. Runorna ristades i en lång runslinga, som ofta har formen av en orm. Runraden under vikingatiden hade bara 16 runor, så samma runa kunde stå för flera olika ljud. Därför är det inte alltid lätt att läsa en inskrift.',
 'De flesta inskrifter säger vem som lät resa stenen och för vem: ”Tora lät resa denna sten efter Anders, sin man.” Ibland står det också namnet på runristaren. En del runristare var så kända att de arbetade för rika familjer i ett stort område. Sverige har fler runstenar än något annat land, ungefär 2 500.',
 ], [
  ch('q1', 'detail', 'Hur är en gånggrift byggd?', ['Av stora stenblock, med ett rum och en lång gång', 'Av trä, med många fönster', 'Som en ring av små stenar', 'Som ett skepp av stenar'],
     'Den har ett rum där man lade många döda, och en lång gång in till rummet.', '{羨道墳|せんどうふん}には{死者|ししゃ}を{葬|ほうむ}る{部屋|へや}と、そこへ{続|つづ}く{長|なが}い{通路|つうろ}があります。', correct=2),
  ch('q2', 'usage', 'Vad kan gravgåvor visa?', ['Vad den döda hade för arbete och hur rik familjen var', 'När runorna kom till Sverige', 'Hur långt skeppet seglade', 'Vem som ristade runorna'],
     'Gravgåvorna kan visa vad den döda hade för arbete och hur rik familjen var.', '{副葬品|ふくそうひん}から、{死者|ししゃ}の{仕事|しごと}や{家族|かぞく}の{豊|ゆた}かさがわかります。', correct=0),
  tf('q3', 'detail', 'En bautasten har alltid en lång text.', False,
     'Det kan också stå en ensam bautasten, en hög och smal sten utan text, för att minnas en död.', '{立石|たていし}には{文字|もじ}がありません。'),
  ch('q4', 'inference', 'Varför är det inte alltid lätt att läsa en inskrift med runor?', ['Samma runa kunde stå för flera olika ljud', 'Runorna står upp och ner', 'Inskrifterna är på latin', 'Stenarna är för höga'],
     'Runraden under vikingatiden hade bara 16 runor, så samma runa kunde stå för flera olika ljud.', 'ヴァイキング{時代|じだい}のルーン{文字|もじ}は16{文字|もじ}しかなく、{一|ひと}つの{文字|もじ}がいくつもの{音|おと}を{表|あらわ}すことがありました。', correct=3),
  tf('q5', 'inference', 'Det finns fler runstenar i Sverige än i något annat land.', True,
     'Sverige har fler runstenar än något annat land, ungefär 2 500.', 'スウェーデンには、ほかのどの{国|くに}よりも{多|おお}い、およそ2500のルーン{石碑|せきひ}があります。'),
 ])
conv = ('Ni pratar om gamla gravar och runstenar i Sverige.',
 ['Har du sett en runsten eller en gammal grav i Sverige? Hur såg den ut?', 'Varför tror du att människor lade gravgåvor i gravarna?', 'Vad skulle du vilja skriva på en sten som skulle stå i tusen år?', 'Finns det gamla gravar eller stenar med text i ditt land?'])
fd(212, 'gravar-och-runor', 'Gravar och runor', '{古墳|こふん}とルーン{文字|もじ}',
   'Lär dig att känna igen och beskriva olika slags forntida gravar och minnesstenar i Sverige, från stenåldern till vikingatiden. Du kan också förklara hur runstenarna gjordes och vad deras texter brukar säga.',
   '{石器時代|せっきじだい}からヴァイキング{時代|じだい}までの、スウェーデンのさまざまな{古|ふる}い{墓|はか}や{記念|きねん}の{石|いし}を{見分|みわ}け、{説明|せつめい}できるようになります。また、ルーン{石碑|せきひ}がどのように{作|つく}られ、その{文章|ぶんしょう}にはふつう{何|なに}が{書|か}かれているかを{説明|せつめい}できます。',
   'C1', reading, conv, tags=['arkeologi', 'forntid', 'runor'])
