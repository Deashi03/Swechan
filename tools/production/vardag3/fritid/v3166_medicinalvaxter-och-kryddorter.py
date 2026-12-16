import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.medicinalväxt.1', defSv='En växt som man använder som medicin, till exempel i te eller i en kräm.',
    defJa='お{茶|ちゃ}やクリームなどにして、{薬|くすり}として{使|つか}う{植物|しょくぶつ}。',
    explanation={'sv': 'En medicinalväxt är en växt som människor har använt för att bli friska eller må bättre, ofta i hundratals år. Man kan göra te, kräm eller droppar av den. Många moderna mediciner kommer från början från medicinalväxter, men alla växter är inte ofarliga.',
     'ja': '{薬用植物|やくようしょくぶつ}とは、{人々|ひとびと}が{病気|びょうき}を{治|なお}したり{体調|たいちょう}をよくしたりするために、たいてい{何百年|なんびゃくねん}も{前|まえ}から{使|つか}ってきた{植物|しょくぶつ}です。お{茶|ちゃ}やクリーム、{滴剤|てきざい}にして{使|つか}います。{現代|げんだい}の{薬|くすり}の{多|おお}くも、もとは{薬用植物|やくようしょくぶつ}から{来|き}ていますが、すべての{植物|しょくぶつ}が{安全|あんぜん}なわけではありません。'})
fix('s.rosmarin.1', defSv='En ört med smala, hårda, gröna blad som luktar starkt. Man har den ofta i maten till kött och potatis.')
fix('s.ringblomma.1', defSv='En blomma med starkt orange eller gula blad. Man gör en kräm för huden av den.',
    defJa='{鮮|あざ}やかなオレンジや{黄色|きいろ}の{花|はな}びらをもつ{花|はな}。{肌|はだ}のためのクリームの{材料|ざいりょう}になる。')
fix('s.johannesört.1', explanation={'sv': 'Johannesört är en vanlig växt i Sverige. Den har använts länge mot oro och nedstämdhet, och i dag finns den som naturläkemedel. Men den kan göra att vissa andra mediciner fungerar sämre. Därför ska man alltid fråga en läkare innan man tar den.',
    'ja': 'セイヨウオトギリソウはスウェーデンによく{見|み}られる{植物|しょくぶつ}です。{昔|むかし}から{不安|ふあん}や{気分|きぶん}の{落|お}ち{込|こ}みに{使|つか}われ、{今|いま}では{自然|しぜん}{由来|ゆらい}の{医薬品|いやくひん}として{売|う}られています。しかし、ほかの{薬|くすり}の{中|なか}には{効|き}きにくくなるものがあります。そのため、{飲|の}む{前|まえ}にかならず{医者|いしゃ}に{相談|そうだん}するべきです。'})

reading = ('Mormors örtagård', [
 'Saki hälsar på sin svenska vän Albins mormor på landet. Mormor har en liten örtagård bakom huset, ungefär som de som munkarna hade i klostren på medeltiden. Där växer både kryddor till maten och medicinalväxter.',
 'Först visar mormor örterna till maten: timjan, rosmarin, oregano och salvia. – Rosmarin passar till potatis, och oregano ska man ha på pizza, säger hon. Vid staketet växer mynta och pepparmynta. Saki smakar på ett blad, och det känns kallt i munnen.',
 'Sedan kommer de till blommorna. Där växer kamomill, lavendel och orange ringblommor. – Av ringblommorna gör jag en kräm till torr hud, berättar mormor. Av kamomill och pepparmynta gör hon te. Te av kamomill dricker hon på kvällen, och pepparmynta lindrar när man har ont i magen.',
 'Mormor vet också mycket om hur man gjorde förr när någon var sjuk. När Albin var liten och hade ont i halsen fick han te med salvia och honung. Men mormor är försiktig. – Allt som är naturligt är inte ofarligt, säger hon och pekar på några gula blommor vid vägen. Det är johannesört.',
 '– Johannesört finns som naturläkemedel, men den kan göra att andra mediciner fungerar sämre. Fråga alltid läkaren först, säger mormor. På kvällen dricker de te av örter i köket, och Saki får en burk med kräm och en påse torkad timjan med sig hem.',
 ], [
 ch('q1', 'detail', 'Vad växer i mormors örtagård?', ['Kryddor till maten och medicinalväxter', 'Bara blommor till vasen', 'Äpplen och päron', 'Potatis och morötter'],
    'Där växer både kryddor till maten och medicinalväxter.', '{料理|りょうり}に{使|つか}うハーブと{薬用植物|やくようしょくぶつ}が{育|そだ}っています。'),
 ch('q2', 'detail', 'Vad gör mormor av ringblommorna?', ['En kräm till torr hud', 'Te mot ont i magen', 'Krydda till pizza', 'En blombukett'],
    '– Av ringblommorna gör jag en kräm till torr hud, berättar mormor.', '{乾燥肌|かんそうはだ}のためのクリームを{作|つく}ります。'),
 ch('q3', 'usage', 'Vad menar mormor med att allt som är naturligt inte är ofarligt?', ['Även växter kan vara farliga eller påverka kroppen', 'Alla växter är giftiga', 'Man ska aldrig dricka te av örter', 'Naturen är farlig att gå i'],
    '– Allt som är naturligt är inte ofarligt, säger hon …', '{植物|しょくぶつ}も{危険|きけん}だったり、{体|からだ}に{影響|えいきょう}したりすることがあるという{意味|いみ}です。'),
 tf('q4', 'detail', 'Johannesört kan göra att andra mediciner fungerar sämre.', True,
    '… men den kan göra att andra mediciner fungerar sämre.', 'ほかの{薬|くすり}が{効|き}きにくくなることがあります。'),
 tf('q5', 'inference', 'Mormor tycker att man kan ta johannesört utan att fråga någon.', False,
    'Fråga alltid läkaren först, säger mormor.', 'まず{医者|いしゃ}に{相談|そうだん}するように{言|い}っています。'),
 ])
conv = ('Ni pratar om kryddörter, örtte och huskurer.',
 ['Vilka kryddörter använder du när du lagar mat?', 'Brukar du dricka örtte? Vilket tycker du bäst om?', 'Finns det någon huskur i din familj? Tror du att den hjälper?', 'Vilka medicinalväxter använder man i Japan?'])
v3(166, 'medicinalvaxter-och-kryddorter', 'Medicinalväxter och kryddörter', '{薬用植物|やくようしょくぶつ}とハーブ',
   'Lär dig namnen på vanliga kryddörter och medicinalväxter, hur man använder dem och varför man ska vara försiktig med naturläkemedel.',
   'よく{使|つか}われるハーブと{薬用植物|やくようしょくぶつ}の{名前|なまえ}と{使|つか}い{方|かた}、そして{自然|しぜん}{由来|ゆらい}の{医薬品|いやくひん}に{気|き}をつけるべき{理由|りゆう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'växter', 'örter', 'hälsa'])
