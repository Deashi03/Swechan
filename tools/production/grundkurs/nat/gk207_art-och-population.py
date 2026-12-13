import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.utbredning.1', explanation={
    'sv': 'En arts utbredning är det område på kartan där arten lever. Man kan säga att en art har stor eller liten utbredning, och att utbredningen ökar eller minskar. I böcker om djur och växter visas utbredningen ofta som en färgad del av en karta.',
    'ja': '「utbredning」は、ある{種|しゅ}が{住|す}んでいる{地図|ちず}の{上|うえ}の{範囲|はんい}のことです。{分布|ぶんぷ}が{広|ひろ}い・{狭|せま}い、{分布|ぶんぷ}が{広|ひろ}がる・{縮|ちぢ}む、と{言|い}えます。{動物|どうぶつ}や{植物|しょくぶつ}の{本|ほん}では、{分布|ぶんぷ}は{地図|ちず}の{色|いろ}のついた{部分|ぶぶん}でよく{示|しめ}されます。'})
fix('s.ekosystem.1', explanation={
    'sv': 'Ett ekosystem kan vara stort eller litet: en skog, en sjö, en äng eller till och med ett gammalt träd. Allt som lever där hänger ihop med varandra och med miljön, till exempel ljus, vatten och jord. Om något förändras i ett ekosystem påverkar det ofta många andra delar.',
    'ja': '「ekosystem（{生態系|せいたいけい}）」は{大|おお}きいことも{小|ちい}さいこともあります。{森|もり}、{湖|みずうみ}、{草原|そうげん}、{古|ふる}い{木|き}{一本|いっぽん}でも{生態系|せいたいけい}です。そこに{生|い}きるものはすべて、おたがいに、そして{光|ひかり}・{水|みず}・{土|つち}などの{環境|かんきょう}とつながっています。{生態系|せいたいけい}の{一部|いちぶ}が{変|か}わると、ほかの{多|おお}くの{部分|ぶぶん}にも{影響|えいきょう}が{出|で}ることがよくあります。'})
fix('s.population.1', examples=[
    {'sv': 'Populationen av älgar i skogen har ökat.', 'ja': '{森|もり}のヘラジカの{個体群|こたいぐん}は{増|ふ}えました。'},
    {'sv': 'Forskarna studerar hur populationerna av fåglar förändras.', 'ja': '{研究者|けんきゅうしゃ}たちは、{鳥|とり}の{個体群|こたいぐん}がどう{変|か}わるかを{調|しら}べています。'}])
fix('s.bestånd.1',
    examples=[{'sv': 'Fiskarna är oroliga för att beståndet minskar.', 'ja': '{漁師|りょうし}たちは、{生息数|せいそくすう}が{減|へ}ることを{心配|しんぱい}しています。'},
              {'sv': 'Jägarna vill att bestånden ska vara lika stora år efter år.', 'ja': '{猟師|りょうし}たちは、{生息数|せいそくすう}が{毎年|まいとし}{同|おな}じくらいであることを{望|のぞ}んでいます。'}],
    explanation={'sv': 'Bestånd betyder ungefär samma sak som population, men ordet används mest om djur som människor jagar eller fiskar, och när man talar om hur många djur det finns. Man säger till exempel fiskbestånd, älgbestånd och vargbestånd. Ett bestånd kan vara starkt, svagt eller i fara.',
                 'ja': '「bestånd」は「population」とほぼ{同|おな}じ{意味|いみ}ですが、おもに{人|ひと}が{狩|か}ったり{漁|と}ったりする{動物|どうぶつ}について、その{数|かず}を{話|はな}すときに{使|つか}います。「fiskbestånd（{魚|さかな}の{資源量|しげんりょう}）」「älgbestånd（ヘラジカの{生息数|せいそくすう}）」「vargbestånd（オオカミの{生息数|せいそくすう}）」のように{言|い}います。{生息数|せいそくすう}は{多|おお}い、{少|すく}ない、{危|あぶ}ない{状態|じょうたい}にある、などと{言|い}えます。'})
fix('s.bestånd.2', defSv='Alla böcker eller saker som till exempel ett museum eller ett lager har.',
    defJa='{博物館|はくぶつかん}や{倉庫|そうこ}などが{持|も}っている、すべての{本|ほん}や{物|もの}。',
    examples=[{'sv': 'Museet har ett stort bestånd av gamla kartor.', 'ja': 'その{博物館|はくぶつかん}は{古|ふる}い{地図|ちず}をたくさん{所蔵|しょぞう}しています。'}])
fix('s.talrik.1', examples=[
    {'sv': 'Myggorna är talrika i fjällen på sommaren.', 'ja': '{夏|なつ}には、{山岳地帯|さんがくちたい}に{蚊|か}がたくさんいます。'},
    {'sv': 'Det finns talrika exempel på arter som har kommit tillbaka.', 'ja': '{戻|もど}ってきた{種|しゅ}の{例|れい}は{数多|かずおお}くあります。'}])
