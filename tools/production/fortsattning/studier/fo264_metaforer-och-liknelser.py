import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.djup.2', explanation={'sv': 'En djup bok eller en djup tanke har mycket under ytan, precis som djupt vatten. Man måste läsa eller tänka länge för att förstå allt. Motsatsen är en bok eller en tanke som bara stannar vid ytan.',
 'ja': '{深|ふか}い{本|ほん}や{深|ふか}い{考|かんが}えは、{深|ふか}い{水|みず}のように{表面|ひょうめん}の{下|した}にたくさんのものがあります。すべてを{理解|りかい}するには、{長|なが}く{読|よ}んだり{考|かんが}えたりしなければなりません。{反対|はんたい}は、{表面|ひょうめん}だけにとどまる{本|ほん}や{考|かんが}えです。'})
fix('s.likna.2', explanation={'sv': 'Den som liknar en sak vid en annan säger att de har något gemensamt, för att göra en bild tydlig. Man säger alltid likna vid. Jämföra används när man vill se både likheter och skillnader, men likna vid handlar om att hitta en bild.',
 'ja': 'あるものを{別|べつ}のものに「likna vid」する{人|ひと}は、イメージをはっきりさせるために、{二|ふた}つに{共通点|きょうつうてん}があると{言|い}います。いつも「likna vid」の{形|かたち}で{使|つか}います。「jämföra（{比|くら}べる）」は{似|に}ている{点|てん}と{違|ちが}う{点|てん}の{両方|りょうほう}を{見|み}るときに{使|つか}いますが、「likna vid」はイメージを{見|み}つけることです。'},
 usageNote={'sv': 'Man säger likna något vid något.', 'ja': '「likna något vid något（〜を〜にたとえる）」という{形|かたち}で{使|つか}います。'})
reading = ('Bilder i språket', [
 'När vi talar och skriver använder vi ofta bilder. Vi säger inte bara vad något är, utan också vad det liknar. Alla sådana bilder i en text kallas med ett gemensamt ord för bildspråk. De olika sätten att göra språket mer levande kallas stilfigurer.',
 'Den vanligaste stilfiguren är metaforen. I en metafor säger man direkt att något är något annat: ”Hon är en klippa.” Man menar att hon är stark och att man kan lita på henne. I en liknelse finns i stället ordet som: ”Hon är stark som en häst.” Den som skriver så liknar personen vid ett djur.',
 'Vid besjälning får saker och natur mänskliga egenskaper. Vinden sjunger, huset sover och datorn vill inte starta. Ett väder kan också spegla en känsla. I många romaner regnar det när huvudpersonen är ledsen.',
 'En annan stilfigur är underdriften, där man säger mindre än man menar. När det blåser så att träden faller kan en svensk säga: ”Det blåser lite i dag.” Den som lyssnar förstår att det är mycket mer. Motsatsen är överdrift, som är vanlig i reklam.',
 'Bilder kan bli slitna när de används för mycket. ”Livet är en resa” var en gång en ny metafor, men nu är den sliten. Ett uttryck som alla har hört för många gånger kallas en klyscha. En bra författare letar därför efter nya bilder. Ofta är det just de bilderna som gör en text djup, så att man vill läsa den flera gånger.'],
 [ch('q1', 'usage', 'Vad skiljer en liknelse från en metafor?', ['I en liknelse finns ordet som', 'En metafor är alltid längre', 'En liknelse handlar bara om djur', 'En metafor finns bara i dikter'],
     'I en liknelse finns i stället ordet som: ”Hon är stark som en häst.”', '{直喩|ちょくゆ}には「som（〜のような）」という{言葉|ことば}があります。'),
  ch('q2', 'detail', 'Vilket är ett exempel på besjälning?', ['Vinden sjunger', 'Hon är stark som en häst', 'Det blåser lite i dag', 'Livet är en resa'],
     'Vinden sjunger, huset sover och datorn vill inte starta.', '「{風|かぜ}が{歌|うた}う」は、{自然|しぜん}に{人間|にんげん}のような{性質|せいしつ}を{与|あた}える{擬人法|ぎじんほう}です。'),
  tf('q3', 'inference', 'Om det regnar i en roman när huvudpersonen är ledsen, kan vädret spegla hennes känsla.', True,
     'Ett väder kan också spegla en känsla.', '{天気|てんき}は{感情|かんじょう}を{映|うつ}し{出|だ}すことがあります。{雨|あめ}は{悲|かな}しい{気持|きも}ちを{表|あらわ}します。'),
  ch('q4', 'usage', 'Vilken stilfigur är det att säga ”Det blåser lite i dag” när träden faller?', ['En underdrift', 'En överdrift', 'En besjälning', 'En metafor'],
     'En annan stilfigur är underdriften, där man säger mindre än man menar.', '{実際|じっさい}より{少|すく}なく{言|い}う「underdrift（{控|ひか}えめな{表現|ひょうげん}）」です。'),
  tf('q5', 'detail', 'Enligt texten är ”Livet är en resa” en ny metafor.', False,
     '”Livet är en resa” var en gång en ny metafor, men nu är den sliten.', 'かつては{新|あたら}しいメタファーでしたが、{今|いま}は{使|つか}い{古|ふる}されています。')])
conv = ('Ni pratar om bildspråk på svenska och japanska.',
 ['Vilken metafor eller liknelse på japanska tycker du om? Hur skulle du säga den på svenska?', 'Använder man underdrift i Japan också? Ge ett exempel.',
  'Vilka klyschor hör du ofta i tal eller reklam?', 'Vilken bok har ett bildspråk som du minns?'])
fo(264, 'metaforer-och-liknelser', 'Metaforer och liknelser', 'メタファーと{直喩|ちょくゆ}',
   'Lär dig känna igen och förklara vanliga stilfigurer i en text och säga när en bild i språket har blivit sliten.',
   '{文章|ぶんしょう}の{中|なか}のよくある{修辞技法|しゅうじぎほう}を{見|み}つけて{説明|せつめい}し、{言葉|ことば}のイメージが{使|つか}い{古|ふる}されたときにそれを{指摘|してき}できるようになります。',
   'B2', reading, conv, tags=['studier', 'litteratur', 'stilfigurer'])
