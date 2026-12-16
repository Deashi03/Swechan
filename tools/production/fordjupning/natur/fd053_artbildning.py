import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.förädla.2', explanation={
 'sv': 'I biologin betyder förädla att människor tar fram nya sorter genom att välja ut de bästa plantorna eller djuren och låta dem föröka sig. Nästan alla grönsaker och frukter som vi äter har förädlats, och likaså vete och ris.',
 'ja': '{生物学|せいぶつがく}での「förädla」は、{一番|いちばん}よい{植物|しょくぶつ}や{動物|どうぶつ}を{選|えら}んで{殖|ふ}やし、{新|あたら}しい{品種|ひんしゅ}を{作|つく}ることです。わたしたちが{食|た}べる{野菜|やさい}や{果物|くだもの}のほとんどは{品種改良|ひんしゅかいりょう}されています。{小麦|こむぎ}や{米|こめ}も{同|おな}じです。'})
fix('s.förädla.1', defSv='Göra en råvara till något som är mer värt, till exempel göra träd till papper.',
 defJa='{原料|げんりょう}に{手|て}を{加|くわ}えて、もっと{価値|かち}のあるものにする。たとえば{木|き}を{紙|かみ}にする。',
 examples=[{'sv': 'Råvarorna förädlas i Sverige innan de säljs till andra länder.', 'ja': '{原料|げんりょう}はスウェーデンで{加工|かこう}されてから、ほかの{国|くに}に{売|う}られます。'},
  {'sv': 'Mycket av skogen förädlas till papper.', 'ja': '{森|もり}の{木|き}の{多|おお}くは、{紙|かみ}に{加工|かこう}されます。'}])
fix('s.avskild.1', examples=[
 {'sv': 'Stugan ligger avskild på en liten ö.', 'ja': 'その{小屋|こや}は、{小|ちい}さな{島|しま}にぽつんと{離|はな}れて{建|た}っています。'},
 {'sv': 'Huset har ett avskilt läge i skogen.', 'ja': 'その{家|いえ}は{森|もり}の{中|なか}の{人里離|ひとざとはな}れた{場所|ばしょ}にあります。'}])
fix('s.åsna.1', defSv='Ett djur som liknar en liten grå häst med långa öron.',
 defJa='{耳|みみ}が{長|なが}くて、{小|ちい}さな{灰色|はいいろ}の{馬|うま}に{似|に}た{動物|どうぶつ}。')
fix('s.korsning.2', explanation={
 'sv': 'En korsning är ett djur eller en växt vars föräldrar är olika, till exempel av två olika arter eller sorter. Man säger en korsning mellan A och B. Ett djur som har en åsna och en häst som föräldrar är en korsning mellan två arter, och det kan nästan aldrig få egna ungar. Verbet är korsa.',
 'ja': '「korsning」は、{種|しゅ}や{品種|ひんしゅ}の{違|ちが}う{親|おや}から{生|う}まれた{動物|どうぶつ}や{植物|しょくぶつ}のことです。「en korsning mellan A och B（AとBの{雑種|ざっしゅ}）」と{言|い}います。ロバと{馬|うま}を{親|おや}にもつ{動物|どうぶつ}は{二|ふた}つの{種|しゅ}の{雑種|ざっしゅ}で、{自分|じぶん}の{子|こ}をほとんど{残|のこ}せません。{動詞|どうし}は「korsa」です。'})
fix('s.ofruktsam.1', examples=[
 {'sv': 'En korsning mellan åsna och häst är nästan alltid ofruktsam.', 'ja': 'ロバと{馬|うま}の{雑種|ざっしゅ}は、ほとんどの{場合|ばあい}{子|こ}を{残|のこ}せません。'},
 {'sv': 'Om korsningen ger ofruktsamma ungar räknas föräldrarna som två arter.', 'ja': '{交配|こうはい}して{生|う}まれた{子|こ}に{生殖能力|せいしょくのうりょく}がなければ、{親|おや}は{別|べつ}の{種|しゅ}とされます。'}])
