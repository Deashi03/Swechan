import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.dragprov.1', explanation={'sv': 'Vid ett dragprov sätter man fast provbiten i båda ändarna i en maskin som långsamt drar isär den. Först blir biten lite längre, sedan blir den smalare på mitten, och till sist går den av. Datorn ritar en kurva över kraften. Det finns också böjprov och tryckprov, där man i stället böjer eller trycker ihop biten.',
 'ja': '{引張試験|ひっぱりしけん}では、{試験片|しけんへん}の{両端|りょうはし}を{機械|きかい}に{固定|こてい}し、ゆっくり{引|ひ}き{離|はな}します。まず{少|すこ}し{伸|の}び、{次|つぎ}に{真|ま}ん{中|なか}が{細|ほそ}くなり、{最後|さいご}に{切|き}れます。コンピューターが{力|ちから}の{曲線|きょくせん}を{描|えが}きます。{曲|ま}げたり{押|お}しつぶしたりする「böjprov（{曲|ま}げ{試験|しけん}）」や「tryckprov（{圧縮試験|あっしゅくしけん}）」もあります。'})
fix('s.gjutning.1', explanation={'sv': 'Vid gjutning får man en färdig form direkt, utan att skära eller slå i metallen. Så tillverkar man till exempel stekpannor, delar till bilar och statyer. Gjutning är substantivet till verbet gjuta, och man talar också om gjutning av betong. Vid gjutning är metallen flytande, medan den är fast men varm när man formar den med en hammare.',
 'ja': '{鋳造|ちゅうぞう}では、{金属|きんぞく}を{削|けず}ったりたたいたりせずに、{一度|いちど}で{完成|かんせい}した{形|かたち}ができます。フライパン、{車|くるま}の{部品|ぶひん}、{像|ぞう}などがこの{方法|ほうほう}で{作|つく}られます。「gjutning」は{動詞|どうし}「gjuta」の{名詞|めいし}で、コンクリートを{流|なが}し{込|こ}むときにも{使|つか}います。{鋳造|ちゅうぞう}では{金属|きんぞく}は{液体|えきたい}ですが、ハンマーで{形|かたち}を{変|か}えるときは{固体|こたい}のまま{熱|あつ}くします。'})
fix('s.gjuteri.1', explanation={'sv': 'Ett gjuteri är en industri där man smälter metall, till exempel järn, och häller den i en form av sand. När metallen har stelnat tar man bort formen, och kvar finns ett föremål med samma form. Gjuterier gjorde allt från grytor och kaminer till klockor för kyrkor och delar till ångmaskiner. Det var varmt, smutsigt och farligt att arbeta där.',
 'ja': '「gjuteri」は、{鉄|てつ}などの{金属|きんぞく}を{溶|と}かして、{砂|すな}で{作|つく}った{型|かた}に{流|なが}し{込|こ}む{工場|こうじょう}です。{金属|きんぞく}が{固|かた}まったら{型|かた}を{取|と}り{除|のぞ}き、{同|おな}じ{形|かたち}の{物|もの}ができあがります。{鍋|なべ}やストーブから{教会|きょうかい}の{鐘|かね}、{蒸気機関|じょうききかん}の{部品|ぶひん}まで、あらゆるものが{作|つく}られました。{中|なか}は{暑|あつ}く、{汚|よご}れていて、{危険|きけん}な{職場|しょくば}でした。'})
