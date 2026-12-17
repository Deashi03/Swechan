import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.överhettas.1', explanation={
    'sv': 'Om en maskin går för hårt, eller om den saknar olja eller inte kyls, kan den överhettas. Då kan delar smälta, gå sönder eller börja brinna. Verbet slutar alltid på -s: Datorn överhettas, och motorn har överhettats. Bli varm är vanligt och ofarligt, men överhettas betyder att det blir farligt varmt.',
    'ja': '{機械|きかい}を{無理|むり}に{動|うご}かしたり、オイルが{足|た}りなかったり、{冷|ひ}やされなかったりすると、{過熱|かねつ}することがあります。そうなると{部品|ぶひん}が{溶|と}けたり、{壊|こわ}れたり、{燃|も}えだしたりします。この{動詞|どうし}はいつも -s で{終|お}わります：「Datorn överhettas（パソコンが{過熱|かねつ}する）」「motorn har överhettats（エンジンがオーバーヒートした）」。「bli varm（{温|あたた}かくなる）」はふつうで{危険|きけん}ではありませんが、「överhettas」は{危険|きけん}なほど{熱|あつ}くなることです。'})
fix('s.kärva.1', explanation={
    'sv': 'Ett lås, en dörr eller en växel som kärvar går inte lätt och jämnt, utan man måste ta i. Det beror ofta på smuts, rost eller att något behöver smörjas. Man kan också säga att ett samtal eller ett samarbete kärvar när det inte går bra. Motsatsen är att en del sitter för löst.',
    'ja': '{錠|じょう}、ドア、ギアなどが「kärvar」と{言|い}うと、なめらかに{動|うご}かず、{力|ちから}を{入|い}れないといけない{状態|じょうたい}です。{汚|よご}れやさびや{油切|あぶらぎ}れが{原因|げんいん}のことがよくあります。{話|はな}し{合|あ}いや{協力|きょうりょく}がうまく{進|すす}まないときにも「kärvar」と{言|い}います。{反対|はんたい}は、{部品|ぶひん}がゆるすぎることです。'})
fix('s.remskiva.1', explanation={
    'sv': 'En remskiva fungerar som ett kugghjul för en rem. Motorn snurrar en liten remskiva, remmen går runt den och runt en större remskiva, och så snurrar maskinen. Ett kugghjul har kuggar, men en remskiva har ett slätt spår för en rem.',
    'ja': 'プーリーは、ベルトのための{歯車|はぐるま}のようなものです。エンジンが{小|ちい}さなプーリーを{回|まわ}し、ベルトがそれと{大|おお}きなプーリーにかかって、{機械|きかい}が{回|まわ}ります。{歯車|はぐるま}には{歯|は}がありますが、プーリーにはベルト{用|よう}のなめらかな{溝|みぞ}があります。'})
fix('s.tandrem.1', explanation={
    'sv': 'En tandrem har kuggar som passar i kuggar på remskivorna. Därför glider den inte, och delarna i en motor rör sig exakt i takt. En vanlig rem är slät och kan glida lite.',
    'ja': 'タイミングベルトには{歯|は}があって、プーリーの{歯|は}とかみ{合|あ}います。そのためすべらず、エンジンの{部品|ぶひん}がぴったり{同|おな}じタイミングで{動|うご}きます。ふつうのベルトはなめらかで、{少|すこ}しすべることがあります。'})