reading = ('Finkarna på öarna', [
 'Galapagos är en ögrupp i Stilla havet, långt från den stora kontinenten Sydamerika. Öarna har aldrig haft någon landbrygga till fastlandet. Djur och växter som koloniserade öarna kom flygande, simmande eller flytande på trädstammar.',
 'För länge sedan kom en liten population finkar till öarna. Havet mellan öarna blev en barriär, och grupperna på de olika öarna blev avskilda från varandra. På varje ö fanns det olika mat.',
 'Generation efter generation förändrades näbbarna. På en ö fick finkarna kraftiga näbbar som kunde knäcka hårda frön, på en annan smala näbbar för insekter. Till slut var skillnaderna så stora att fåglarna från olika öar inte längre parade sig med varandra när de möttes. Det kallas artbildning.',
 'En art är en grupp som kan para sig och få ungar som också kan få ungar. Häst och åsna kan få en korsning, men den är nästan alltid ofruktsam. Därför är häst och åsna två olika arter.',
 'Darwin besökte öarna år 1835. Han visste att människor kan förädla djur, till exempel hundar och hästar, genom att välja vilka som ska få ungar. Det han såg på öarna hjälpte honom att förstå att naturen kan göra något liknande, och att nya arter kan uppstå så.'],
 [ch('q1', 'detail', 'Hur kom djur och växter till Galapagos?', ['De kom flygande, simmande eller flytande', 'De gick över en landbrygga', 'Människor tog dit dem', 'De fanns där innan öarna bildades'],
     'Djur och växter som koloniserade öarna kom flygande, simmande eller flytande på trädstammar.', '{島|しま}に{来|き}た{動物|どうぶつ}や{植物|しょくぶつ}は、{飛|と}んだり{泳|およ}いだり、{木|き}の{幹|みき}に{乗|の}って{流|なが}されたりしてやって{来|き}ました。'),
  ch('q2', 'usage', 'Vad blev havet mellan öarna för finkarna?', ['En barriär', 'En landbrygga', 'En korsning', 'En art'],
     'Havet mellan öarna blev en barriär, och grupperna på de olika öarna blev avskilda från varandra.', '{島|しま}の{間|あいだ}の{海|うみ}は、フィンチにとって{行|ゆ}き{来|き}を{妨|さまた}げる「barriär（{障壁|しょうへき}）」になりました。'),
  tf('q3', 'inference', 'Finkarna på olika öar fick olika näbbar eftersom de åt olika mat.', True,
     'På en ö fick finkarna kraftiga näbbar som kunde knäcka hårda frön, på en annan smala näbbar för insekter.', '{島|しま}ごとに{食|た}べ{物|もの}が{違|ちが}ったので、{硬|かた}い{種|たね}を{割|わ}る{太|ふと}いくちばしや、{虫|むし}を{取|と}る{細|ほそ}いくちばしができました。'),
  tf('q4', 'detail', 'En korsning mellan häst och åsna kan nästan alltid få egna ungar.', False,
     'Häst och åsna kan få en korsning, men den är nästan alltid ofruktsam.', '{馬|うま}とロバの{雑種|ざっしゅ}は、ほとんどの{場合|ばあい}{子|こ}を{残|のこ}せません。'),
  ch('q5', 'inference', 'Vad är lika när människor förädlar djur och när nya arter uppstår i naturen?', ['Vissa djur får ungar och andra inte', 'Båda kräver en landbrygga', 'Båda går mycket snabbt', 'Båda gör djuren ofruktsamma'],
     'Det han såg på öarna hjälpte honom att förstå att naturen kan göra något liknande, och att nya arter kan uppstå så.', '{品種改良|ひんしゅかいりょう}では{人間|にんげん}が、{自然|しぜん}の{中|なか}では{環境|かんきょう}が、どの{個体|こたい}が{子|こ}を{残|のこ}すかを{決|き}めます。')])
conv = ('Ni pratar om hur nya arter uppstår och om djur som människan har förädlat.',
 ['Vilka djur eller växter tror du att människan har förädlat mest?', 'Känner du till djur som bara finns på en avskild ö?',
  'Varför tror du att Darwins resa blev så viktig?', 'Finns det arter i Japan som bara finns där?'])
fd(53, 'artbildning', 'Artbildning', '{種分化|しゅぶんか}',
   'Lär dig förklara hur nya arter uppstår när grupper skiljs åt, vad som räknas som en art och hur människans förädling liknar naturens.',
   'グループが{分|わ}かれると{新|あたら}しい{種|しゅ}がどのように{生|う}まれるか、{何|なに}を{一|ひと}つの{種|しゅ}と{呼|よ}ぶか、そして{人間|にんげん}の{品種改良|ひんしゅかいりょう}が{自然|しぜん}とどう{似|に}ているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['biologi', 'evolution'])