reading = ('Från flytande metall till säker produkt', [
 'Gjutning är ett av de äldsta sätten att tillverka saker av metall. Principen är enkel: man smälter metallen, häller den i en form och låter den stelna. När formen tas bort har föremålet fått formens utseende.',
 'I ett gjuteri börjar arbetet vid smältugnen. Där värms metall, ofta skrot och gamla delar, tills den smälter. Mindre mängder smälts i en degel, ett kärl som tål mycket hög värme. När metallen är flytande flyter en grå massa upp till ytan. Den kallas slagg och består av sand och andra rester. Slaggen tas bort innan man häller metallen i formen.',
 'En gjuten del måste vara säker. Därför testar man materialet. Det vanligaste testet är ett dragprov. En maskin drar långsamt i en provbit från båda hållen. Först blir biten lite längre, sedan blir den smalare på mitten, och till slut går den av. Datorn mäter hur mycket kraft biten tål innan brottet kommer.',
 'Man kan också testa hur mycket man kan deformera ett material innan det går sönder. Ett material som först ändrar form och sedan går av ger en varning. Ett material som plötsligt går av utan att ändra form är farligare, eftersom man inte ser i förväg att något är fel.',
 'Testerna görs ofta på ett certifierat laboratorium, som har fått ett intyg på att det arbetar efter fasta regler. På så sätt kan en kund lita på att en del till en bro eller ett flygplan verkligen håller det som står i papperen.'],
 [ch('q1', 'detail', 'Vad är slagg?', ['En grå massa som flyter upp när metall smälter', 'Ett kärl som tål hög värme', 'En maskin som drar i provbitar', 'En form av sand'],
     'När metallen är flytande flyter en grå massa upp till ytan.', '{金属|きんぞく}が{液体|えきたい}になると、{灰色|はいいろ}のかたまりが{表面|ひょうめん}に{浮|う}かんできます。'),
  tf('q2', 'detail', 'Vid ett dragprov blir provbiten först kortare.', False,
     'Först blir biten lite längre, sedan blir den smalare på mitten, och till slut går den av.', 'まず{試験片|しけんへん}は{少|すこ}し{伸|の}び、{次|つぎ}に{真|ま}ん{中|なか}が{細|ほそ}くなり、{最後|さいご}に{切|き}れます。'),
  ch('q3', 'usage', 'Vad använder man för att smälta mindre mängder metall?', ['En degel', 'En provbit', 'Ett dragprov', 'Slagg'],
     'Mindre mängder smälts i en degel, ett kärl som tål mycket hög värme.', '{少|すく}ない{量|りょう}の{金属|きんぞく}は、とても{高|たか}い{熱|ねつ}に{耐|た}えられる{容器|ようき}であるるつぼで{溶|と}かします。'),
  ch('q4', 'inference', 'Varför är det bättre om ett material ändrar form före brottet?', ['Man ser i förväg att något är fel', 'Det tål aldrig någon kraft', 'Det behöver inga tester', 'Det smälter lättare'],
     'Ett material som först ändrar form och sedan går av ger en varning.', 'まず{形|かたち}が{変|か}わってから{折|お}れる{材料|ざいりょう}は、{前|まえ}もって{危険|きけん}を{知|し}らせてくれます。'),
  tf('q5', 'inference', 'Ett certifierat laboratorium gör att kunden kan lita mer på resultaten.', True,
     'På så sätt kan en kund lita på att en del till en bro eller ett flygplan verkligen håller det som står i papperen.', 'そうすれば{客|きゃく}は、{橋|はし}や{飛行機|ひこうき}の{部品|ぶひん}が{書類|しょるい}に{書|か}かれているとおり{本当|ほんとう}にもつと{信頼|しんらい}できます。')])
conv = ('Ni pratar om hur saker tillverkas och testas.',
 ['Har du sett något som är gjutet? Vad var det?', 'Skulle du vilja arbeta i ett gjuteri? Varför eller varför inte?',
  'Vilka produkter tycker du måste testas extra noga?', 'Litar du mer på en produkt om den är certifierad?'])
fd(250, 'gjuta-och-testa-metall', 'Gjuta och testa metall', '{金属|きんぞく}の{鋳造|ちゅうぞう}と{試験|しけん}',
   'Lär dig förklara hur man gjuter metall och hur man testar att materialet är starkt nog.',
   '{金属|きんぞく}をどう{鋳造|ちゅうぞう}するか、そして{材料|ざいりょう}が{十分|じゅうぶん}{強|つよ}いことをどう{確|たし}かめるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'material'])
