import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.visir.1', explanation={
 'sv': 'Ett visir täcker hela ansiktet, inte bara ögonen. Det används när det kan flyga gnistor, små bitar eller kemikalier, till exempel när man slipar eller klipper gräs med en maskin. Skyddsglasögon skyddar bara ögonen, och ofta har man båda samtidigt. Ordet används också om den rörliga delen på en riddarhjälm.',
 'ja': 'フェイスシールドは、{目|め}だけでなく{顔|かお}{全体|ぜんたい}を{覆|おお}います。{研磨|けんま}するときや{機械|きかい}で{草|くさ}を{刈|か}るときなど、{火花|ひばな}や{小|ちい}さな{破片|はへん}、{化学物質|かがくぶっしつ}が{飛|と}ぶおそれがあるときに{使|つか}います。{保護|ほご}メガネは{目|め}しか{守|まも}らないので、{両方|りょうほう}を{同時|どうじ}に{使|つか}うこともよくあります。{騎士|きし}のかぶとの{動|うご}く{部分|ぶぶん}も「visir」と{言|い}います。'})
fix('s.förbandslåda.1', defSv='En låda med saker som man behöver för att ta hand om ett sår.',
 defJa='けがの{手当|てあ}てに{必要|ひつよう}なものが{入|はい}った{箱|はこ}。')
fix('s.stålverk.1', defSv='En stor fabrik där man gör stål av järn och gammal metall.',
 defJa='{鉄|てつ}や{古|ふる}い{金属|きんぞく}から{鋼|はがね}を{作|つく}る{大|おお}きな{工場|こうじょう}。',
 explanation={'sv': 'På ett stålverk smälter man järn och gammal metall och gör stål i form av plåt, rör och långa bärande delar till hus. Många arbetar i skift dygnet runt, eftersom ugnarna aldrig får kallna. Ett bruk är ett äldre ord för en fabrik på landsbygden.',
  'ja': '{製鉄所|せいてつじょ}では、{鉄|てつ}や{古|ふる}い{金属|きんぞく}を{溶|と}かして、{板|いた}、パイプ、{建物|たてもの}を{支|ささ}える{長|なが}い{部材|ぶざい}などの{形|かたち}の{鋼|はがね}を{作|つく}ります。{炉|ろ}を{冷|ひ}やしてはいけないので、{多|おお}くの{人|ひと}が{交代|こうたい}で{一日中|いちにちじゅう}{働|はたら}いています。「bruk」は、{地方|ちほう}にある{工場|こうじょう}を{指|さ}す{古|ふる}い{言葉|ことば}です。'})
reading = ('Från järn till stål', [
 'Stål är ett av de viktigaste materialen i världen. Det görs av järn, som man legerar med lite kol. Att legera betyder att man smälter en metall och blandar i andra ämnen, så att den får nya egenskaper. Rent järn är ganska mjukt, men stål kan vara både hårt och starkt.',
 'Genom att legera på olika sätt kan man få stål med olika egenskaper. Ett hårt stål är svårt att böja och passar till verktyg som ska skära. Ett segt stål kan böjas och tåla slag utan att gå sönder. Stålet i ett hus eller en bro ska vara segt, så att det böjer sig lite i stället för att gå av.',
 'Stål tillverkas i stålverk. Där smälter man järn och gammal metall, till exempel från gamla bilar, och gör plåt, rör och balkar. Sverige har stålverk bland annat i norr, och flera av dem arbetar nu med att göra stål utan att släppa ut koldioxid.',
 'Ett stålverk är en farlig arbetsplats, och alla måste ha skyddsutrustning. Med en varselväst syns man bra, även när det är mörkt eller mycket rök. Ett visir skyddar hela ansiktet mot gnistor och små bitar som flyger. Där det finns damm eller rök har man andningsskydd, och vid varje svetsplats sitter ett punktutsug som suger bort röken där den bildas.',
 'Om en olycka ändå händer ska man snabbt kunna hjälpa till. Det ska finnas en förbandslåda på en plats som alla känner till. Om någon får något farligt i ögonen ska hon eller han gå direkt till en ögondusch och skölja ögonen länge med vatten.'],
 [ch('q1', 'detail', 'Hur gör man stål av järn?', ['Man legerar järnet med lite kol', 'Man kyler ner järnet', 'Man slipar järnet', 'Man blandar järnet med vatten'],
     'Det görs av järn, som man legerar med lite kol.', '{鋼|はがね}は、{鉄|てつ}に{少|すこ}しの{炭素|たんそ}を{混|ま}ぜて{合金|ごうきん}にしたものです。'),
  tf('q2', 'detail', 'Stålet i en bro ska vara segt.', True,
     'Stålet i ett hus eller en bro ska vara segt, så att det böjer sig lite i stället för att gå av.', '{橋|はし}の{鋼|はがね}は、{折|お}れずに{少|すこ}し{曲|ま}がるように、{粘|ねば}り{強|づよ}くなければなりません。'),
  ch('q3', 'usage', 'Vad har man på sig för att synas bra?', ['En varselväst', 'Ett visir', 'Ett andningsskydd', 'Ett punktutsug'],
     'Med en varselväst syns man bra, även när det är mörkt eller mycket rök.', '{反射|はんしゃ}ベストを{着|き}ると、{暗|くら}いときや{煙|けむり}が{多|おお}いときでもよく{見|み}えます。'),
  tf('q4', 'inference', 'Ett hårt stål passar bra i en bro som ska kunna böja sig lite.', False,
     'Ett hårt stål är svårt att böja och passar till verktyg som ska skära.', '{硬|かた}い{鋼|はがね}は{曲|ま}げにくく、{切|き}る{道具|どうぐ}に{向|む}いています。{橋|はし}には{粘|ねば}り{強|づよ}い{鋼|はがね}が{必要|ひつよう}です。'),
  ch('q5', 'inference', 'Vad ska man göra om man får något farligt i ögonen?', ['Gå till ögonduschen och skölja länge', 'Sätta på sig ett visir', 'Ta på sig andningsskydd', 'Vänta tills det går över'],
     'Om någon får något farligt i ögonen ska hon eller han gå direkt till en ögondusch och skölja ögonen länge med vatten.', '{目|め}に{危険|きけん}なものが{入|はい}ったら、すぐに{洗眼器|せんがんき}で{長|なが}い{間|あいだ}{目|め}を{洗|あら}います。')])
conv = ('Ni pratar om industri och säkerhet på arbetsplatser.',
 ['Finns det stora fabriker där du kommer ifrån? Vad gör de?', 'Vilken skyddsutrustning tror du är viktigast i en fabrik?',
  'Vet du var förbandslådan finns där du arbetar eller studerar?', 'Tror du att man kan göra stål utan utsläpp? Varför?'])
fd(122, 'stal-och-sakerhet-i-industrin', 'Stål och säkerhet i industrin', '{鋼|はがね}と{工場|こうじょう}の{安全|あんぜん}',
   'Lär dig förklara hur stål görs och får olika egenskaper, och hur man skyddar sig och hjälper till vid en olycka i en fabrik.',
   '{鋼|はがね}がどのように{作|つく}られ、さまざまな{性質|せいしつ}をもつようになるかを{説明|せつめい}し、{工場|こうじょう}で{身|み}を{守|まも}る{方法|ほうほう}や{事故|じこ}のときの{手助|てだす}けのしかたを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['material', 'säkerhet'])