fix('s.sällsynt.1', examples=[{'sv': 'Allvarliga olyckor är sällsynta.', 'ja': '{深刻|しんこく}な{事故|じこ}はめったに{起|お}こりません。'}])
reading = ('Fjällräven i fjällen', [
 'Ett ekosystem är alla växter och djur på en plats och den miljö som de lever i. I fjällen lever fjällräven. Det är en liten räv som oftast är vit på vintern och brun eller grå på sommaren.',
 'Fjällräven är en art som är sällsynt i Sverige. För hundra år sedan jagade man den mycket, och populationen blev mycket liten. I dag får man inte jaga fjällräv. Forskare räknar varje år hur många individer det finns, och de har sett att beståndet har ökat.',
 'Fjällrävarna parar sig i slutet av vintern, och ungarna föds på våren. Hur stor en kull blir beror på hur mycket mat det finns. Fjällräven äter mest små djur som liknar möss. Ett år när de små djuren är talrika, kan en hona få mer än tio ungar. Andra år får den inga ungar alls.',
 'Fjällrävens utbredning är stor. Den lever runt hela norra delen av jorden, till exempel i Norge, på Grönland och i Kanada. Där är den ofta vanlig. Men i Sverige och Finland finns det bara få fjällrävar.',
 'Forskarna vill förstå hur ett varmare klimat påverkar ekosystemet i fjällen. När det blir varmare, kan den större röda räven flytta upp i fjällen. Den tar då maten från fjällräven.'],
 [ch('q1', 'detail', 'Varför blev populationen av fjällräv i Sverige mycket liten?', ['Man jagade den mycket', 'Klimatet blev varmare', 'Den fick för många ungar', 'Den flyttade till Kanada'],
     'För hundra år sedan jagade man den mycket, och populationen blev mycket liten.', '{百年前|ひゃくねんまえ}にたくさん{狩|か}られたので、{個体群|こたいぐん}がとても{小|ちい}さくなりました。'),
  tf('q2', 'inference', 'En fjällräv som är hona får lika många ungar varje år.', False,
     'Andra år får den inga ungar alls.', '{食|た}べ{物|もの}が{少|すく}ない{年|とし}には、{子|こ}どもをまったく{産|う}まないこともあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Det finns bara få fjällrävar i Sverige. Fjällräven är … här.”', ['sällsynt', 'talrik', 'vanlig', 'stor'],
     'Fjällräven är en art som är sällsynt i Sverige.', '{数|かず}がとても{少|すく}ないので「sällsynt（{数|かず}の{少|すく}ない）」を{使|つか}います。'),
  ch('q4', 'detail', 'När parar sig fjällrävarna?', ['I slutet av vintern', 'På hösten', 'Mitt i sommaren', 'Tidigt på våren, när ungarna föds'],
     'Fjällrävarna parar sig i slutet av vintern, och ungarna föds på våren.', 'ホッキョクギツネは{冬|ふゆ}の{終|お}わりに{交尾|こうび}し、{春|はる}に{子|こ}どもが{生|う}まれます。'),
  tf('q5', 'inference', 'Fjällräven är sällsynt i hela världen.', False,
     'Där är den ofta vanlig.', 'ノルウェーやグリーンランド、カナダではよく{見|み}られるので、{世界中|せかいじゅう}で{少|すく}ないわけではありません。')])
conv = ('Ni pratar om djur som är sällsynta eller talrika där ni bor.',
 ['Vilka djur är talrika där du bor, och vilka är sällsynta?', 'Har du sett ett vilt djur som är sällsynt i ditt land?',
  'Tycker du att det är rätt att förbjuda jakt på sällsynta arter? Varför?', 'Hur kan ett varmare klimat förändra naturen i ditt land?'])
facts = [
 ('Fjällräven har varit fredad i Sverige sedan 1928, efter hård jakt för pälsens skull i början av 1900-talet. Den är starkt hotad i Sverige och Finland, men populationen i Sverige har ökat sedan omkring år 2000 tack vare stödutfodring och åtgärder mot rödräv.', 'Naturvårdsverket, ”Åtgärdsprogram för fjällräv”; SLU Artdatabanken, ”Fjällräv”', 'årligen'),
 ('Fjällräven har cirkumpolär utbredning (bland annat Norge, Grönland, Kanada, Alaska och Sibirien) och är vanlig i stora delar av Arktis. Den parar sig sent på vintern och ungarna föds i maj–juni.', 'Nationalencyklopedin, uppslaget ”fjällräv”; IUCN Red List, Vulpes lagopus', 'aldrig'),
 ('Fjällrävens kullstorlek beror på tillgången på smågnagare, främst lämlar; under goda lämmelår kan kullarna bli över tio ungar, och under dåliga år föds få eller inga ungar. Rödräven konkurrerar med fjällräven när klimatet blir varmare.', 'Naturvårdsverket, ”Åtgärdsprogram för fjällräv”', 'aldrig'),
]
gk(207, 'art-och-population', 'Art och population', '{種|しゅ}と{個体群|こたいぐん}',
   'Lär dig hur biologer beskriver arter och populationer, hur man vet om en art är vanlig eller sällsynt, och vad som gör att en population växer eller minskar.',
   '{生物学者|せいぶつがくしゃ}が{種|しゅ}や{個体群|こたいぐん}をどのように{表|あらわ}すか、ある{種|しゅ}が{多|おお}いか{少|すく}ないかをどう{知|し}るか、そして{個体群|こたいぐん}が{増|ふ}えたり{減|へ}ったりする{理由|りゆう}を{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'ekologi'], factSources=facts)
