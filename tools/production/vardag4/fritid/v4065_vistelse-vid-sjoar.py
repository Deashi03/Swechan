import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.metspö.1',
    defSv='Ett enkelt spö med en tunn tråd, en krok och en liten sak som flyter på vattnet, som man metar med.',
    defJa='{細|ほそ}い{糸|いと}、{針|はり}、{水|みず}に{浮|う}く{小|ちい}さなもの（{浮|う}き）がついた、{浮|う}き{釣|づ}りに{使|つか}う{簡単|かんたん}な{釣|つ}り{竿|ざお}。')
reading = ('En vecka vid sjön', [
 'I juli hyr Aiko och Erik en stuga vid en sjö i Småland. Stugan har sjöutsikt från både köket och altanen, och nere vid stranden finns en egen badbrygga.',
 'Varje morgon går Erik ner till bryggan för att ta ett dopp. Klockan sex är sjön spegelblank, och det är helt tyst. Senare på dagen kommer barnen ner. Leo plaskar i det grunda vattnet vid stranden, och Mia simmar ut till en ö med vass och näckrosor.',
 'Till stugan hör också en roddbåt. En eftermiddag ror familjen ut på sjön. Leo vill ro själv, men han tappar en åra i vattnet. Erik får tag i den igen, och alla skrattar.',
 'Leo vill gärna fiska. I affären vid vägen köper Erik fiskekort för en vecka. – I de flesta sjöar måste man ha fiskekort, säger kvinnan i kassan. Barnen tar sina metspön och metar från bryggan. De tittar noga på tråden i vattnet. Plötsligt drar det i Leos spö. – Jag har fått napp! ropar han. Det är en liten abborre. Erik vill skicka en bild till mormor, men vid sjön finns det nästan ingen mobiltäckning. Han får gå upp till vägen.',
 'På kvällarna kommer myggorna. Aiko har med sig myggmedel, men de sticker ändå Mia flera gånger. Den sista kvällen bastar Aiko och Erik i den lilla bastun vid stranden. Efteråt springer de ner för att ta ett dopp i den svala sjön och tittar på solnedgången.'],
 [ch('q1', 'detail', 'Vad gör Erik varje morgon?', ['Han tar ett dopp från bryggan', 'Han ror ut på sjön', 'Han metar med barnen', 'Han köper fiskekort'],
     'Varje morgon går Erik ner till bryggan för att ta ett dopp.', '{毎朝|まいあさ}、{桟橋|さんばし}からひと{泳|およ}ぎします。'),
  ch('q2', 'detail', 'Vad händer när Leo vill ro själv?', ['Han tappar en åra', 'Han faller i vattnet', 'Han ror till ön', 'Han får napp'],
     'Leo vill ro själv, men han tappar en åra i vattnet.', 'オールを{水|みず}に{落|お}としてしまいます。'),
  ch('q3', 'usage', 'Hur vet Leo att han har fått napp?', ['Det drar i spöet', 'Han ser fisken på bryggan', 'Mia säger det', 'Spöet går sönder'],
     'Plötsligt drar det i Leos spö.', '{急|きゅう}に{竿|さお}が{引|ひ}っ{張|ぱ}られるからです。'),
  tf('q4', 'detail', 'Erik måste köpa fiskekort för att barnen ska få meta i sjön.', True,
     'I de flesta sjöar måste man ha fiskekort, säger kvinnan i kassan.', 'ほとんどの{湖|みずうみ}では{遊漁券|ゆうぎょけん}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Myggmedlet hjälper Mia helt.', False,
     'Aiko har med sig myggmedel, men de sticker ändå Mia flera gånger.', '{虫|むし}よけがあっても、ミアは{何度|なんど}も{刺|さ}されます。')])
conv = ('Ni pratar om att vara vid en sjö på sommaren.',
 ['Vad gör du helst vid en sjö: badar, ror, fiskar eller bara tittar på utsikten?', 'Har du badat från en badbrygga i Sverige? Hur kallt var vattnet?', 'Har du fått napp någon gång? Vad fick du?', 'Hur gör du för att myggorna inte ska sticka dig?'])
v4(65, 'vistelse-vid-sjoar', 'Vistelse vid sjöar', '{湖畔|こはん}で{過|す}ごす',
   'Hur man berättar om dagar vid en svensk sjö: att bada och leka i vattnet, att ro och fiska, vad man behöver för att få fiska och hur man klarar sig när myggorna kommer.',
   'スウェーデンの{湖|みずうみ}のほとりで{過|す}ごす{日々|ひび}について{話|はな}せるようになります。{泳|およ}いだり{水|みず}で{遊|あそ}んだりすること、ボートをこいだり{釣|つ}りをしたりすること、{釣|つ}りをするのに{何|なに}が{必要|ひつよう}か、そして{蚊|か}が{出|で}てきたときの{対処|たいしょ}のしかたを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'friluftsliv', 'sjö'],
   factSources=[('I de flesta sjöar behövs fiskekort; i havet längs kusten och i Vänern, Vättern, Mälaren, Hjälmaren och Storsjön är fisket med handredskap fritt.', 'Länsstyrelsen: Fiske (lansstyrelsen.se)', 'årligen')])
