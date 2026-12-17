import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sank.1', explanation={'sv': 'Sank används om mark som är blöt hela tiden, till exempel nära en myr, en sjö eller en å. På sank mark är det svårt att gå, och vanliga träd växer dåligt där. Ordet är lite mer formellt än blöt.',
 'ja': '「sank」は、いつも{水|みず}を{含|ふく}んでいる{土地|とち}について{使|つか}います。{湿原|しつげん}や{湖|みずうみ}、{川|かわ}の{近|ちか}くなどです。こうした{土地|とち}は{歩|ある}きにくく、ふつうの{木|き}はあまり{育|そだ}ちません。「blöt（ぬれた）」より{少|すこ}しかたい{言葉|ことば}です。'})
fix('s.göl.1', explanation={'sv': 'En göl är en mycket liten sjö, ofta så liten att den inte har något eget namn. Gölar finns i skogen och på myrar, och vattnet är ofta brunt eller nästan svart av gamla växtdelar. Ordet är vanligt i södra och mellersta Sverige.',
 'ja': '「göl」は、とても{小|ちい}さな{湖|みずうみ}のことで、{名前|なまえ}がついていないことも{多|おお}いです。{森|もり}や{湿原|しつげん}にあり、{水|みず}は{古|ふる}い{植物|しょくぶつ}のかけらのせいで{茶色|ちゃいろ}や{黒|くろ}に{近|ちか}い{色|いろ}をしていることがよくあります。スウェーデンの{南部|なんぶ}と{中部|ちゅうぶ}でよく{使|つか}われる{言葉|ことば}です。'})
reading = ('Från gamla ekar till blöta myrar', [
 'I södra Sverige finns många gamla ekar. En jätteek kan vara flera hundra år gammal och så tjock att det behövs flera människor för att nå runt stammen. Sverige har ovanligt många jätteekar jämfört med andra länder i Europa.',
 'En gammal ek blir ofta ett hålträd. I stammen bildas hål där fåglar, fladdermöss och insekter kan bo. Många sällsynta skalbaggar lever bara i sådana träd. På hösten faller ekollon från eken. De är mat för många djur, till exempel fåglar och möss, som gömmer dem i marken. Några av ekollonen som djuren glömmer blir nya ekar.',
 'Efter lövfällningen på hösten ligger löven kvar på marken. Löven blir långsamt till jord, och då kommer näringen tillbaka till marken. Därför är jorden i en lövskog ofta bördig.',
 'Helt annorlunda är det på en myr. Marken är sank, och man sjunker ner om man går utanför spången, den smala vägen av brädor. Det växer tuvor av gräs, och här och där finns en göl med mörkt vatten.',
 'En mosse är en sorts myr som bara får vatten från regn och snö. Därför är den mycket näringsfattig, och bara vissa växter klarar sig där, till exempel mossor och ljung. I det sura och blöta vattnet bryts gamla växtdelar nästan inte ner. I stället blir de långsamt till ny mark, och på så sätt kan mossen lagra kol i tusentals år.'],
 [ch('q1', 'detail', 'Vad är en jätteek?', ['En mycket gammal och tjock ek', 'En ung och hög ek', 'En ek som stormen har fällt', 'En ek som har tappat alla löv'],
     'En jätteek kan vara flera hundra år gammal och så tjock att det behövs flera människor för att nå runt stammen.', 'ナラの{巨木|きょぼく}は{樹齢|じゅれい}{数百年|すうひゃくねん}にもなり、{何人|なんにん}もの{人|ひと}が{手|て}をつながないと{幹|みき}を{囲|かこ}めないほど{太|ふと}くなります。'),
  tf('q2', 'inference', 'Djur hjälper till att få nya ekar att växa.', True,
     'Några av ekollonen som djuren glömmer blir nya ekar.', '{動物|どうぶつ}が{忘|わす}れたどんぐりの{一部|いちぶ}が、{新|あたら}しいナラになります。'),
  ch('q3', 'detail', 'Vad händer med löven efter lövfällningen?', ['De blir långsamt till jord', 'De blåser bort till myren', 'De blir till ekollon', 'De sitter fast på träden igen'],
     'Löven blir långsamt till jord, och då kommer näringen tillbaka till marken.', '{葉|は}はゆっくりと{土|つち}になり、{栄養|えいよう}が{地面|じめん}に{戻|もど}ります。'),
  ch('q4', 'usage', 'Varför ska man gå på spången över en myr?', ['Marken är sank, och man sjunker ner', 'Marken är för torr och hård', 'Det växer gamla ekar där', 'Gölarna är farliga för djuren'],
     'Marken är sank, och man sjunker ner om man går utanför spången, den smala vägen av brädor.', '{地面|じめん}がじめじめしているので、{木道|もくどう}の{外|そと}を{歩|ある}くと{足|あし}が{沈|しず}んでしまいます。'),
  tf('q5', 'inference', 'En mosse får vatten från marken runt omkring och har därför mycket näring.', False,
     'En mosse är en sorts myr som bara får vatten från regn och snö.', '{泥炭地|でいたんち}は{雨|あめ}と{雪|ゆき}からしか{水|みず}をもらわないので、{栄養|えいよう}が{乏|とぼ}しいのです。')])
conv = ('Ni pratar om gamla träd och om att gå ut i naturen.',
 ['Finns det något mycket gammalt träd som du känner till?', 'Har du gått på en spång över en myr? Hur var det?',
  'Varför tror du att många sällsynta djur bor i gamla träd?', 'Finns det myrar eller våtmarker i Japan som man kan besöka?'])
fd(307, 'gamla-ekar-och-sanka-myrar', 'Gamla ekar och sanka myrar', '{古|ふる}いナラの{木|き}とじめじめした{湿原|しつげん}',
   'Lär dig beskriva livet i och runt gamla ekar och hur en myr ser ut, och förklara varför en mosse har så lite näring.',
   '{古|ふる}いナラの{木|き}とそのまわりの{生|い}き{物|もの}、{湿原|しつげん}のようすについて{説明|せつめい}し、なぜ{泥炭地|でいたんち}には{栄養|えいよう}がとても{少|すく}ないのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'natur'])
