import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.konventionell.1', usageNote={'sv': 'En norm är idén om hur man ska vara. Jantelagen är en norm i Norden. Konventionell beskriver den som följer normerna och gör som de flesta.', 'ja': '「norm」はどうあるべきかという{考|かんが}えです。「jantelagen」は{北欧|ほくおう}の{規範|きはん}です。「konventionell」は、{規範|きはん}に{従|したが}い、ほとんどの{人|ひと}と{同|おな}じようにする{人|ひと}を{表|あらわ}します。'}, synonyms=[{'senseId': 's.oskriven-regel.1', 'relation': 'near'}])
fix('s.tabu.1', defSv='Som man inte får prata om eller göra, fast det inte står i någon lag.', defJa='{法律|ほうりつ}に{書|か}かれているわけではないが、{話|はな}したりしたりしてはいけない。')
reading = ('Normer i två länder', [
 'Varje samhälle har normer. Det är regler om hur man ska vara som inte står i någon lag, och ingen behöver förklara dem. Yuki märkte det när hon kom till Sverige för att studera ett år.',
 'Under tonåren i Japan kände hon starka förväntningar från sin omgivning. Hon ville leva upp till dem, och hon ville anpassa sig. I skolan var det viktigt att smälta in och inte sticka ut.',
 'I Sverige var det annorlunda, men inte helt. Här kan man klä sig som man vill och avvika lite från de andra. Men man ska inte säga att man är bäst, och det är nästan tabu att prata om hur hög lön man har. Det kallas jantelagen. Folk kan tycka att den som bryter mot den är mallig.',
 'På lektionerna pratade klassen om ideal och stereotyper. Läraren ville att eleverna skulle vara normkritiska. De diskuterade till exempel varför många tycker att kvinnor och män ska göra olika saker.',
 'Yuki tycker inte att alla normer är dåliga. Utan normer skulle det vara svårt att leva tillsammans. Men hon vill inte välja ett konventionellt liv bara på grund av grupptryck.'],
 [ch('q1', 'detail', 'Vad är normer enligt texten?', ['Regler om hur man ska vara som inte står i någon lag', 'Lagar som politikerna skriver', 'Regler i en idrottsklubb', 'Läxor i skolan'],
     'Det är regler om hur man ska vara som inte står i någon lag, och ingen behöver förklara dem.', '{規範|きはん}とは、{法律|ほうりつ}には{書|か}かれていない、どうあるべきかについてのルールです。'),
 tf('q2', 'detail', 'I Yukis skola i Japan var det viktigt att sticka ut.', False,
     'I skolan var det viktigt att smälta in och inte sticka ut.', '{日本|にほん}の{学校|がっこう}では、{目立|めだ}たずに{周|まわ}りに{溶|と}け{込|こ}むことが{大切|たいせつ}でした。'),
 ch('q3', 'detail', 'Vad är nästan tabu i Sverige enligt texten?', ['Att prata om hur hög lön man har', 'Att klä sig som man vill', 'Att studera utomlands', 'Att prata om normer'],
     'Men man ska inte säga att man är bäst, och det är nästan tabu att prata om hur hög lön man har.', 'スウェーデンでは、{自分|じぶん}の{給料|きゅうりょう}がどれくらい{高|たか}いかを{話|はな}すのはほとんどタブーです。'),
 ch('q4', 'usage', 'Vad betyder det att eleverna ska vara normkritiska?', ['De ska fråga om normerna är bra och rättvisa', 'De ska följa alla normer', 'De ska skriva nya lagar', 'De ska klä sig likadant'],
     'Läraren ville att eleverna skulle vara normkritiska.', '「normkritisk」は、{規範|きはん}がみんなにとってよいか、{公平|こうへい}かを{問|と}うことです。'),
 ch('q5', 'inference', 'Vad tycker Yuki om normer?', ['Vissa behövs, men man ska inte följa dem bara för att andra gör det', 'Alla normer är dåliga', 'Man måste alltid följa normerna', 'Normer finns bara i Japan'],
     'Men hon vill inte välja ett konventionellt liv bara på grund av grupptryck.', '{規範|きはん}は{必要|ひつよう}だけれど、{同調圧力|どうちょうあつりょく}だけで{生|い}き{方|かた}を{決|き}めたくないと{考|かんが}えています。')])
conv = ('Ni pratar om normer och förväntningar i olika länder.',
 ['Vilka oskrivna regler finns i ditt land?', 'Vad är tabu att prata om där du kommer från?', 'När är det bra att anpassa sig, och när är det bra att avvika?', 'Vilka förväntningar har din omgivning på dig?'])
v3(59, 'normer-och-forvantningar', 'Normer och förväntningar', '{規範|きはん}と{期待|きたい}',
   'Lär dig prata om oskrivna regler och förväntningar i ett samhälle, och om att anpassa sig eller gå sin egen väg.',
   '{社会|しゃかい}の{暗黙|あんもく}のきまりや{周|まわ}りからの{期待|きたい}、そしてそれに{合|あ}わせることや{自分|じぶん}らしくふるまうことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['identitet', 'normer', 'samhälle'])
