import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.konstruktion.1', explanation={
 'sv': 'På byggen talar man ofta om den bärande konstruktionen, alltså alla delar som tillsammans bär huset: grund, stomme, bärande väggar och golven mellan våningarna. Ordet kan betyda både själva bygget och sättet det är byggt på. Den som räknar på konstruktionen kallas konstruktör.',
 'ja': '{建設|けんせつ}では「bärande konstruktion（{建物|たてもの}を{支|ささ}える{構造|こうぞう}）」とよく{言|い}います。{基礎|きそ}、{骨組|ほねぐ}み、{耐力壁|たいりょくへき}、{階|かい}と{階|かい}の{間|あいだ}の{床|ゆか}など、{一緒|いっしょ}に{家|いえ}を{支|ささ}える{部分|ぶぶん}すべてのことです。{建物|たてもの}そのものと、その{建|た}て{方|かた}の{両方|りょうほう}を{意味|いみ}します。{構造|こうぞう}を{計算|けいさん}する{人|ひと}は「konstruktör」と{呼|よ}ばれます。'})
fix('s.balk.1', explanation={
 'sv': 'Balkar är de långa delarna som bär upp vikten i ett hus eller en bro. I nya höghus och lagerlokaler är balkarna ofta av stål och har formen av ett I eller ett H. En pelare står upp, medan en balk ligger ner och bär det som finns ovanför.',
 'ja': '「balk」は、{家|いえ}や{橋|はし}の{重|おも}さを{支|ささ}える{長|なが}い{部材|ぶざい}です。{新|あたら}しい{高層|こうそう}ビルや{倉庫|そうこ}では、{梁|はり}はよく{鋼|はがね}でできていて、I{字|じ}やH{字|じ}の{形|かたち}をしています。{柱|はしら}（pelare）は{立|た}っていますが、{梁|はり}は{横|よこ}になって、{上|うえ}にあるものを{支|ささ}えます。'})
fix('s.stötta.2', explanation={
 'sv': 'Stötta används både konkret och bildligt. På ett bygge stöttar man upp golvet mellan två våningar med tillfälliga pelare när man tar bort en bärande vägg. Bildligt betyder stötta att man hjälper en människa som har det svårt. Skillnaden mot bära är att man stöttar något tillfälligt eller som extra hjälp, medan det som bär gör det hela tiden.',
 'ja': '「stötta」は{具体的|ぐたいてき}な{意味|いみ}でも{比喩的|ひゆてき}な{意味|いみ}でも{使|つか}います。{建設|けんせつ}{現場|げんば}では、{耐力壁|たいりょくへき}を{取|と}り{除|のぞ}くとき、{仮|かり}の{柱|はしら}で{二|ふた}つの{階|かい}の{間|あいだ}の{床|ゆか}を{支|ささ}えます。{比喩的|ひゆてき}には、{困|こま}っている{人|ひと}を{助|たす}けて{支|ささ}えるという{意味|いみ}です。「bära」との{違|ちが}いは、「stötta」は{一時的|いちじてき}に、または{補助|ほじょ}として{支|ささ}えることで、「bära」はいつも{支|ささ}えていることです。'})
fix('s.bjälklag.1', explanation={
 'sv': 'Ordet kommer av bjälke: i äldre hus består bjälklaget av bjälkar av trä med golv ovanpå och tak under. I nya flerbostadshus är bjälklaget oftast en tjock platta av betong. Mellan bjälkarna kan det finnas material som håller kvar värmen, och rör och ledningar. Golvet är bara ytan som man går på, medan bjälklaget är hela konstruktionen under.',
 'ja': '{言葉|ことば}は「bjälke（{梁|はり}）」から{来|き}ています。{古|ふる}い{家|いえ}では、{木|き}の{梁|はり}の{上|うえ}に{床|ゆか}、{下|した}に{天井|てんじょう}があります。{新|あたら}しい{集合|しゅうごう}{住宅|じゅうたく}では、たいてい{厚|あつ}いコンクリートの{板|いた}です。{梁|はり}の{間|あいだ}には{熱|ねつ}を{逃|に}がさない{材料|ざいりょう}や、{管|くだ}、{配線|はいせん}が{入|はい}っていることもあります。「golv」は{歩|ある}く{表面|ひょうめん}だけですが、「bjälklag」はその{下|した}の{構造|こうぞう}{全体|ぜんたい}です。'})
