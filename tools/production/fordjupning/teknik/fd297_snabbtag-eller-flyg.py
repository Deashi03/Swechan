import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bullerskydd.1', explanation={'sv': 'Bullerskydd kan vara en hög vägg av trä, betong eller glas, eller en lång och låg kulle av jord. Det stoppar ljudet från tåg och bilar, så att det blir tystare för dem som bor nära. Ordet används ofta i diskussioner om nya vägar och järnvägar.',
 'ja': '「bullerskydd」は、{木|き}やコンクリート、ガラスでできた{高|たか}い{壁|かべ}のこともあれば、{土|つち}を{盛|も}った{長|なが}くて{低|ひく}い{丘|おか}のこともあります。{列車|れっしゃ}や{車|くるま}の{音|おと}をさえぎって、{近|ちか}くに{住|す}む{人|ひと}のために{静|しず}かにします。{新|あたら}しい{道路|どうろ}や{鉄道|てつどう}についての{議論|ぎろん}でよく{使|つか}われます。'})
fix('s.höghastighetsbana.1', explanation={'sv': 'En höghastighetsbana går så rakt som möjligt, har inga plankorsningar och har ofta långa tunnlar och broar. Ordet betyder själva järnvägen, inte de snabba tågen som kör på den. I svenska nyheter talar man också om nya stambanor.',
 'ja': '{高速新線|こうそくしんせん}は、できるだけまっすぐに{造|つく}られ、{踏切|ふみきり}がなく、{長|なが}いトンネルや{橋|はし}が{多|おお}くあります。この{言葉|ことば}は{鉄道|てつどう}そのものを{指|さ}し、その{上|うえ}を{走|はし}る{速|はや}い{列車|れっしゃ}のことではありません。スウェーデンのニュースでは「nya stambanor（{新|あたら}しい{幹線|かんせん}）」という{言|い}い{方|かた}もします。'})
fix('s.nos.2', examples=[
 {'sv': 'Det snabba tåget har en lång och spetsig nos.', 'ja': 'その{高速列車|こうそくれっしゃ}は、{長|なが}くとがった{先頭部|せんとうぶ}をしています。'},
 {'sv': 'Flygplanets nos pekar uppåt när det lyfter.', 'ja': '{飛行機|ひこうき}が{離陸|りりく}するとき、{機首|きしゅ}は{上|うえ}を{向|む}きます。'}],
 explanation={'sv': 'Nosen på ett snabbt tåg är lång och spetsig, för att luften lätt ska komma förbi och för att det ska låta mindre i tunnlar. Ordet kommer från djurens nos, men på tåg och flygplan betyder det delen längst fram.',
 'ja': '{速|はや}い{列車|れっしゃ}の「nos」は、{空気|くうき}がうまく{流|なが}れるように、またトンネルでの{音|おと}を{小|ちい}さくするために、{長|なが}くとがっています。もともとは{動物|どうぶつ}の{鼻先|はなさき}を{意味|いみ}する{言葉|ことば}ですが、{列車|れっしゃ}や{飛行機|ひこうき}では{一番|いちばん}{前|まえ}の{部分|ぶぶん}を{指|さ}します。'})
fix('s.aerodynamisk.1', examples=[
 {'sv': 'Snabba tåg har en aerodynamisk form.', 'ja': '{高速列車|こうそくれっしゃ}は{空気抵抗|くうきていこう}の{少|すく}ない{形|かたち}をしています。'},
 {'sv': 'Cyklisten har en aerodynamisk hjälm.', 'ja': 'その{自転車選手|じてんしゃせんしゅ}は、{空気抵抗|くうきていこう}の{少|すく}ないヘルメットをかぶっています。'}])
fix('s.bullerskydd.1', defSv='En vägg eller en låg kulle av jord längs en väg eller en järnväg som skyddar husen i närheten mot buller.',
 defJa='{近|ちか}くの{家|いえ}を{騒音|そうおん}から{守|まも}るために、{道路|どうろ}や{線路|せんろ}に{沿|そ}って{造|つく}られた{壁|かべ}や{土|つち}の{低|ひく}い{丘|おか}。')
