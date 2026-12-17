import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Obs: på vägen kommer tiomodul 120 före tiomodul 15 (atom, elektron …); därför används elektronhölje och byggsten (tiomodul 34).
fix('s.medelvärde.1', explanation={
    'sv': 'Ett medelvärde visar hur något brukar vara. Man lägger ihop alla värden och delar med antalet. Meteorologer räknar ut medelvärden för en period på trettio år, till exempel 1991–2020. De kallas normalvärden, och man jämför vädret i dag med dem. Genomsnitt betyder nästan samma sak, men medelvärde är vanligare när man räknar exakt.',
    'ja': '「medelvärde（{平均値|へいきんち}）」は、ふつうどのくらいかを{示|しめ}します。すべての{値|あたい}を{足|た}して、その{数|かず}で{割|わ}ります。{気象学|きしょうがく}では、たとえば1991～2020{年|ねん}のような{三十年間|さんじゅうねんかん}の{平均値|へいきんち}を{計算|けいさん}します。これを「normalvärde（{平年値|へいねんち}）」と{呼|よ}び、{今|いま}の{天気|てんき}と{比|くら}べます。「genomsnitt」もほぼ{同|おな}じ{意味|いみ}ですが、{正確|せいかく}に{計算|けいさん}するときは「medelvärde」のほうがよく{使|つか}われます。'})
fix('s.grupp.2', explanation={
    'sv': 'I periodiska systemet kallar man kolumnerna för grupper. Det finns 18 grupper, och man ger dem nummer från vänster till höger. Grundämnen i samma grupp liknar varandra, eftersom deras minsta byggstenar har lika många delar med negativ laddning längst ut i elektronhöljet. Därför kan man ofta gissa hur ett ämne beter sig om man vet vilken grupp det står i.',
    'ja': '{周期表|しゅうきひょう}では、{縦|たて}の{列|れつ}を「grupp（{族|ぞく}）」と{呼|よ}びます。18の{族|ぞく}があり、{左|ひだり}から{右|みぎ}へ{番号|ばんごう}をつけます。{同|おな}じ{族|ぞく}の{元素|げんそ}は、{原子|げんし}のいちばん{外側|そとがわ}の{電子|でんし}の{数|かず}が{同|おな}じなので、よく{似|に}ています。そのため、どの{族|ぞく}にあるかがわかれば、その{物質|ぶっしつ}の{性質|せいしつ}をある{程度|ていど}{予想|よそう}できます。'})
fix('s.period.2',
    examples=[{'sv': 'Helium står i den första perioden, och kväve och syre står i den andra.', 'ja': 'ヘリウムは{第|だい}1{周期|しゅうき}に、{窒素|ちっそ}と{酸素|さんそ}は{第|だい}2{周期|しゅうき}にあります。'}],
    explanation={'sv': 'Raderna i periodiska systemet kallas perioder, och det finns sju. I varje ny period har elektronhöljet ett lager till. Namnet kommer av att liknande egenskaper kommer tillbaka i varje ny rad.',
                 'ja': '{周期表|しゅうきひょう}の{横|よこ}の{行|ぎょう}を「period（{周期|しゅうき}）」と{呼|よ}び、{七|なな}つあります。{新|あたら}しい{周期|しゅうき}になるたびに、{電子|でんし}の{部分|ぶぶん}の{層|そう}（{電子殻|でんしかく}）が{一|ひと}つ{増|ふ}えます。{行|ぎょう}が{変|か}わるたびに{似|に}た{性質|せいしつ}がくり{返|かえ}し{現|あらわ}れることから、この{名前|なまえ}がついています。'})
fix('s.period.3',
    defSv='Den tid det tar innan en rörelse som går fram och tillbaka, till exempel en våg, börjar om.',
    defJa='{行|い}ったり{来|き}たりする{動|うご}き（たとえば{波|なみ}）が、また{始|はじ}めに{戻|もど}るまでの{時間|じかん}。',
    examples=[{'sv': 'Om något går fram och tillbaka 50 gånger på en sekund, är en period en femtiondels sekund.', 'ja': '1{秒|びょう}に50{回|かい}{往復|おうふく}するなら、{一周期|いっしゅうき}は50{分|ぶん}の1{秒|びょう}です。'},
              {'sv': 'Om frekvensen ökar blir perioderna kortare.', 'ja': '{周波数|しゅうはすう}が{上|あ}がると、{周期|しゅうき}は{短|みじか}くなります。'}])
