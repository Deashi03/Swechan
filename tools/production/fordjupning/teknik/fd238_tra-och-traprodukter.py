import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.barrträ.1', defSv='Trä från träd med barr, som är de vanligaste träden i svenska skogar.',
 examples=[
 {'sv': 'Det mesta trä som säljs i Sverige är barrträ.', 'ja': 'スウェーデンで{売|う}られている{木材|もくざい}のほとんどは{針葉樹材|しんようじゅざい}です。'},
 {'sv': 'Barrträ är mjukare och billigare än ek.', 'ja': '{針葉樹材|しんようじゅざい}はオークよりやわらかくて{安|やす}いです。'}],
 explanation={'sv': 'Barrträ kommer från träd med barr, de vanligaste träden i Sveriges skogar. Det är ganska mjukt, lätt och billigt och används när man bygger hus, till brädor och till enkla möbler. Lövträ från ek eller björk är i stället hårdare och oftast dyrare.',
 'ja': '「barrträ」は、スウェーデンの{森|もり}にいちばん{多|おお}い、{針|はり}のような{葉|は}をもつ{木|き}からとれます。わりとやわらかく、{軽|かる}く、{安|やす}いので、{家|いえ}の{建築|けんちく}、{板|いた}、シンプルな{家具|かぐ}に{使|つか}われます。オークやシラカバの「lövträ（{広葉樹材|こうようじゅざい}）」は、{反対|はんたい}に{硬|かた}くて、たいてい{値段|ねだん}も{高|たか}いです。'})
fix('s.lövträ.1', examples=[
 {'sv': 'Golvet är av lövträ och tål mycket.', 'ja': '{床|ゆか}は{広葉樹材|こうようじゅざい}でできていて、とても{丈夫|じょうぶ}です。'},
 {'sv': 'Möbler av lövträ är ofta dyrare än möbler av barrträ.', 'ja': '{広葉樹材|こうようじゅざい}の{家具|かぐ}は、たいてい{針葉樹材|しんようじゅざい}の{家具|かぐ}より{高|たか}いです。'}])
fix('s.hyvla.1', explanation={'sv': 'När man hyvlar drar man ett verktyg med en vass kniv längs träet, och tunna bitar lossnar. Ytan blir slät och rak. Hyvlade brädor kan man köpa färdiga i butiken, och hyvla av betyder att ta bort lite, till exempel från en dörr som inte går att stänga. Att slipa gör också ytan slät, men då använder man sandpapper och tar bort mycket mindre.',
 'ja': '「hyvla」するときは、{鋭|するど}い{刃|は}のついた{道具|どうぐ}（かんな）を{木|き}に{沿|そ}って{引|ひ}き、{薄|うす}い{削|けず}りくずがとれます。{表面|ひょうめん}はなめらかでまっすぐになります。かんなをかけた{板|いた}はお{店|みせ}で{売|う}られていて、「hyvla av」は、{閉|し}まらないドアなどから{少|すこ}し{削|けず}りとることです。「slipa（{研|と}ぐ、みがく）」も{表面|ひょうめん}をなめらかにしますが、サンドペーパーを{使|つか}い、{削|けず}る{量|りょう}はずっと{少|すく}ないです。'})
fix('s.sågverk.1', defSv='En fabrik där man skär stora träd till brädor och balkar.',
 examples=[
 {'sv': 'Sågverket vid kusten gav arbete åt hela byn.', 'ja': '{海岸|かいがん}の{製材所|せいざいじょ}は、{村|むら}{全体|ぜんたい}に{仕事|しごと}を{与|あた}えました。'},
 {'sv': 'Förr fördes träden på floderna ner till sågverken vid kusten.', 'ja': '{昔|むかし}は、{木|き}は{川|かわ}に{流|なが}されて、{海岸|かいがん}の{製材所|せいざいじょ}まで{運|はこ}ばれました。'}],
 explanation={'sv': 'Ett sågverk är en industri där träd skärs till brädor och balkar. Under 1800-talet byggdes hundratals sågverk vid kusten i Norrland. Träden fördes i floderna från skogen ner till sågverken, och därifrån skeppades brädorna till andra länder. Sågverken var en viktig orsak till att Norrland växte.',
 'ja': '「sågverk」は、{木|き}を{切|き}って{板|いた}や{角材|かくざい}にする{工場|こうじょう}です。1800{年代|ねんだい}には、ノルランドの{海岸|かいがん}に{何百|なんびゃく}もの{製材所|せいざいじょ}が{建|た}てられました。{木|き}は{森|もり}から{川|かわ}に{流|なが}して{製材所|せいざいじょ}まで{運|はこ}ばれ、そこから{板|いた}が{外国|がいこく}へ{船|ふね}で{送|おく}られました。{製材業|せいざいぎょう}はノルランドが{発展|はってん}した{大|おお}きな{理由|りゆう}の{一|ひと}つです。'})
