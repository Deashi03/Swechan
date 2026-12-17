import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.smärtstillande.1', explanation={'sv': 'Smärtstillande betyder att något stillar, alltså lugnar, smärtan. Vanliga smärtstillande läkemedel kan man köpa utan recept, och de hjälper mot huvudvärk, feber och värk. Starkare smärtstillande medel får man bara på recept, eftersom de kan vara farliga om man tar för mycket.', 'ja': '「smärtstillande」は、{痛|いた}みを{静|しず}める、つまり{和|やわ}らげるという{意味|いみ}です。ふつうの{鎮痛剤|ちんつうざい}は{処方箋|しょほうせん}なしで{買|か}え、{頭痛|ずつう}・{熱|ねつ}・{痛|いた}みに{効|き}きます。{強|つよ}い{鎮痛剤|ちんつうざい}は{飲|の}みすぎると{危険|きけん}なので、{処方箋|しょほうせん}がないともらえません。'})
fix('s.dosett.1', explanation={'sv': 'En dosett är en plastask med små lock, ett för varje dag i veckan och ofta för morgon, lunch, kväll och natt. Man fyller den en gång i veckan, och sedan är det lätt att se om man har tagit sina tabletter. Den är vanlig hos äldre som tar många läkemedel. Man kan också få medicinen färdig i små påsar.', 'ja': '「dosett」は、{曜日|ようび}ごとに、さらに{朝|あさ}・{昼|ひる}・{夜|よる}・{寝|ね}る{前|まえ}ごとに{小|ちい}さなふたがついたプラスチックの{箱|はこ}です。{週|しゅう}に1{回|かい}{薬|くすり}を{入|い}れておけば、{飲|の}んだかどうかがすぐわかります。たくさんの{薬|くすり}を{飲|の}む{高齢者|こうれいしゃ}によく{使|つか}われます。{薬|くすり}を{小|ちい}さな{袋|ふくろ}に{分|わ}けてもらうこともできます。'})
fix('s.lyssna-på-hjärtat.1', defSv='Höra hur hjärtat slår, som en läkare gör när hon undersöker någon.', defJa='{医者|いしゃ}が{診察|しんさつ}するときのように、{心臓|しんぞう}の{鼓動|こどう}を{聞|き}く。')
reading = ('Familjens medicinskåp', [
 'Mei och mamma städar familjens medicinskåp. Det finns många olika läkemedel där: kapslar, brustabletter, sugtabletter mot halsont och tuggtabletter för lillebror.',
 '– Varför finns det så många sorter? frågar Mei. – En kapsel ska man svälja hel, och andra sorter kan man lösa upp i vatten eller tugga, säger mamma.',
 'De hittar en burk med värktabletter. De är smärtstillande och hjälper mot huvudvärk. Det finns också en mixtur, hostmedicin för barn som man dricker med en sked. Lillebror fick den förra veckan, när läkaren hade lyssnat på hjärtat och sagt att allt var bra.',
 'Pappas tablett mot högt blodtryck har en skåra i mitten. – Den är delbar, säger mamma, men läs alltid bipacksedeln först. Där står det om man får dela den.',
 'Mormor har en dosett med fack för varje dag. Hon fyller den på söndagarna, så att hon inte glömmer något.',
 'Till sist kontrollerar de utgångsdatumet på allt. Gammal medicin lägger de i en påse, för den ska man lämna in och inte slänga. Skåpet hänger högt upp, så att lillebror inte kan nå medicinen.'],
 [ch('q1', 'detail', 'Vad gör Mei och mamma?', ['De städar medicinskåpet', 'De köper medicin', 'De går till läkaren', 'De lagar mat'],
     'Mei och mamma städar familjens medicinskåp.', 'メイとお{母|かあ}さんは{家族|かぞく}の{薬|くすり}{棚|だな}を{片付|かたづ}けています。'),
 ch('q2', 'usage', 'Vad är en mixtur?', ['Medicin som man dricker', 'En tablett som man suger på', 'En kapsel', 'En kräm'],
     'Det finns också en mixtur, hostmedicin för barn som man dricker med en sked.', '「mixtur」はスプーンで{飲|の}む{水薬|みずぐすり}です。ここでは{子|こ}ども{用|よう}のせき{止|ど}めです。'),
 tf('q3', 'detail', 'Man får alltid dela en tablett med skåra.', False,
     'Där står det om man får dela den.', '{割|わ}ってよいかどうかは{添付文書|てんぷぶんしょ}に{書|か}いてあるので、まず{読|よ}む{必要|ひつよう}があります。'),
 ch('q4', 'detail', 'Varför har mormor en dosett?', ['För att inte glömma sina tabletter', 'För att den är fin', 'För att läkaren sa det', 'För att lillebror ska leka'],
     'Hon fyller den på söndagarna, så att hon inte glömmer något.', '{日曜日|にちようび}に{薬|くすり}を{入|い}れておけば、{飲|の}み{忘|わす}れないからです。'),
 tf('q5', 'inference', 'Lillebror kan inte nå medicinskåpet.', True,
     'Skåpet hänger högt upp, så att lillebror inte kan nå medicinen.', '{棚|たな}は{高|たか}い{所|ところ}にあるので、{弟|おとうと}は{薬|くすり}に{手|て}が{届|とど}きません。')])
conv = ('Ni pratar om olika sorters medicin.',
 ['Har ni ett medicinskåp hemma?', 'Har du svårt att svälja tabletter?', 'Läser du bipacksedeln?', 'Vad gör man med gammal medicin i Japan?'])
v3(63, 'tabletter-och-kapslar', 'Tabletter och kapslar', '{錠剤|じょうざい}とカプセル',
   'Lär dig förstå hur olika läkemedel ska tas, läsa det viktigaste i bipacksedeln och förvara medicin säkert hemma.',
   'いろいろな{薬|くすり}の{飲|の}み{方|かた}を{理解|りかい}し、{添付文書|てんぷぶんしょ}の{大切|たいせつ}な{部分|ぶぶん}を{読|よ}み、{家|いえ}で{薬|くすり}を{安全|あんぜん}に{保管|ほかん}できるようになります。',
   'B2', reading, conv, tags=['hälsa', 'läkemedel'])
