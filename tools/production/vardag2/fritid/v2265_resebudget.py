import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.buffert.1', explanation={
    'sv': 'En buffert är pengar som man har kvar för säkerhets skull. Man har en buffert i budgeten för att inte få problem om något blir dyrare än man trodde.',
    'ja': '「buffert」は、{念|ねん}のためにとっておくお{金|かね}です。{思|おも}ったより{高|たか}くなったときに{困|こま}らないように、{予算|よさん}に{予備|よび}を{入|い}れておきます。'})
fix('s.reseskydd.1', explanation={
    'sv': 'Många i Sverige har ett reseskydd i sin hemförsäkring utan att tänka på det. Det betalar till exempel akut vård och hemtransport om man blir sjuk på resan. Skyddet gäller normalt bara en viss tid, ofta 45 dagar; reser man längre behöver man köpa en egen försäkring för resan. Skillnaden är att reseskyddet oftast är en del av hemförsäkringen, medan en försäkring bara för resan köps för sig.',
    'ja': 'スウェーデンでは、{多|おお}くの{人|ひと}が{特|とく}に{意識|いしき}せずに{家財保険|かざいほけん}の{中|なか}に{旅行|りょこう}{補償|ほしょう}を{持|も}っています。{旅行中|りょこうちゅう}に{病気|びょうき}になったとき、{緊急|きんきゅう}の{治療|ちりょう}や{帰国|きこく}の{費用|ひよう}などを{払|はら}ってくれます。ただし{有効|ゆうこう}なのはふつう{一定|いってい}の{期間|きかん}だけで、45{日|にち}のことが{多|おお}く、それより{長|なが}く{旅行|りょこう}するなら、{旅行|りょこう}だけの{保険|ほけん}を{買|か}う{必要|ひつよう}があります。{違|ちが}いは、「reseskydd」はたいてい{家財保険|かざいほけん}の{一部|いちぶ}で、{旅行|りょこう}だけの{保険|ほけん}は{別|べつ}に{買|か}うという{点|てん}です。'})

reading = ('Vad får resan kosta?', [
 'Sara och Kenji vill resa med tåg genom Europa i två veckor i sommar. Innan de bokar något gör de en resebudget. – Utan en budget är det lätt att använda för mycket pengar, säger Sara. De skriver upp alla stora kostnader: biljetter, hotell, mat och försäkring.',
 '– Vi måste räkna med att allt är dyrare i juli, säger Kenji. Det är högsäsong, och då kostar både tåg och hotell mer. Under lågsäsong hade resan varit billigare, men de kan bara ta semester på sommaren.',
 'Sara jämför prisnivån i länderna som de ska besöka. I vissa länder är maten billig, i andra är den dyr. De bestämmer en dagsbudget på 700 kronor per person för mat, lokala resor och museer. De letar också efter prisvärda hotell nära stationerna.',
 'Sara kollar också försäkringen. Båda har hemförsäkring, och i den finns ett reseskydd. I deras försäkring gäller det de första 45 dagarna av en resa, så de är försäkrade under hela resan. – Täcker det om man blir sjuk? frågar Kenji. – Ja, det täcker vården och resan hem, svarar Sara.',
 'Till sist sparar de en buffert på 3 000 kronor. Den är till extrakostnader, till exempel en taxi om tåget är försenat eller dricks på en restaurang. – Om vi håller budgeten kan vi använda bufferten till något roligt sista dagen, säger Kenji. – Och om vi spräcker budgeten får vi äta smörgåsar i en vecka, skrattar Sara.',
 ], [
  ch('q1', 'inference', 'Varför blir resan dyrare i juli?', ['Det är högsäsong', 'Tågen går mer sällan', 'Kenji vill bo på dyra hotell', 'Biljetterna säljs bara på stationen'],
     'Det är högsäsong, och då kostar både tåg och hotell mer.', '7{月|がつ}はハイシーズンで、{列車|れっしゃ}もホテルも{高|たか}くなるからです。'),
  ch('q2', 'detail', 'Vad ska dagsbudgeten räcka till?', ['Mat, lokala resor och museer', 'Tågbiljetter och hotell', 'Försäkringen', 'Presenter till familjen'],
     'De bestämmer en dagsbudget på 700 kronor per person för mat, lokala resor och museer.', '{食事|しょくじ}、{現地|げんち}での{移動|いどう}、{博物館|はくぶつかん}のための{予算|よさん}です。'),
  ch('q3', 'usage', 'Vad ska bufferten användas till?', ['Extrakostnader som de inte har planerat', 'Tågbiljetterna', 'Hotellet den första natten', 'Att växla pengar'],
     'Den är till extrakostnader, till exempel en taxi om tåget är försenat eller dricks på en restaurang.', '{予定外|よていがい}の{追加|ついか}の{費用|ひよう}のためのお{金|かね}です。'),
  tf('q4', 'detail', 'Om Kenji blir sjuk på resan måste han själv betala för vården.', False,
     '– Ja, det täcker vården och resan hem, svarar Sara.', '{家財保険|かざいほけん}の{旅行|りょこう}{補償|ほしょう}が、{治療|ちりょう}と{帰|かえ}りの{旅費|りょひ}を{払|はら}ってくれます。'),
  tf('q5', 'inference', 'Om de håller budgeten blir det pengar över till något roligt.', True,
     '– Om vi håller budgeten kan vi använda bufferten till något roligt sista dagen, säger Kenji.', '{予算|よさん}{内|ない}に{収|おさ}まれば、{最終日|さいしゅうび}に{予備|よび}のお{金|かね}を{楽|たの}しいことに{使|つか}えます。'),
 ])
conv = ('Ni planerar en resa tillsammans och gör en resebudget.',
 ['Vilka kostnader måste man räkna med på en resa?', 'Reser du hellre under högsäsong eller lågsäsong? Varför?', 'Hur stor dagsbudget behöver du på en semester?', 'Vad gör du om du spräcker budgeten?'])
v2(265, 'resebudget-och-reseskydd', 'Resebudget', '{旅行|りょこう}の{予算|よさん}',
   'Lär dig planera vad en resa får kosta, förklara varför priserna skiljer sig mellan säsonger och kontrollera vad försäkringen betalar.',
   '{旅行|りょこう}にいくら{使|つか}えるかを{計画|けいかく}し、{季節|きせつ}によって{値段|ねだん}がちがう{理由|りゆう}を{説明|せつめい}し、{保険|ほけん}が{何|なに}を{払|はら}ってくれるかを{確|たし}かめられるようになります。',
   'B1', reading, conv, tags=['resor', 'planering', 'ekonomi'])