reading = ('Mellan två våningar', [
 'I ett hus med flera våningar måste något skilja våningarna åt. Den delen kallas bjälklag. Bjälklaget är golv för våningen ovanför och innertak för våningen under. Det är en viktig del av husets bärande konstruktion, eftersom det tar emot lasten från människor, möbler och väggar och för den vidare till väggarna och pelarna.',
 'I äldre trähus består bjälklaget av bjälkar, alltså långa och tjocka bitar trä som går från vägg till vägg. Ovanpå bjälkarna ligger ett undergolv av brädor eller skivor, och på det lägger man det golv som man ser, till exempel parkett. Under bjälkarna sitter innertaket i rummet nedanför. I nya hus med många lägenheter är bjälklaget i stället ofta en tjock platta av betong.',
 'Ibland räcker inte bjälkarna till. Om ett rum ska bli större och en vägg ska bort, kan man behöva en balk av stål eller trä som bär lasten över den nya öppningen. En balk ligger ner och bär det som finns ovanför, medan en pelare står upp.',
 'Hur stor balken måste vara beror på materialets hållfasthet, alltså hur mycket kraft det klarar innan det går sönder. Stål har hög hållfasthet, så en balk av stål kan vara smalare än en balk av trä som bär samma last. Den som räknar på detta måste också tänka på att ett bjälklag inte får röra sig för mycket när man går på det.',
 'Under ett bygge stöttar man ofta bjälklaget med tillfälliga pelare. Då kan man ta bort en vägg eller byta en bjälke utan att golvet ovanför sjunker. Pelarna får inte tas bort förrän den nya balken sitter på plats.'],
 [ch('q1', 'detail', 'Vad ligger ovanpå bjälkarna i ett äldre trähus?', ['Ett undergolv', 'Ett innertak', 'En platta av betong', 'En balk av stål'],
     'Ovanpå bjälkarna ligger ett undergolv av brädor eller skivor, och på det lägger man det golv som man ser, till exempel parkett.', '{梁|はり}の{上|うえ}には{板|いた}などの{床下地|ゆかしたじ}があり、その{上|うえ}にフローリングなどの{見|み}える{床|ゆか}を{張|は}ります。'),
  tf('q2', 'detail', 'I nya hus med många lägenheter är bjälklaget ofta en platta av betong.', True,
     'I nya hus med många lägenheter är bjälklaget i stället ofta en tjock platta av betong.', '{新|あたら}しい{集合|しゅうごう}{住宅|じゅうたく}では、{床組|ゆかぐ}みはたいてい{厚|あつ}いコンクリートの{板|いた}です。'),
  ch('q3', 'usage', 'Vilket ord passar? Under bygget … man bjälklaget med tillfälliga pelare.', ['stöttar', 'river', 'lägger', 'målar'],
     'Under ett bygge stöttar man ofta bjälklaget med tillfälliga pelare.', '「stötta」は、{落|お}ちないように{一時的|いちじてき}に{支|ささ}えることです。{工事|こうじ}{中|ちゅう}は{仮|かり}の{柱|はしら}で{床組|ゆかぐ}みを{支|ささ}えます。'),
  tf('q4', 'inference', 'En balk av trä kan vara smalare än en balk av stål som bär samma last.', False,
     'Stål har hög hållfasthet, så en balk av stål kan vara smalare än en balk av trä som bär samma last.', '{鋼|はがね}のほうが{強度|きょうど}が{高|たか}いので、{細|ほそ}くてよいのは{鋼|はがね}の{梁|はり}のほうです。'),
  ch('q5', 'inference', 'Varför stöttar man bjälklaget innan man byter en bjälke?', ['Annars kan golvet ovanför sjunka', 'Annars blir parketten smutsig', 'Annars blir innertaket mörkt', 'Annars blir balken för tung'],
     'Då kan man ta bort en vägg eller byta en bjälke utan att golvet ovanför sjunker.', '{仮|かり}の{柱|はしら}で{支|ささ}えておけば、{上|うえ}の{床|ゆか}が{下|さ}がらずに{壁|かべ}を{取|と}り{除|のぞ}いたり{梁|はり}を{替|か}えたりできます。')])
conv = ('Ni pratar om golv, tak och ljud mellan våningar där ni bor.',
 ['Hör du grannarna på våningen ovanför? Vad tror du att det beror på?', 'Vilket golv tycker du bäst om: parkett, klinker eller något annat?',
  'Har du sett bjälkar i taket i ett gammalt hus? Var?', 'Vad skulle du vilja ändra i din bostad om du fick bygga om?'])
fd(7, 'bjalklag', 'Bjälklag', '{床組|ゆかぐ}み',
   'Lär dig förklara hur golvet mellan två våningar är byggt, hur tyngden förs vidare genom huset och varför man stöttar upp det under ett bygge.',
   '{二|ふた}つの{階|かい}の{間|あいだ}の{床|ゆか}がどのように{作|つく}られているか、{重|おも}さが{家|いえ}の{中|なか}をどう{伝|つた}わるか、そして{工事|こうじ}{中|ちゅう}になぜ{床|ゆか}を{支|ささ}えるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'hus'])