reading = ('Hur kraften kommer fram', [
 'Många maskiner har en motor som snurrar, men det som ska röra sig sitter ofta en bit bort. Då behövs något som för kraften vidare. På en cykel är det oftast en kedja, alltså många små ringar av metall som sitter ihop. I en tvättmaskin eller en bilmotor är det ofta en rem av gummi.',
 'En rem går runt två remskivor, runda hjul med ett spår runt kanten. När motorn snurrar den lilla remskivan, följer remmen med och snurrar den stora. En vanlig rem är slät och kan glida lite. En tandrem har små kuggar på insidan som passar i kuggar på remskivorna. Därför glider den inte, och delarna i en motor kan röra sig exakt i takt.',
 'Delar som rör sig mot varandra måste smörjas. Olja är tunn och används till exempel i motorer, där den också kyler. Fett är tjockare och stannar kvar där man lägger det, till exempel i ett lager. Om en motor saknar olja, eller om den går för hårt länge, kan den överhettas.',
 'Man kan ofta höra och känna när något är fel. En del som kärvar går tungt och fastnar lite, ofta för att den är torr eller smutsig. En del som glappar sitter tvärtom för löst och rör sig åt sidan. Metall som gnisslar mot metall är ett tecken på att något behöver smörjas eller bytas.',
 'Den som lagar maskiner lyssnar därför noga. Om en tandrem går av i en bilmotor kan hela motorn skadas, så den byts efter ett visst antal mil.'],
 [ch('q1', 'detail', 'Vad har en tandrem som en vanlig rem saknar?', ['Små kuggar på insidan', 'Ringar av metall', 'Ett spår runt kanten', 'Olja på utsidan'],
     'En tandrem har små kuggar på insidan som passar i kuggar på remskivorna.', 'タイミングベルトには、プーリーの{歯|は}とかみ{合|あ}う{小|ちい}さな{歯|は}が{内側|うちがわ}についています。'),
  tf('q2', 'detail', 'Fett är tunnare än olja.', False,
     'Fett är tjockare och stannar kvar där man lägger det, till exempel i ett lager.', 'グリースはオイルより{厚|あつ}く、{塗|ぬ}った{場所|ばしょ}にとどまります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Hjulet sitter för löst. Det ___.”', ['glappar', 'kärvar', 'överhettas', 'smörjs'],
     'En del som glappar sitter tvärtom för löst och rör sig åt sidan.', 'ゆるすぎて{横|よこ}に{動|うご}く{部品|ぶひん}は「glappar」と{言|い}います。'),
  tf('q4', 'inference', 'En motor utan olja kan bli farligt varm.', True,
     'Om en motor saknar olja, eller om den går för hårt länge, kan den överhettas.', 'オイルがないと、エンジンはオーバーヒートすることがあります。'),
  ch('q5', 'inference', 'Varför byter man tandremmen i en bil efter ett visst antal mil?', ['För att hela motorn kan skadas om den går av', 'För att den börjar gnissla', 'För att den behöver olja', 'För att den blir för tjock'],
     'Om en tandrem går av i en bilmotor kan hela motorn skadas, så den byts efter ett visst antal mil.', 'タイミングベルトが{切|き}れるとエンジン{全体|ぜんたい}が{壊|こわ}れることがあるので、{一定|いってい}の{距離|きょり}を{走|はし}ったら{交換|こうかん}します。')])
conv = ('Ni pratar om ljud och problem med cyklar, bilar och maskiner hemma.',
 ['Har du en cykel eller en maskin som gnisslar eller kärvar? Vad har du gjort åt det?', 'Vad tror du är bäst på en cykel, kedja eller rem? Varför?',
  'Har en dator eller en telefon överhettats för dig någon gång?', 'Lagar du saker själv, eller lämnar du dem till någon annan?'])
fo(25, 'remmar-kedjor-och-smorjning', 'Remmar, kedjor och smörjning', 'ベルト、チェーン、{潤滑|じゅんかつ}',
   'Lär dig förklara hur en rem eller en kedja för kraften vidare i en maskin, och beskriva ljud och tecken på att något behöver smörjas eller bytas.',
   'ベルトやチェーンが{機械|きかい}の{中|なか}でどのように{力|ちから}を{伝|つた}えるかを{説明|せつめい}し、{油|あぶら}をさしたり{交換|こうかん}したりする{必要|ひつよう}があるときの{音|おと}やしるしを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'maskiner'])
