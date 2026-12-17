import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.besöksregel.1', explanation={
    'sv': 'Besöksregler säger vad man får och inte får göra på en plats. I ett stort naturområde kan de till exempel säga att man inte får göra upp eld.',
    'ja': '「besöksregler」は、その{場所|ばしょ}で{何|なに}をしてよくて{何|なに}をしてはいけないかを{決|き}めた{規則|きそく}です。{広|ひろ}い{自然|しぜん}の{地域|ちいき}では、たとえば{火|ひ}をたいてはいけない、などと{決|き}められていることがあります。'})
fix('s.naturvägledare.1', defSv='En person som har som arbete att visa naturen för besökare och berätta om den, till exempel i en park eller ett skyddat naturområde.',
    defJa='{訪問者|ほうもんしゃ}に{自然|しぜん}を{案内|あんない}して、それについて{説明|せつめい}する{仕事|しごと}をしている{人|ひと}。たとえば{公園|こうえん}や{保護|ほご}された{自然|しぜん}の{地域|ちいき}で{働|はたら}く。')
reading = ('Var ska vi bo i fjällen?', [
 'Kenji och Sara ska åka till fjällen en vecka i juli. De vill vandra och se djurlivet där. Nu letar de efter boende på nätet.',
 'Det finns tre förslag. Ett hotell i byn har rum med eget badrum och frukost. Det är bekvämt, men det är dyrt. Ett vandrarhem har sängar i sovsal och några dubbelrum med delat badrum i korridoren. Det är mycket billigare.',
 'Det tredje förslaget är en liten stuga med självhushåll. Där finns ett kök, så de kan laga sin egen mat. Värden bor i huset bredvid. Men det tillkommer en städavgift om de inte städar själva.',
 'I annonsen står det också om besöksreglerna i området: man får inte göra upp eld överallt, och hundar ska vara kopplade. På dagarna går en naturvägledare med grupper och berättar om fåglar och växter. – Det vill jag vara med på, säger Sara.',
 '– Jag vill inte sova i en sovsal med tio personer, säger Kenji. – Och hotellet är för dyrt, säger Sara. Till sist väljer de stugan. Där kan de laga mat, vila och gå ut tidigt på morgonen.'],
 [ch('q1', 'detail', 'Vad finns på hotellet?', ['Rum med eget badrum och frukost', 'Bara sängar i sovsal', 'Ett eget kök i varje rum', 'Ett delat badrum i korridoren'],
     'Ett hotell i byn har rum med eget badrum och frukost.', '{村|むら}のホテルには、{専用|せんよう}のバスルームと{朝食|ちょうしょく}の{付|つ}いた{部屋|へや}があります。'),
  tf('q2', 'detail', 'I stugan kan Kenji och Sara laga sin egen mat.', True,
     'Där finns ett kök, så de kan laga sin egen mat.', 'コテージにはキッチンがあるので、{自分|じぶん}たちで{料理|りょうり}ができます。'),
  ch('q3', 'usage', 'När måste de betala städavgiften?', ['Om de inte städar själva', 'Om de kommer sent på kvällen', 'Om de äter frukost', 'Om de har en hund med sig'],
     'Men det tillkommer en städavgift om de inte städar själva.', '{自分|じぶん}たちで{掃除|そうじ}しない{場合|ばあい}は、{清掃料|せいそうりょう}がかかります。'),
  tf('q4', 'inference', 'Kenji vill gärna sova i en sovsal.', False,
     'Jag vill inte sova i en sovsal med tio personer, säger Kenji.', 'ケンジは、10{人|にん}と{一緒|いっしょ}の{相部屋|あいべや}では{寝|ね}たくないと{言|い}っています。'),
  ch('q5', 'detail', 'Vad gör naturvägledaren?', ['Går med grupper och berättar om fåglar och växter', 'Städar stugorna', 'Säljer mat i byn', 'Bokar rum på hotellet'],
     'På dagarna går en naturvägledare med grupper och berättar om fåglar och växter.', '{昼間|ひるま}は、{自然|しぜん}ガイドがグループを{案内|あんない}して、{鳥|とり}や{植物|しょくぶつ}について{話|はな}します。')])
conv = ('Ni ska resa tillsammans och väljer boende.',
 ['Vilket boende väljer du helst på en resa: hotell, vandrarhem eller stuga? Varför?', 'Skulle du kunna sova i en sovsal? Varför eller varför inte?',
  'Vad är viktigast för dig när du bokar boende?', 'Hur bor man ofta på resor i Japan, till exempel på ett ryokan?'])
v3(197, 'jamfora-boenden', 'Jämföra boenden', '{宿|やど}を{比|くら}べる',
   'Lär dig jämföra olika sorters boende på en resa, förstå vad som ingår och vilka regler som gäller, och förklara vad du väljer och varför.',
   '{旅行|りょこう}でいろいろな{宿|やど}を{比|くら}べ、{何|なに}が{含|ふく}まれているか、どんなルールがあるかを{理解|りかい}し、どれを{選|えら}ぶか、その{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'resor', 'boende'])
