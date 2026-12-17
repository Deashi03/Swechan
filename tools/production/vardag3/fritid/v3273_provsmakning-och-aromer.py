import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.munkänsla.1', defSv='Hur mat eller dryck känns i munnen, till exempel len, torr eller krämig.',
    defJa='{食|た}べ{物|もの}や{飲|の}み{物|もの}が{口|くち}の{中|なか}でどう{感|かん}じられるか。なめらか、{乾|かわ}いた{感|かん}じ、クリーミーなど。',
    explanation={
    'sv': 'Munkänsla handlar inte om smak utan om känsel: är drycken tunn som vatten eller tjock som grädde, är chokladen len eller torr? Japanskan har många ord för sådant, till exempel mochimochi. På svenska beskriver man munkänslan med adjektiv som len, krämig och torr. Ordet används mest vid provsmakning och i texter om mat och dryck.',
    'ja': '「munkänsla」は{味|あじ}ではなく、{口|くち}の{中|なか}の{感覚|かんかく}のことです。{飲|の}み{物|もの}が{水|みず}のようにさらっとしているか、クリームのように{濃|こ}いか、チョコレートがなめらかか、{乾|かわ}いた{感|かん}じか。{日本語|にほんご}には「もちもち」など{多|おお}くの{言葉|ことば}がありますが、スウェーデン{語|ご}では「len（なめらか）」「krämig（クリーミー）」「torr（{乾|かわ}いた）」などの{形容詞|けいようし}で{表|あらわ}します。{主|おも}にテイスティングや、{食|た}べ{物|もの}・{飲|の}み{物|もの}についての{文章|ぶんしょう}で{使|つか}います。'})
fix('s.luftig.3', explanation={
    'sv': 'Ett luftigt bröd är lätt och har många hål med luft i. Motsatsen är ett tätt bröd, som är tungt och hårt.',
    'ja': '「luftigt bröd」は、{中|なか}に{空気|くうき}の{穴|あな}がたくさんある{軽|かる}いパンです。{反対|はんたい}は{中|なか}がつまったパンで、{重|おも}くてかたいです。'})
reading = ('Sex bitar choklad', [
 'En fredagskväll går Aiko och Erik på en provsmakning av choklad. På bordet ligger sex små smakprov på ett fat. Det är en blindprovning: ingen vet vilken choklad som är vilken.',
 '– Stoppa inte chokladen i munnen direkt, säger ledaren Maria. Börja med näsan. Hur doftar den? Luktsinnet betyder mycket för hur vi känner smak. Erik luktar länge. – Den här doften får mig att tänka på kaffe, säger han.',
 'Sedan provsmakar de. Chokladen ska smälta långsamt på tungan. Maria ber dem tänka på tre saker: sötma, syra och beska. Den första chokladen är fruktig, nästan som hallon. Den andra är fyllig och lite rökig. – Jag känner ett inslag av nötter också, säger Aiko. Mellan proven äter de en bit luftigt vitt bröd och dricker vatten.',
 'Munkänslan är också viktig. Är chokladen len eller torr? Och hur länge stannar eftersmaken kvar? Alla skriver smakanteckningar och betygsätter varje prov från ett till fem.',
 '– I Japan provsmakar man te på nästan samma sätt, berättar Aiko. Man tittar, doftar och smakar. Till slut visar Maria vilka sorter de har ätit. Eriks favorit var den billigaste. – Det är därför man ska prova blint, säger Maria och skrattar.'],
 [ch('q1', 'detail', 'Vad är det för provsmakning?', ['En blindprovning av choklad', 'En provsmakning av kaffe', 'En kurs i att baka', 'En tävling i att äta fort'],
     'Det är en blindprovning: ingen vet vilken choklad som är vilken.', 'どれがどのチョコレートかわからない、ブラインドテイスティングです。'),
  ch('q2', 'detail', 'Vad ska de börja med, enligt Maria?', ['Att dofta på chokladen', 'Att äta upp chokladen', 'Att skriva betyg', 'Att dricka vatten'],
     'Börja med näsan.', 'まず{鼻|はな}で{香|かお}りをかぎます。'),
  ch('q3', 'detail', 'Hur beskrivs den första chokladen?', ['Den är fruktig', 'Den är rökig', 'Den är salt', 'Den är utan smak'],
     'Den första chokladen är fruktig, nästan som hallon.', '{最初|さいしょ}のチョコレートはフルーティーで、ラズベリーのようです。'),
  tf('q4', 'usage', 'Munkänsla handlar om hur chokladen känns i munnen.', True,
     'Är chokladen len eller torr?', '「munkänsla」は{味|あじ}ではなく、なめらかか{乾|かわ}いた{感|かん}じかなど、{口|くち}の{中|なか}での{感|かん}じ{方|かた}のことです。'),
  tf('q5', 'inference', 'Erik tyckte bäst om den dyraste chokladen.', False,
     'Eriks favorit var den billigaste.', 'エリックのお{気|き}に{入|い}りは、いちばん{安|やす}いチョコレートでした。')])
conv = ('Ni provsmakar två sorter av något, till exempel te eller choklad, och jämför dem.',
 ['Har du varit på en provsmakning? Vad smakade ni på?', 'Beskriv smaken av ditt favoritte eller favoritkaffe: sötma, syra, beska?',
  'Vilka japanska ord för munkänsla är svåra att översätta till svenska?', 'Tror du att priset påverkar hur något smakar? Varför?'])
v3(273, 'provsmakning-och-aromer', 'Provsmakning och aromer', 'テイスティングと{香|かお}り',
   'Lär dig beskriva smak och doft när du provsmakar, berätta hur något känns i munnen och säga vad du tycker om det du har smakat.',
   'テイスティングで{味|あじ}や{香|かお}りを{説明|せつめい}し、{口|くち}の{中|なか}でどう{感|かん}じるかを{話|はな}し、{味|あじ}わったものについて{自分|じぶん}の{感想|かんそう}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'hobby', 'smak'])