fix('s.pappersmassa.1', examples=[
 {'sv': 'Fabriken gör pappersmassa av barrträ.', 'ja': 'その{工場|こうじょう}は{針葉樹材|しんようじゅざい}からパルプを{作|つく}っています。'},
 {'sv': 'Sverige säljer mycket pappersmassa till andra länder.', 'ja': 'スウェーデンは{多|おお}くのパルプをほかの{国|くに}に{売|う}っています。'}],
 explanation={'sv': 'Pappersmassa görs av flis från träd, ofta delar som inte duger till brädor. Träet kokas eller mals tills fibrerna lossnar, och massan blir sedan papper, kartong eller blöjor. I industrin säger man ofta bara massa, och en fabrik som gör den kallas massabruk.',
 'ja': '「pappersmassa」は{木|き}のチップから{作|つく}り、たいてい{板|いた}としては{使|つか}えない{部分|ぶぶん}を{使|つか}います。{木|き}を{煮|に}たり{細|こま}かくしたりして{繊維|せんい}をばらばらにし、そのパルプから{紙|かみ}、{段|だん}ボール、おむつなどを{作|つく}ります。{工業|こうぎょう}ではよく「massa」とだけ{言|い}い、パルプを{作|つく}る{工場|こうじょう}を「massabruk」と{呼|よ}びます。'})
fix('s.limträ.1', defSv='Starkt trä som görs av flera brädor som limmas ihop till en stor balk.')
reading = ('Från skog till hus och papper', [
 'Skogen är en av Sveriges viktigaste råvaror. Det mesta trä som kommer från de svenska skogarna är barrträ. Det är ganska mjukt, lätt och billigt. Lövträ, till exempel ek och björk, är hårdare och tyngre och används till golv och fina möbler.',
 'När träden har huggits ner körs de till ett sågverk. Där skärs de till balkar och brädor. En bräda är lång, platt och ganska tunn. Om man vill att ytan ska bli slät, kan man hyvla den. Då tar ett verktyg bort tunna lager från ytan.',
 'Varje bit trä är unik. Ådringen, alltså mönstret av linjer i träet, kommer från trädets årsringar. En kvist är en mörk, rund fläck där en gren har suttit. Många tycker att kvistar och ådring gör en möbel vacker, men en stor kvist kan också göra brädan svagare.',
 'Det som inte blir brädor tas också till vara. Små bitar och grenar kan bli pappersmassa, som man gör papper och kartong av, och resten kan eldas i värmeverk.',
 'Under de senaste åren har man börjat bygga större hus av trä igen. Limträ görs av tunna brädor som limmas ihop till långa, mycket starka balkar. Med limträ kan man bygga idrottshallar, broar och hus med många våningar. Många hus får också ett tak av koppar. Ett nytt koppartak är rödbrunt, men det ärgar med åren och blir grönt. Trä och koppar har det gemensamt att de åldras vackert om man tar hand om dem.'],
 [ch('q1', 'detail', 'Vad är typiskt för barrträ?', ['Det är mjukt, lätt och billigt', 'Det är hårdare än ek', 'Det används bara till papper', 'Det har ingen ådring'],
     'Det är ganska mjukt, lätt och billigt.', 'わりとやわらかく、{軽|かる}く、{安|やす}いです。'),
  tf('q2', 'detail', 'En kvist är en fläck där en gren har suttit.', True,
     'En kvist är en mörk, rund fläck där en gren har suttit.', '{節|ふし}は、{枝|えだ}があったところにできる{黒|くろ}っぽい{丸|まる}い{部分|ぶぶん}です。'),
  ch('q3', 'usage', 'Vad gör man om man vill att ytan på en bräda ska bli slät?', ['Hyvlar den', 'Ärgar den', 'Limmar den', 'Kokar den'],
     'Om man vill att ytan ska bli slät, kan man hyvla den.', '{表面|ひょうめん}をなめらかにしたいときは、かんなをかけます。'),
  ch('q4', 'inference', 'Varför kan man bygga stora hallar med limträ?', ['Balkarna blir långa och mycket starka', 'Limträ är billigare än papper', 'Limträ ärgar inte', 'Limträ har inga kvistar'],
     'Limträ görs av tunna brädor som limmas ihop till långa, mycket starka balkar.', '{集成材|しゅうせいざい}は、{薄|うす}い{板|いた}を{接着剤|せっちゃくざい}で{貼|は}り{合|あ}わせて、{長|なが}くてとても{丈夫|じょうぶ}な{梁|はり}にしたものです。'),
  tf('q5', 'inference', 'Ett grönt koppartak betyder att taket är nytt.', False,
     'Ett nytt koppartak är rödbrunt, men det ärgar med åren och blir grönt.', '{新|あたら}しい{銅|どう}の{屋根|やね}は{赤茶色|あかちゃいろ}ですが、{年月|としつき}とともに{緑青|ろくしょう}がふいて{緑色|みどりいろ}になります。')])
conv = ('Ni pratar om trä som material och om skogen.',
 ['Vilka möbler av trä har du hemma? Vet du vilket trä de är gjorda av?', 'Tycker du om kvistar och ådring i möbler?',
  'Skulle du vilja bo i ett höghus av trä? Varför eller varför inte?', 'Hur används trä i byggnader i Japan?'])
fd(238, 'tra-och-traprodukter', 'Trä och träprodukter', '{木材|もくざい}と{木材製品|もくざいせいひん}',
   'Lär dig beskriva olika sorters trä, hur trä bearbetas och vad skogen blir till.',
   'いろいろな{種類|しゅるい}の{木材|もくざい}、{木|き}の{加工|かこう}のしかた、そして{森|もり}の{木|き}が{何|なに}になるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'material'])
