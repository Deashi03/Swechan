import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.rita.2', examples=[
 {'sv': 'Ingenjören ritade maskinen på 1970-talet.', 'ja': 'その{機械|きかい}は1970{年代|ねんだい}にエンジニアが{設計|せっけい}しました。'},
 {'sv': 'Bron är ritad av en känd ingenjör.', 'ja': 'その{橋|はし}は{有名|ゆうめい}なエンジニアが{設計|せっけい}しました。'}])
reading = ('Att läsa en ritning', [
 'Innan en maskin, en bro eller en liten del kan tillverkas måste någon rita den. En ritning är en noggrann bild med mått som visar exakt hur saken ska se ut. Den som tillverkar delen ska inte behöva fråga den som har ritat, eftersom allt står på ritningen. Därför följer alla ritningar samma regler.',
 'Man börjar ofta med att läsa ritningshuvudet, rutan i nedre högra hörnet. Där står vad ritningen visar, vem som har ritat den, när den gjordes och vilken skala den har. Varje del har också en egen beteckning, till exempel A1 eller B2, så att man vet vilken del det gäller.',
 'De flesta ritningar är skalenliga. Det betyder att allt är förminskat eller förstorat lika mycket, så att delarna har rätt storlek i förhållande till varandra. En stor maskin ritas kanske i skala 1:10, där en centimeter på papperet är tio centimeter i verkligheten. En liten skruv kan i stället ritas i naturlig storlek, alltså i skala 1:1.',
 'På ritningen finns det olika sorters linjer. En mittlinje, med långa och korta streck om vartannat, visar mitten av ett hål eller en axel. Från den mäter man ofta avstånd. När delen sedan tillverkas, kan man ta mått från mittlinjen för att se att varje hål hamnar på rätt plats.',
 'I dag ritar man nästan bara på dator, men reglerna är samma som förr. Den gröna omställningen ger ingenjörerna mycket att göra. Nya fabriker för batterier och fossilfritt stål, och nya vindkraftverk, behöver tusentals ritningar innan de kan byggas.'],
 [ch('q1', 'detail', 'Var på ritningen ligger ritningshuvudet?', ['I nedre högra hörnet', 'Högst upp till vänster', 'Mitt på ritningen', 'På baksidan'],
     'Man börjar ofta med att läsa ritningshuvudet, rutan i nedre högra hörnet.', '{表題欄|ひょうだいらん}は{図面|ずめん}の{右下|みぎした}の{角|かど}にあります。'),
  ch('q2', 'usage', 'I vilken skala ritar man något i naturlig storlek?', ['1:1', '1:10', '1:100', '10:1'],
     'En liten skruv kan i stället ritas i naturlig storlek, alltså i skala 1:1.', '{実物大|じつぶつだい}は{縮尺|しゅくしゃく}1:1です。'),
  tf('q3', 'inference', 'I skala 1:10 är en del på ritningen tio gånger mindre än i verkligheten.', True,
     'En stor maskin ritas kanske i skala 1:10, där en centimeter på papperet är tio centimeter i verkligheten.', '1:10の{縮尺|しゅくしゃく}では、{紙|かみ}の{上|うえ}の1センチが{実際|じっさい}の10センチになります。'),
  ch('q4', 'detail', 'Vad visar en mittlinje?', ['Mitten av ett hål eller en axel', 'Vem som har ritat', 'Vilken skala ritningen har', 'Vilket material delen har'],
     'En mittlinje, med långa och korta streck om vartannat, visar mitten av ett hål eller en axel.', '{中心線|ちゅうしんせん}は、{穴|あな}や{軸|じく}の{中心|ちゅうしん}を{示|しめ}します。'),
  tf('q5', 'inference', 'Den som tillverkar en del måste ofta ringa den som har ritat för att få veta måtten.', False,
     'Den som tillverkar delen ska inte behöva fråga den som har ritat, eftersom allt står på ritningen.', '{図面|ずめん}にすべて{書|か}いてあるので、{作|つく}る{人|ひと}は{描|か}いた{人|ひと}に{聞|き}く{必要|ひつよう}がありません。')])
conv = ('Ni pratar om ritningar och om att planera något innan man bygger det.',
 ['Har du någon gång ritat något som du sedan har byggt eller gjort?', 'Brukar du ta mått innan du köper möbler eller gardiner?',
  'Vad tror du är svårast att förstå på en ritning?', 'Vilka jobb tror du att den gröna omställningen kommer att skapa?'])
fd(348, 'ritningssymboler', 'Ritningssymboler', '{図面|ずめん}の{記号|きごう}',
   'Lär dig läsa en teknisk ritning: hitta uppgifterna i ritningshuvudet, förstå skalan och tolka de viktigaste linjerna.',
   '{技術図面|ぎじゅつずめん}を{読|よ}めるようになります。{表題欄|ひょうだいらん}の{情報|じょうほう}を{見|み}つけ、{縮尺|しゅくしゃく}を{理解|りかい}し、{大切|たいせつ}な{線|せん}の{意味|いみ}がわかるようになります。',
   'B2', reading, conv, tags=['ritning', 'teknik'])