fix('s.reaktiv.1',
    examples=[{'sv': 'Klor är mycket reaktivt.', 'ja': '{塩素|えんそ}はとても{反応|はんのう}しやすいです。'},
              {'sv': 'Guld är inte särskilt reaktivt och reagerar nästan inte med luft eller vatten.', 'ja': '{金|きん}はあまり{反応|はんのう}しやすくなく、{空気|くうき}や{水|みず}とほとんど{反応|はんのう}しません。'}],
    explanation={'sv': 'Ett reaktivt ämne reagerar lätt med andra ämnen, till exempel med syret i luften eller med vatten. Motsatsen är ett ämne som nästan aldrig reagerar, som guld eller helium. Ju mer reaktivt ett ämne är, desto försiktigare måste man vara med det.',
                 'ja': '「reaktiv」な{物質|ぶっしつ}は、{空気|くうき}{中|ちゅう}の{酸素|さんそ}や{水|みず}など、ほかの{物質|ぶっしつ}と{簡単|かんたん}に{反応|はんのう}します。{反対|はんたい}は、{金|きん}やヘリウムのように、ほとんど{反応|はんのう}しない{物質|ぶっしつ}です。{反応|はんのう}しやすい{物質|ぶっしつ}ほど、{扱|あつか}いに{注意|ちゅうい}が{必要|ひつよう}です。'})
fix('s.alkalimetall.1',
    defSv='En av de mjuka, mycket reaktiva metallerna i grupp 1 i periodiska systemet.',
    defJa='{周期表|しゅうきひょう}の{第|だい}1{族|ぞく}にある、やわらかくてとても{反応|はんのう}しやすい{金属|きんぞく}。',
    examples=[{'sv': 'Alkalimetallerna reagerar mycket starkt med vatten.', 'ja': 'アルカリ{金属|きんぞく}は{水|みず}と{激|はげ}しく{反応|はんのう}します。'},
              {'sv': 'Alla alkalimetaller är så mjuka att man kan skära dem med en kniv.', 'ja': 'アルカリ{金属|きんぞく}はどれも、ナイフで{切|き}れるほどやわらかいです。'}],
    explanation={'sv': 'Alkalimetallerna står längst till vänster i periodiska systemet, i grupp 1. De är så mjuka att man kan skära dem med en kniv, och de reagerar mycket starkt med vatten. Därför hittar man dem aldrig som rena metaller i naturen, utan bara tillsammans med andra ämnen, till exempel i salt.',
                 'ja': '「alkalimetall（アルカリ{金属|きんぞく}）」は{周期表|しゅうきひょう}のいちばん{左|ひだり}、{第|だい}1{族|ぞく}にあります。ナイフで{切|き}れるほどやわらかく、{水|みず}と{激|はげ}しく{反応|はんのう}します。そのため、{自然界|しぜんかい}では{純粋|じゅんすい}な{金属|きんぞく}としては{見|み}つからず、{塩|しお}のように、ほかの{物質|ぶっしつ}と{一緒|いっしょ}になった{形|かたち}でだけ{見|み}つかります。'})
fix('s.litium.1',
    defSv='En lätt, silvervit metall som man använder i delar som lagrar el, till exempel i mobiler och i bilar som går på el.',
    defJa='{携帯電話|けいたいでんわ}や{電気|でんき}で{走|はし}る{車|くるま}などで、{電気|でんき}をためる{部品|ぶひん}に{使|つか}う、{軽|かる}い{銀白色|ぎんはくしょく}の{金属|きんぞく}。',
    examples=[{'sv': 'Bilar som går på el behöver mycket litium.', 'ja': '{電気|でんき}で{走|はし}る{車|くるま}には、たくさんのリチウムが{必要|ひつよう}です。'},
              {'sv': 'Det mesta litiumet bryts i Australien och Sydamerika.', 'ja': 'リチウムの{大部分|だいぶぶん}は、オーストラリアと{南|みなみ}アメリカで{採掘|さいくつ}されています。'}],
    explanation={'sv': 'Litium är en metall som finns i de flesta mobiler och i bilar som går på el. Där hjälper den till att lagra el som man kan fylla på igen och igen. När fler människor köper bilar som går på el, vill fler köpa litium. Därför letar man efter nya platser där det finns litium i marken.',
                 'ja': '「litium」は、ほとんどの{携帯電話|けいたいでんわ}や{電気|でんき}で{走|はし}る{車|くるま}に{入|はい}っている{金属|きんぞく}です。そこでは、{何度|なんど}でも{補充|ほじゅう}できる{電気|でんき}をためるのに{役立|やくだ}っています。{電気|でんき}で{走|はし}る{車|くるま}を{買|か}う{人|ひと}が{増|ふ}えると、リチウムを{買|か}いたい{人|ひと}も{増|ふ}えます。そのため、{地中|ちちゅう}にリチウムがある{新|あたら}しい{場所|ばしょ}が{探|さが}されています。'})
