import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kollision.1', explanation={
 'sv': 'En kollision är när två saker kolliderar med varandra. Man talar om kollisioner mellan bilar, båtar eller plattor i jordskorpan. Ordet är lite formellt; i vardagen säger man oftare krock.',
 'ja': '「kollision」は、{二|ふた}つのものがぶつかること、つまり「{衝突|しょうとつ}」です。{車|くるま}や{船|ふね}、{地殻|ちかく}のプレートどうしの{衝突|しょうとつ}について{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、ふだんは「krock」とよく{言|い}います。'})
reading = ('Jorden i rymden', [
 'För 66 miljoner år sedan slog en asteroid ner på jorden. Kollisionen ledde till ett massutdöende, och tre av fyra arter dog ut, bland dem dinosaurierna. Kan det hända igen? Forskarna håller koll på alla stora jordnära asteroider, alltså sådana som kommer nära jorden på sin väg runt solen. Just nu känner man inte till någon stor asteroid som är på kollisionskurs med jorden.',
 'Jorden rör sig också på andra sätt som påverkar vårt liv varje dag. Den snurrar runt sin egen axel en gång per dygn. Den halva som är vänd mot solen kallas dagsida, och där är det dag. Den andra halvan är nattsidan. När det är mitt i natten i Sverige, ligger Japan på dagsidan.',
 'När en plats på jorden snurrar från nattsidan mot dagsidan, blir det först gryning. Himlen blir ljus, fast solen ännu inte har kommit upp. Sedan kommer solen upp, och vi får dagsljus.',
 'Jordens axel lutar, och därför har vi årstider. På sommaren lutar norra halvan av jorden mot solen. Då står solen högt på himlen. Man säger att solhöjden är hög. Ljuset faller rakt ner, och marken blir varm. På vintern är solhöjden låg, och ljuset faller snett.',
 'Årstiderna påverkar också dagslängden, alltså tiden från att solen går upp till att den går ner. Ju längre norrut man bor, desto större är skillnaden. I Stockholm är dagslängden ungefär 18 timmar i juni men bara sex timmar i december. I Tokyo är skillnaden mycket mindre.'],
 [ch('q1', 'detail', 'Vad betyder det att en asteroid är jordnära?', ['Den kommer nära jorden på sin väg runt solen', 'Den har slagit ner på jorden', 'Den är gjord av jord', 'Den är på kollisionskurs med jorden'],
     'Forskarna håller koll på alla stora jordnära asteroider, alltså sådana som kommer nära jorden på sin väg runt solen.', '「jordnära」な{小惑星|しょうわくせい}とは、{太陽|たいよう}のまわりを{回|まわ}る{途中|とちゅう}で{地球|ちきゅう}に{近|ちか}づくものです。'),
  tf('q2', 'detail', 'Forskarna känner till en stor asteroid som kommer att krocka med jorden.', False,
     'Just nu känner man inte till någon stor asteroid som är på kollisionskurs med jorden.', '{今|いま}のところ、{地球|ちきゅう}との{衝突|しょうとつ}コースにある{大|おお}きな{小惑星|しょうわくせい}は{知|し}られていません。'),
  ch('q3', 'inference', 'Var ligger Japan när det är mitt i natten i Sverige?', ['På jordens dagsida', 'På jordens nattsida', 'Mellan dagsidan och nattsidan', 'Det beror på årstiden'],
     'När det är mitt i natten i Sverige, ligger Japan på dagsidan.', 'スウェーデンが{真夜中|まよなか}のとき、{日本|にっぽん}は{地球|ちきゅう}の{昼|ひる}の{側|がわ}にあります。'),
  ch('q4', 'usage', 'Vad är gryning?', ['När himlen blir ljus innan solen har kommit upp', 'När solen står som högst', 'När solen går ner', 'Mitt i natten'],
     'Himlen blir ljus, fast solen ännu inte har kommit upp.', '{夜明|よあ}けは、{太陽|たいよう}が{昇|のぼ}る{前|まえ}に{空|そら}が{明|あか}るくなる{時間|じかん}です。'),
  tf('q5', 'detail', 'I Stockholm är dagslängden mycket längre i juni än i december.', True,
     'I Stockholm är dagslängden ungefär 18 timmar i juni men bara sex timmar i december.', 'ストックホルムの{昼|ひる}の{長|なが}さは、6{月|がつ}は{約|やく}18{時間|じかん}、12{月|がつ}はたった6{時間|じかん}です。')])
conv = ('Ni pratar om dag och natt, årstider och om jordens plats i rymden.',
 ['Hur påverkas du av att dagslängden ändras under året?', 'Hur gör du när du ringer hem till Japan, när det är natt på ena sidan av jorden?',
  'Har du varit uppe i gryningen någon gång för att se solen komma upp?', 'Tycker du att forskarna ska lägga mycket pengar på att hålla koll på asteroider?'])
fd(277, 'asteroider-dygn-och-dagsljus', 'Asteroider, dygn och dagsljus', '{小惑星|しょうわくせい}、{一日|いちにち}、{昼|ひる}の{光|ひかり}',
   'Lär dig förklara varför forskare håller koll på asteroider och hur jordens rörelser ger dag och natt, årstider och olika långa dagar.',
   '{研究者|けんきゅうしゃ}がなぜ{小惑星|しょうわくせい}を{見張|みは}っているのか、そして{地球|ちきゅう}の{動|うご}きによって{昼|ひる}と{夜|よる}、{季節|きせつ}、{昼|ひる}の{長|なが}さの{違|ちが}いがどう{生|う}まれるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'geografi'])
