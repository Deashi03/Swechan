import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.självförverkligande.1', explanation={
 'sv': 'Förr bestämde ofta familjen, kyrkan och samhället hur man skulle leva. I dag vill många själva välja sitt arbete, sin tro och sin familj. Självförverkligande blir då ett mål i livet. Vissa forskare menar att det är en del av en modern syn på livet, där individen står i centrum.',
 'ja': '{昔|むかし}は、{家族|かぞく}や{教会|きょうかい}、{社会|しゃかい}がどう{生|い}きるかを{決|き}めることがよくありました。{今|いま}では、{仕事|しごと}や{信仰|しんこう}、{家族|かぞく}を{自分|じぶん}で{選|えら}びたいと{思|おも}う{人|ひと}がたくさんいます。そうなると、{自己実現|じこじつげん}が{人生|じんせい}の{目標|もくひょう}になります。これを、{個人|こじん}を{中心|ちゅうしん}に{置|お}く{現代|げんだい}の{人生観|じんせいかん}の{一部|いちぶ}と{考|かんが}える{研究者|けんきゅうしゃ}もいます。'})
fix('s.impuls.1', explanation={
 'sv': 'En impuls är en plötslig lust eller vilja att göra något direkt, till exempel köpa något, äta godis eller säga något. Man kan följa sin impuls eller låta bli. Att köpa något på impuls betyder att man inte hade planerat det. Ordet används också om signaler som går genom kroppen till hjärnan.',
 'ja': '「impuls」は、{何|なに}かを{買|か}う、お{菓子|かし}を{食|た}べる、{何|なに}かを{言|い}うなど、すぐに{何|なに}かをしたくなる{急|きゅう}な{気持|きも}ちです。{衝動|しょうどう}に{従|したが}うことも、やめることもできます。「köpa något på impuls（{衝動買|しょうどうが}いする）」は、{計画|けいかく}していなかったという{意味|いみ}です。{体|からだ}の{中|なか}を{通|とお}って{脳|のう}へ{伝|つた}わる{信号|しんごう}を{指|さ}すこともあります。'})
fix('s.överväga.1', usageNote={
 'sv': 'Överväga handlar om ett visst val: ska jag göra det eller inte? Eftertanke betyder att man tänker lugnt och noga, ofta länge och tyst.',
 'ja': 'överväga は「するかしないか」というある{選択|せんたく}についての{言葉|ことば}です。eftertanke は、{落|お}ち{着|つ}いてよく{考|かんが}えることで、{長|なが}く{静|しず}かに{考|かんが}えることも{多|おお}いです。'},
 synonyms=[{'senseId': 's.eftertänksam.1', 'relation': 'related', 'noteSv': 'Överväga handlar om ett visst val. Den som är eftertänksam tänker ofta länge och tyst, men inte alltid om ett val.', 'noteJa': '「överväga」はある{選択|せんたく}について{考|かんが}えることです。「eftertänksam」な{人|ひと}はよく{長|なが}く{静|しず}かに{考|かんが}えますが、{選択|せんたく}についてとは{限|かぎ}りません。'}])
fix('s.självinsikt.1', usageNote={
 'sv': 'Med nya ögon betyder att man ser något på ett nytt sätt, ofta för en stund. Att tänka om betyder att man ändrar sin bild av vad som är viktigt. Självinsikt är den kunskap om sig själv som man får.',
 'ja': '「med nya ögon」は、たいていその{時|とき}だけ、{何|なに}かを{新|あたら}しい{見方|みかた}で{見|み}ることです。「tänka om」は、{何|なに}が{大切|たいせつ}かについての{考|かんが}えを{改|あらた}めることです。「självinsikt」は、そうして{得|え}る{自分|じぶん}についての{理解|りかい}です。'},
 synonyms=[{'senseId': 's.omvärdera.1', 'relation': 'related', 'noteSv': 'Omvärdera betyder att man tänker om och får en ny bild av vad som är viktigt. Självinsikt är den kunskap om sig själv som man får.', 'noteJa': '「omvärdera」は、{何|なに}が{大切|たいせつ}かを{考|かんが}え{直|なお}すことです。「självinsikt」は、{自分|じぶん}についての{理解|りかい}です。'}])
