import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att använda resurserna flera gånger', [
 'Många svenskar fiskar på sin fritid, med spö från en brygga eller från en båt. Fritidsfiske är ett sätt att vara ute i naturen, men det finns regler även här. För flera arter finns ett minimimått. En fisk som är kortare än det måttet ska man släppa tillbaka i vattnet, så att den hinner växa och lägga ägg. Under fredningstiden, när fisken leker, får man inte fiska vissa arter alls på vissa platser.',
 'En stor del av den fisk vi äter kommer i dag inte från havet utan från en fiskodling. Laxen i affären har ofta vuxit upp i stora nät i havet utanför Norge. Fiskodling minskar trycket på vild fisk, men fisken behöver foder, och den kan sprida sjukdomar till vild fisk.',
 'Fodret är ett exempel på hur man kan tänka i cirkulär ekonomi. Det är ett system där man använder material så länge som möjligt i stället för att slänga dem. När man gör filéer i en fiskfabrik blir huvuden och skelett över. En sådan restprodukt kan bli foder eller olja i stället för sopor.',
 'Samma tanke finns i vardagen. På ett klädbyte tar man med kläder som man inte använder och går hem med andra. Den som tycker om att sy kan uppcykla, till exempel sy en väska av gamla jeans. I en delningsekonomi delar människor på bilar, verktyg eller bostäder i stället för att alla köper egna.',
 'Målet är att samhället ska bli mer resurseffektivt: att vi får samma nytta med mindre material och energi. Det handlar inte bara om att återvinna, utan först och främst om att använda saker länge.'],
 [ch('q1', 'detail', 'Vad ska man göra med en fisk som är kortare än minimimåttet?', ['Släppa tillbaka den i vattnet', 'Ta med den hem', 'Sälja den', 'Ge den till en fiskodling'],
     'En fisk som är kortare än det måttet ska man släppa tillbaka i vattnet, så att den hinner växa och lägga ägg.', 'その{長|なが}さより{短|みじか}い{魚|さかな}は、{成長|せいちょう}して{卵|たまご}を{産|う}めるように、{水|みず}に{戻|もど}さなければなりません。'),
  tf('q2', 'detail', 'Fiskodling kan sprida sjukdomar till vild fisk.', True,
     'Fiskodling minskar trycket på vild fisk, men fisken behöver foder, och den kan sprida sjukdomar till vild fisk.', '{養殖|ようしょく}は{天然|てんねん}の{魚|さかな}への{負担|ふたん}を{減|へ}らしますが、{病気|びょうき}を{天然|てんねん}の{魚|さかな}に{広|ひろ}げることもあります。'),
  ch('q3', 'usage', 'Vilket är ett exempel på att uppcykla?', ['Att sy en väska av gamla jeans', 'Att köpa en ny väska', 'Att slänga gamla jeans', 'Att låna en bil'],
     'Den som tycker om att sy kan uppcykla, till exempel sy en väska av gamla jeans.', '{古|ふる}いジーンズからバッグを{縫|ぬ}うのが、アップサイクルの{例|れい}です。'),
  ch('q4', 'usage', 'Vad blir över när man gör filéer i en fiskfabrik?', ['Huvuden och skelett', 'Hela fiskar', 'Fiskolja', 'Foder'],
     'När man gör filéer i en fiskfabrik blir huvuden och skelett över.', '{魚|さかな}の{工場|こうじょう}で{切|き}り{身|み}を{作|つく}ると、{頭|あたま}と{骨|ほね}が{残|のこ}ります。'),
  tf('q5', 'inference', 'Enligt texten är det viktigast att återvinna så mycket som möjligt.', False,
     'Det handlar inte bara om att återvinna, utan först och främst om att använda saker länge.', 'リサイクルだけでなく、まず{何|なに}よりもものを{長|なが}く{使|つか}うことが{大切|たいせつ}だと{書|か}かれています。')])
conv = ('Ni pratar om fiske, fiskodling och om att använda saker längre.',
 ['Har du fiskat någon gång? Var och vad fick du?', 'Köper du hellre odlad eller vild fisk? Varför?',
  'Har du varit på ett klädbyte eller uppcyklat något?', 'Vad skulle du kunna dela med dina grannar i stället för att köpa själv?'])
fd(512, 'fiske-och-cirkular-ekonomi', 'Fiske och cirkulär ekonomi', '{釣|つ}りと{循環型経済|じゅんかんがたけいざい}',
   'Lär dig förklara reglerna för fritidsfiske och vad fiskodling innebär, och beskriva hur man kan använda material längre i en cirkulär ekonomi.',
   '{趣味|しゅみ}の{釣|つ}りのルールや{養殖|ようしょく}とは{何|なに}かを{説明|せつめい}し、{循環型経済|じゅんかんがたけいざい}で{材料|ざいりょう}をより{長|なが}く{使|つか}う{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'fiske', 'cirkulär ekonomi'])
