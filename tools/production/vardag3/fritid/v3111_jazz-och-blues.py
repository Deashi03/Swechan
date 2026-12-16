import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.solo.1', examples=[{'sv': 'Yuki får sjunga ett solo på konserten i vår.', 'ja': 'ユキは{春|はる}のコンサートでソロを{歌|うた}うことになりました。'}])
fix('s.jamma.1', explanation={'sv': 'Att jamma är vardagligt. Man träffas, någon börjar spela och de andra hänger på. Det är ett lugnt och fritt sätt att spela, ofta utan publik.',
 'ja': '「jamma」はくだけた{言葉|ことば}です。{集|あつ}まって{誰|だれ}かが{弾|ひ}き{始|はじ}めると、ほかの{人|ひと}も{加|くわ}わります。{観客|かんきゃく}なしで、{気楽|きらく}に{自由|じゆう}に{演奏|えんそう}することが{多|おお}いです。'})

reading = ('En kväll på jazzklubben', [
 'Kenji har alltid tyckt om jazz. I Tokyo brukade han sitta på ett jazzkafé och lyssna på gamla skivor. Nu bor han i Stockholm, och en lördag tar hans kollega Johan med honom till en jazzklubb i en källare.',
 'Klubben är liten och mörk, och stämningen är lugn och skön. Publiken sitter vid små bord nära scenen. En trio spelar: piano, bas och trummor. Musiken svänger, och Kenji stampar takten med foten.',
 'Mitt i låten spelar mannen vid pianot ett långt solo. Han läser inte från något papper, utan improviserar. – Varje kväll blir det olika, säger Johan. Allt är spontant. Det är det som är jazz. När solot är slut klappar publiken händerna.',
 'Sedan kommer en ung kvinna upp på scenen. Hon sjunger en vemodig blues om en man som har lämnat henne. Trion kompar henne lugnt. Kenji tycker om hur musikerna spelar tillsammans: de lyssnar hela tiden på varandra.',
 'Efter konserten stannar några musiker kvar och jammar. En kvinna spelar tamburin, och en annan har kastanjetter i händerna. Till sist slår någon på en gonggong för att visa att klubben stänger. Johan berättar att det spelar ett storband på klubben varje torsdag, och att hans syster sjunger gospel i en kör. – Du kanske vill börja sjunga också? frågar han. Kenji skrattar. – Kanske. Men först vill jag höra storbandet.',
 ], [
 ch('q1', 'detail', 'Var brukade Kenji lyssna på jazz i Tokyo?', ['På ett jazzkafé', 'På en jazzklubb i en källare', 'I en kyrka', 'Hemma hos Johan'],
    'I Tokyo brukade han sitta på ett jazzkafé och lyssna på gamla skivor.', '{東京|とうきょう}では、ジャズ{喫茶|きっさ}で{古|ふる}いレコードを{聴|き}いていました。'),
 ch('q2', 'detail', 'Vilka spelar i trion?', ['Piano, bas och trummor', 'Tre kvinnor som sjunger', 'Ett storband', 'Johan och hans syster'],
    'En trio spelar: piano, bas och trummor.', 'トリオはピアノ、ベース、ドラムです。'),
 ch('q3', 'usage', 'Vad betyder det att mannen vid pianot improviserar?', ['Han hittar på musiken medan han spelar', 'Han läser från ett papper', 'Han kompar kvinnan som sjunger', 'Han spelar mycket tyst'],
    'Han läser inte från något papper, utan improviserar.', '{楽譜|がくふ}を{見|み}ずに、{演奏|えんそう}しながら{音楽|おんがく}を{作|つく}っています。'),
 tf('q4', 'detail', 'Kvinnan på scenen sjunger en glad gospel.', False,
    'Hon sjunger en vemodig blues om en man som har lämnat henne.', '{彼女|かのじょ}が{歌|うた}うのは、もの{悲|がな}しいブルースです。'),
 tf('q5', 'inference', 'Musikerna spelar mer musik när konserten är slut.', True,
    'Efter konserten stannar några musiker kvar och jammar. En kvinna spelar tamburin, och en annan har kastanjetter i händerna. Till sist slår någon på en gonggong för att visa att klubben stänger.', 'コンサートのあと、{何人|なんにん}かの{音楽家|おんがくか}が{残|のこ}ってジャムセッションをします。'),
 ])
conv = ('Ni pratar om jazz, blues och att lyssna på musik live.',
 ['Har du varit på en jazzklubb? Hur var stämningen?', 'Tycker du om musik där musikerna improviserar?', 'Vilken musik lyssnar du på när du känner dig vemodig?', 'Finns det jazzkaféer där du kommer ifrån?'])
v3(111, 'jazz-och-blues', 'Jazz och blues', 'ジャズとブルース',
   'Du lär dig att prata om jazz och blues: var musiken kommer ifrån, hur musikerna spelar tillsammans och improviserar, och hur du beskriver stämningen och känslan när du lyssnar på en kväll med levande musik.',
   'ジャズとブルースについて{話|はな}せるようになります。{音楽|おんがく}がどこから{来|き}たのか、{音楽家|おんがくか}がどのようにいっしょに{演奏|えんそう}し、{即興|そっきょう}をするのか、そして{生演奏|なまえんそう}の{夜|よる}の{雰囲気|ふんいき}や{気持|きも}ちをどう{表現|ひょうげん}するかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'jazz'])