reading = ('Väljer vi själva?', [
 'Vem bestämmer över ditt liv: du själv eller gruppen du tillhör? Individualism är idén att den enskilda människan och hennes frihet är viktigast. Kollektivism betyder i stället att gruppen, till exempel familjen, kommer först. Man säger ibland att individualismen är stark i Sverige och kollektivismen i Japan, men forskare påpekar att verkligheten inte är så enkel. I båda länderna finns det människor som tänker på båda sätten.',
 'I moderna samhällen har självförverkligande blivit ett viktigt mål. Många vill själva välja utbildning, arbete och livsstil. Men är våra val egentligen fria? Den frågan har filosofer diskuterat i flera tusen år.',
 'Ibland handlar vi på impuls. Vi köper något eller säger något utan att tänka efter. Andra gånger överväger vi noga olika möjligheter innan vi bestämmer oss. Många menar att det är just förmågan att stanna upp och tänka som gör oss fria.',
 'Andra filosofer har en annan syn. Om allt som händer har en orsak, är kanske också våra val oundvikliga. Våra gener, vår uppväxt och vår miljö blir då den verkliga drivkraften bakom det vi gör, även när vi känner oss fria.',
 'Kanske finns svaret i hur vi berättar om oss själva. När vi ser tillbaka på vårt liv skapar vi en livshistoria, där händelserna hänger ihop och får en mening. En sådan berättelse kan ge självinsikt: vi förstår bättre varför vi valde som vi gjorde, och hur vi vill välja i framtiden.',
 ], [
  ch('q1', 'detail', 'Vad betyder kollektivism enligt texten?', ['Att gruppen kommer först', 'Att den enskilda människan är viktigast', 'Att alla val är fria', 'Att man handlar på impuls'],
     'Kollektivism betyder i stället att gruppen, till exempel familjen, kommer först.', '{集団主義|しゅうだんしゅぎ}とは、{家族|かぞく}などの{集団|しゅうだん}を{第一|だいいち}に{考|かんが}えることです。'),
  tf('q2', 'inference', 'Enligt texten finns kollektivism bara i Japan.', False,
     'I båda länderna finns det människor som tänker på båda sätten.', 'どちらの{国|くに}にも、{両方|りょうほう}の{考|かんが}え{方|かた}をする{人|ひと}がいます。'),
  ch('q3', 'usage', 'Vilket ord passar? Innan hon bytte jobb … hon noga för- och nackdelarna.', ['övervägde', 'såg tillbaka på', 'följde', 'skapade'],
     'Andra gånger överväger vi noga olika möjligheter innan vi bestämmer oss.', '{別|べつ}のときには、{決|き}める{前|まえ}にさまざまな{可能性|かのうせい}をよく{検討|けんとう}します。'),
  tf('q4', 'detail', 'Vissa filosofer menar att våra val kan vara oundvikliga.', True,
     'Om allt som händer har en orsak, är kanske också våra val oundvikliga.', 'すべての{出来事|できごと}に{原因|げんいん}があるなら、{私|わたし}たちの{選択|せんたく}も{避|さ}けられないものなのかもしれません。'),
  ch('q5', 'inference', 'Vad kan vi få av att berätta vår livshistoria?', ['Självinsikt', 'Fler impulser', 'Mer kollektivism', 'Nya gener'],
     'En sådan berättelse kan ge självinsikt: vi förstår bättre varför vi valde som vi gjorde, och hur vi vill välja i framtiden.', 'そのような{物語|ものがたり}は、{自己理解|じこりかい}につながります。なぜそう{選|えら}んだのか、これからどう{選|えら}びたいのかがよりよくわかるのです。'),
 ])
conv = ('Ni pratar om fri vilja och om hur man gör stora val i livet.',
 ['Tycker du att du är mest individualist eller kollektivist? Varför?', 'När handlade du senast på impuls? Hur gick det?',
  'Vad är din största drivkraft i livet just nu?', 'När du ser tillbaka på ditt liv, vilket val har betytt mest?'])
fd(80, 'jaget-gruppen-och-den-fria-viljan', 'Jaget, gruppen och den fria viljan', '{自分|じぶん}、{集団|しゅうだん}、そして{自由意志|じゆういし}',
   'Lär dig diskutera om våra val är fria, hur individ och grupp väger mot varandra och hur berättelsen om vårt eget liv kan hjälpa oss att förstå oss själva.',
   '{私|わたし}たちの{選択|せんたく}は{自由|じゆう}なのか、{個人|こじん}と{集団|しゅうだん}のどちらを{重|おも}く{見|み}るのか、そして{自分|じぶん}の{人生|じんせい}の{物語|ものがたり}がどのように{自分|じぶん}を{理解|りかい}する{助|たす}けになるのかについて{議論|ぎろん}できるようになります。',
   'B2', reading, conv, tags=['historia', 'filosofi', 'fri vilja'])