fix('s.natrium.1',
    examples=[{'sv': 'Läraren lade en liten bit natrium i vattnet.', 'ja': '{先生|せんせい}は{小|ちい}さなナトリウムのかけらを{水|みず}に{入|い}れました。'},
              {'sv': 'Rent natrium måste man skydda från luft och vatten, eftersom det reagerar med dem.', 'ja': '{純粋|じゅんすい}なナトリウムは{空気|くうき}や{水|みず}と{反応|はんのう}するので、それらから{守|まも}らなければなりません。'}],
    explanation={'sv': 'Natrium är en alkalimetall som är så mjuk att man kan skära den med en kniv. Rent natrium reagerar mycket starkt med vatten och kan börja brinna. I naturen finns natrium bara tillsammans med andra ämnen. Vanligt salt består till exempel av natrium och klor.',
                 'ja': '「natrium（ナトリウム）」は、ナイフで{切|き}れるほどやわらかいアルカリ{金属|きんぞく}です。{純粋|じゅんすい}なナトリウムは{水|みず}と{激|はげ}しく{反応|はんのう}し、{燃|も}え{出|だ}すこともあります。{自然界|しぜんかい}では、ほかの{物質|ぶっしつ}と{一緒|いっしょ}になった{形|かたち}でだけ{存在|そんざい}します。たとえば、ふつうの{塩|しお}はナトリウムと{塩素|えんそ}からできています。'})
fix('s.kalium.1', explanation={
    'sv': 'Kalium är ett grundämne som växterna tar upp från jorden. Det hjälper växten att hålla vatten, så att den klarar torka och frost bättre. Kalium finns i aska och i mycket av det som man ger växter för att de ska växa bättre. Människor behöver också kalium, som finns till exempel i bananer och potatis.',
    'ja': '「kalium（カリウム）」は、{植物|しょくぶつ}が{土|つち}から{取|と}り{込|こ}む{元素|げんそ}です。{植物|しょくぶつ}が{水|みず}を{保|たも}つのを{助|たす}け、{乾燥|かんそう}や{霜|しも}に{強|つよ}くします。{灰|はい}や、{植物|しょくぶつ}がよく{育|そだ}つように{与|あた}える{多|おお}くのもの（{肥料|ひりょう}）に{含|ふく}まれています。{人|ひと}もカリウムを{必要|ひつよう}とし、バナナやじゃがいもなどに{入|はい}っています。'})