reading = ('Snabbt tåg eller flygplan?', [
 'Japan öppnade världens första höghastighetsbana mellan Tokyo och Osaka redan 1964. I dag kör de snabbaste tågen där i nästan 300 kilometer i timmen. Många resenärer väljer tåget i stället för flyget, trots att flygplanet har en betydligt högre topphastighet.',
 'Ett snabbt tåg och ett flygplan har mycket gemensamt. Båda har en aerodynamisk form med en lång, spetsig nos, så att luften lätt kommer förbi. Flygplanet har en lång flygkropp där passagerarna sitter, och vingarna håller det uppe i luften. Tåget behöver inga vingar, men det måste vara lika slätt för att inte dra onödigt mycket energi.',
 'Nosen fyller också en annan funktion. När ett tåg kör in i en tunnel i hög hastighet bildas en tryckvåg, och vid tunnelns andra ände kan det höras en hög knall. En lång nos gör att trycket byggs upp långsammare. Längs banan bygger man dessutom bullerskydd där människor bor nära spåret.',
 'På vintern har både tåg och flyg samma problem: is. Ett flygplan kan inte lyfta med is på vingarna, så det får avisning med varm vätska innan det startar. Tåg kör ibland in i en varm hall så att isen under vagnarna smälter.',
 'Vad är då den verkliga tidsvinsten? Flyget är snabbare i luften, men man måste åka ut till flygplatsen och vara där i god tid. Tåget går från centrum till centrum. På resor upp till ungefär tre timmar med tåg är det därför ofta tåget som vinner.'],
 [ch('q1', 'detail', 'När öppnade Japan sin första höghastighetsbana?', ['1964', '1946', '1994', '2004'],
     'Japan öppnade världens första höghastighetsbana mellan Tokyo och Osaka redan 1964.', '{日本|にほん}は1964{年|ねん}に、{東京|とうきょう}と{大阪|おおさか}の{間|あいだ}に{世界初|せかいはつ}の{高速鉄道|こうそくてつどう}を{開業|かいぎょう}しました。'),
  tf('q2', 'detail', 'Ett flygplan kan lyfta även om det har is på vingarna.', False,
     'Ett flygplan kan inte lyfta med is på vingarna, så det får avisning med varm vätska innan det startar.', '{飛行機|ひこうき}は{翼|つばさ}に{氷|こおり}がついたままでは{離陸|りりく}できないので、{出発前|しゅっぱつまえ}に{温|あたた}かい{液体|えきたい}で{除氷|じょひょう}します。'),
  ch('q3', 'usage', 'Vad kallas delen av flygplanet där passagerarna sitter?', ['Flygkroppen', 'Nosen', 'Vingen', 'Bullerskyddet'],
     'Flygplanet har en lång flygkropp där passagerarna sitter, och vingarna håller det uppe i luften.', '{飛行機|ひこうき}には{乗客|じょうきゃく}が{座|すわ}る{長|なが}い{胴体|どうたい}があり、{翼|つばさ}が{飛行機|ひこうき}を{空|そら}に{浮|う}かせています。'),
  ch('q4', 'inference', 'Varför har snabba tåg en lång nos?', ['Den minskar luftmotståndet och dämpar tryckvågen i tunnlar', 'Den gör tåget tyngre', 'Den behövs för avisning', 'Passagerarna sitter i den'],
     'En lång nos gör att trycket byggs upp långsammare.', '{長|なが}い{先頭部|せんとうぶ}によって、{圧力|あつりょく}がゆっくり{高|たか}まります。'),
  tf('q5', 'inference', 'Enligt texten är tidsvinsten med flyg mindre än man tror på korta resor.', True,
     'Flyget är snabbare i luften, men man måste åka ut till flygplatsen och vara där i god tid.', '{飛行機|ひこうき}は{空|そら}の{上|うえ}では{速|はや}いですが、{空港|くうこう}まで{行|い}って、{早|はや}めに{着|つ}いていなければなりません。')])
conv = ('Ni ska resa till en stad som ligger tre timmar bort med tåg och planerar resan.',
 ['Tar du hellre tåget eller flyget på en sådan resa? Varför?', 'Har du åkt med ett mycket snabbt tåg någon gång?',
  'Tycker du att Sverige borde bygga nya banor för snabba tåg?', 'Hur viktig är tidsvinsten för dig när du väljer hur du ska resa?'])
fd(297, 'snabbtag-eller-flyg', 'Snabbtåg eller flyg?', '{高速列車|こうそくれっしゃ}か{飛行機|ひこうき}か',
   'Lär dig jämföra snabba tåg och flygplan: form, fart, ljud och vinter, och vilket som sparar mest tid.',
   '{高速列車|こうそくれっしゃ}と{飛行機|ひこうき}を、{形|かたち}、{速|はや}さ、{音|おと}、{冬|ふゆ}の{対策|たいさく}、そしてどちらが{時間|じかん}を{節約|せつやく}できるかという{点|てん}で{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['teknik', 'transport'],
   factSources=[('Japans första höghastighetsbana, Tokaido Shinkansen mellan Tokyo och Osaka, öppnade 1964.', 'JR Central', 'aldrig')])
