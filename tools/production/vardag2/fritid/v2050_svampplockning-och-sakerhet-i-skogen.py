import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.svampkniv.1', defSv='En liten kniv med en borste i ena änden, som man använder när man plockar svamp och gör den ren.',
    defJa='{片方|かたほう}の{端|はし}にブラシがついた{小|ちい}さなナイフ。きのこを{採|と}って、きれいにするときに{使|つか}う。')
fix('s.rensa.1', examples=[{'sv': 'Erik rensar hålet i golvet i duschen.', 'ja': 'エリックはシャワーの{床|ゆか}の{排水口|はいすいこう}を{掃除|そうじ}します。'}])
fix('s.vid-minsta-tvekan.1', explanation={'sv': 'Vid minsta tvekan betyder att man ska göra något redan om man är bara lite osäker. Uttrycket är vanligt i råd och regler om säkerhet: Vid minsta tvekan, ring 112. Det är lite formellt och används mest när man skriver.',
    'ja': '「vid minsta tvekan」は、{少|すこ}しでも{自信|じしん}がなければすぐに{何|なに}かをするべきだという{意味|いみ}です。{安全|あんぜん}についてのアドバイスや{規則|きそく}でよく{使|つか}われます。{例|れい}：「{少|すこ}しでも{迷|まよ}ったら112に{電話|でんわ}してください」。{少|すこ}しかたい{表現|ひょうげん}で、{主|おも}に{書|か}き{言葉|ことば}で{使|つか}います。'})

reading = ('Råd till nya svampplockare', [
 'Varje höst går tusentals svampplockare ut i skogen. I Sverige får man plocka svamp nästan överallt, även på någon annans mark. Här är några råd för en trygg svamptur.',
 'Ta med en korg, inte en plastpåse. I en plastpåse blir svampen varm och fuktig och kan bli dålig. En svampkniv är också bra. Med den kan du rensa svampen redan i skogen, så att du slipper jord och barr i korgen.',
 'Den viktigaste tumregeln är enkel: plocka bara svampar som du känner igen säkert. Ta med en svampbok, eller gå med en svampkunnig vän. I många städer finns svampkonsulenter som kan titta på det du har plockat.',
 'Vid minsta tvekan ska du låta bli att äta svampen. Ta det säkra före det osäkra och släng svampar som du inte är helt säker på. Lägg dem gärna i en egen påse, så att de inte blandas med de andra.',
 'Det är lätt att gå vilse när man tittar ner på marken hela tiden. Ta med mobiltelefon och kompass, och lär dig orientera dig i skogen. På hösten är det också jaktsäsong. Ha gärna kläder med stark färg, så att jägarna ser dig.',
 ], [
  ch('q1', 'detail', 'Varför ska man inte ha svampen i en plastpåse?', ['Svampen blir varm och fuktig och kan bli dålig', 'Plastpåsen är för liten', 'Det är inte tillåtet', 'Svampen blir för torr'],
     'I en plastpåse blir svampen varm och fuktig och kan bli dålig.', 'ビニール{袋|ぶくろ}に{入|い}れると、きのこが{温|あたた}かく{湿|しめ}って{傷|いた}むことがあります。'),
  ch('q2', 'usage', 'Vad är den viktigaste tumregeln?', ['Plocka bara svampar som du känner igen säkert', 'Plocka så många svampar som möjligt', 'Plocka bara gula svampar', 'Plocka bara på din egen mark'],
     'Den viktigaste tumregeln är enkel: plocka bara svampar som du känner igen säkert.', 'いちばん{大切|たいせつ}な{目安|めやす}は、{確実|かくじつ}にわかるきのこだけを{採|と}ることです。'),
  tf('q3', 'detail', 'I Sverige får man bara plocka svamp på sin egen mark.', False,
     'I Sverige får man plocka svamp nästan överallt, även på någon annans mark.', 'スウェーデンでは、{他人|たにん}の{土地|とち}でもほとんどどこでもきのこを{採|と}ることができます。'),
  ch('q4', 'detail', 'Vad ska man göra med svampar som man inte är säker på?', ['Slänga dem', 'Smaka lite på dem', 'Ge dem till någon annan', 'Koka dem länge'],
     'Ta det säkra före det osäkra och släng svampar som du inte är helt säker på.', '{完全|かんぜん}に{自信|じしん}がないきのこは{捨|す}てましょう。'),
  tf('q5', 'inference', 'Man ska ha kläder med stark färg för att jägarna ska se en.', True,
     'Ha gärna kläder med stark färg, så att jägarna ser dig.', '{狩猟|しゅりょう}の{季節|きせつ}なので、ハンターに{見|み}えるように{目立|めだ}つ{色|いろ}の{服|ふく}を{着|き}ましょう。'),
 ])
conv = ('Ni pratar om att plocka svamp och bär i skogen.',
 ['Har du plockat svamp eller bär? Var och med vem?', 'Plockar man svamp i Japan? Vilka svampar äter man där?', 'Vad gör du för att inte gå vilse i skogen?', 'Vilket råd i texten tycker du är viktigast?'])
v2(50, 'svampplockning-och-sakerhet-i-skogen', 'Svampplockning och säkerhet', 'きのこ{採|と}りと{安全|あんぜん}',
   'Lär dig förstå och ge råd om hur man plockar svamp säkert i en svensk skog, och vad man gör om man är osäker.',
   'スウェーデンの{森|もり}で{安全|あんぜん}にきのこを{採|と}る{方法|ほうほう}や、{自信|じしん}がないときにどうするかについてのアドバイスを{理解|りかい}し、{伝|つた}えられるようになります。',
   'B2', reading, conv, tags=['fritid', 'natur', 'svamp'])