reading = ('Grundämnenas familjer', [
 'Lars är kemilärare. Han hänger upp periodiska systemet på tavlan. – Kolumnerna kallas grupper, och raderna kallas perioder, säger han. Grundämnen i samma grupp har liknande egenskaper. De är som en familj.',
 'Längst till vänster, i grupp 1, står alkalimetallerna, till exempel litium, natrium och kalium. Lars visar en liten bit natrium bakom ett glas. Den är så mjuk att han kan skära den med en kniv. När han lägger den i vatten, åker den snabbt runt på ytan och det bildas gas. – Alkalimetallerna är mycket reaktiva, säger han.',
 'I grupp 17 står halogenerna. Fluor finns i tandkräm, och klor gör vattnet i simhallen rent. Natrium och klor reagerar med varandra och blir vanligt salt. Längst till höger står gaser som helium. De reagerar nästan aldrig.',
 'I mitten av periodiska systemet står metaller som järn, koppar, silver och guld. – Här hittar ni metallerna från köket, säger Lars. Under varje kemiskt tecken står atommassan. Den är ett medelvärde, och man avrundar den ofta till två decimaler, till exempel 35,45 för klor.',
 'Till sist berättar Lars om en forskare från Ryssland som ordnade grundämnena i en tabell år 1869. Han lämnade tomma platser och sa att man skulle hitta nya grundämnen där. Under de följande åren hittade man flera av dem, och de hade nästan precis de egenskaper som han hade sagt.'],
 [ch('q1', 'detail', 'Vad kallas kolumnerna i periodiska systemet?', ['Grupper', 'Perioder', 'Familjer', 'Tabeller'],
     '– Kolumnerna kallas grupper, och raderna kallas perioder, säger han.', '{縦|たて}の{列|れつ}は「grupper（{族|ぞく}）」と{呼|よ}ばれます。'),
  ch('q2', 'detail', 'Var i periodiska systemet står alkalimetallerna?', ['Längst till vänster, i grupp 1', 'Längst till höger', 'I mitten', 'I grupp 17'],
     'Längst till vänster, i grupp 1, står alkalimetallerna, till exempel litium, natrium och kalium.', 'アルカリ{金属|きんぞく}はいちばん{左|ひだり}の{第|だい}1{族|ぞく}にあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Atommassan 35,453 blir 35,45 om man … den till två decimaler.”', ['avrundar', 'reagerar', 'subtraherar', 'ordnar'],
     'Den är ett medelvärde, och man avrundar den ofta till två decimaler, till exempel 35,45 för klor.', '「avrunda」は、{数|かず}を{近|ちか}くの{切|き}りのいい{数|かず}に{変|か}えることです。'),
  tf('q4', 'detail', 'Helium reagerar lätt med andra ämnen.', False,
     'De reagerar nästan aldrig.', 'ヘリウムのような{周期表|しゅうきひょう}のいちばん{右|みぎ}の{気体|きたい}は、ほとんど{反応|はんのう}しません。'),
  tf('q5', 'inference', 'Forskaren från Ryssland hade rätt om de grundämnen som saknades.', True,
     'Under de följande åren hittade man flera av dem, och de hade nästan precis de egenskaper som han hade sagt.', '{予測|よそく}どおりの{性質|せいしつ}をもつ{元素|げんそ}が{見|み}つかりました。')])
conv = ('Ni pratar om periodiska systemet och om grundämnen i vardagen.',
 ['Minns du periodiska systemet från skolan? Hur såg det ut i ditt klassrum?', 'Vilka grundämnen från periodiska systemet har du hemma?',
  'Varför tror du att det är bra att ordna grundämnena i grupper?', 'Har du sett ett försök i kemi som du fortfarande minns?'])
facts = [
 {'text': 'Periodiska systemet har 18 grupper (kolumner) och 7 perioder (rader). Grundämnen i samma huvudgrupp har lika många valenselektroner och liknande egenskaper.', 'source': 'IUPAC; Nationalencyklopedin, uppslaget ”periodiska systemet”', 'checked': '2026-12-03', 'recheck': 'aldrig'},
 {'text': 'Alkalimetallerna står i grupp 1, halogenerna i grupp 17 och ädelgaserna (bland annat helium) i grupp 18. Alkalimetallerna är mjuka och reagerar kraftigt med vatten.', 'source': 'Nationalencyklopedin, uppslagen ”alkalimetaller” och ”periodiska systemet”', 'checked': '2026-12-03', 'recheck': 'aldrig'},
 {'text': 'Natrium och klor bildar natriumklorid (koksalt). Tandkräm innehåller fluor i form av fluorid. Atommassan för klor är 35,45.', 'source': 'Nationalencyklopedin, uppslagen ”natriumklorid” och ”fluorid”; IUPAC, standardatomvikter', 'checked': '2026-12-12', 'recheck': 'aldrig'},
 {'text': 'Dmitrij Mendelejev publicerade sitt periodiska system 1869, lämnade luckor och förutsade egenskaperna hos bland annat gallium och germanium, som upptäcktes 1875 och 1886.', 'source': 'Nationalencyklopedin, uppslaget ”Mendelejev”', 'checked': '2026-12-03', 'recheck': 'aldrig'},
]
gk(120, 'alkalimetaller-och-halogener', 'Alkalimetaller och halogener', 'アルカリ{金属|きんぞく}とハロゲン',
   'Lär dig hur periodiska systemet är ordnat i grupper och perioder, och vad som är typiskt för alkalimetallerna och halogenerna.',
   '{周期表|しゅうきひょう}が{族|ぞく}と{周期|しゅうき}でどのように{並|なら}んでいるか、そしてアルカリ{金属|きんぞく}とハロゲンの{特徴|とくちょう}を{学|まな}びます。',
   'B2', reading, conv, tags=['kemi', 'grundämnen'], factSources=facts)
