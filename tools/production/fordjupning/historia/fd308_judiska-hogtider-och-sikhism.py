import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.oklippt.1', examples=[{'sv': 'Många sikher låter håret vara oklippt hela livet.', 'ja': '{多|おお}くのシク{教徒|きょうと}は、{一生|いっしょう}{髪|かみ}を{切|き}らずにおきます。'}],
    explanation={'sv': 'Oklippt hår är hår som man aldrig har klippt. Många sikher låter allt hår vara oklippt, även håret i ansiktet, som en del av sin tro.',
                 'ja': '「oklippt」な{髪|かみ}とは、{一度|いちど}も{切|き}ったことのない{髪|かみ}のことです。{多|おお}くのシク{教徒|きょうと}は、{信仰|しんこう}の{一部|いちぶ}として、ひげも{含|ふく}めてすべての{毛|け}を{切|き}らずにおきます。'})
reading = ('Två religioner, många seder', [
 'Religioner lever inte bara i heliga texter. De lever också i högtider, mat och kläder som följer människor genom året och genom livet. Den här texten jämför några judiska högtider med seder inom sikhismen, en religion från Indien.',
 'Den viktigaste judiska högtiden på våren är pesach. Den påminner om uttåget ur Egypten, när folket enligt Bibeln fick lämna livet som slavar. Enligt berättelsen gick det så snabbt att brödet inte hann jäsa. Därför äter man osyrat bröd under hela högtiden. Första kvällen samlas familjen till sedermåltid. Då frågar det yngsta barnet varför den här kvällen är annorlunda, och de vuxna svarar med berättelsen.',
 'Purim firas också på våren. Det är en glad högtid då barn och vuxna klär ut sig och läser berättelsen om drottning Ester, som räddade judarna i Persien. I december kommer chanukka, en ljusfest då man tänder ett nytt ljus varje kväll i åtta dagar.',
 'Sikhismen började i norra Indien på 1500-talet. En sikh tror på en enda Gud och på att alla människor är lika mycket värda. Det syns tydligt i en gurdwara, sikhernas gudshus. Där är alla välkomna, oavsett religion, och efter bönen äter alla tillsammans, sittande på golvet. Maten är gratis.',
 'Många sikher känns igen på sina kläder. De låter håret vara oklippt som en del av sin tro, och männen bär ofta en turban för att täcka det långa håret. Precis som i judendomen hör alltså tro och vardag tätt ihop.',
 ], [
  ch('q1', 'detail', 'Varför äter man osyrat bröd under pesach?', ['Brödet hann inte jäsa när folket lämnade Egypten', 'Det är billigare', 'Det smakar bättre', 'Man får inte baka under pesach'],
     'Enligt berättelsen gick det så snabbt att brödet inte hann jäsa.', '{物語|ものがたり}によると、とても{急|いそ}いでいたのでパンが{膨|ふく}らむ{時間|じかん}がありませんでした。'),
  ch('q2', 'usage', 'Vem frågar varför kvällen är annorlunda vid sedermåltiden?', ['Det yngsta barnet', 'Rabbinen', 'Den äldsta i familjen', 'Kantorn'],
     'Då frågar det yngsta barnet varför den här kvällen är annorlunda, och de vuxna svarar med berättelsen.', 'いちばん{年下|としした}の{子|こ}どもが「なぜ{今夜|こんや}はほかの{夜|よる}と{違|ちが}うのか」と{尋|たず}ねます。'),
  tf('q3', 'detail', 'Chanukka firas på våren.', False,
     'I december kommer chanukka, en ljusfest då man tänder ett nytt ljus varje kväll i åtta dagar.', 'ハヌカは12{月|がつ}にある{光|ひかり}の{祭|まつ}りです。'),
  tf('q4', 'inference', 'Man måste vara sikh för att få komma in i en gurdwara.', False,
     'Där är alla välkomna, oavsett religion, och efter bönen äter alla tillsammans, sittande på golvet.', 'グルドワーラーには、{宗教|しゅうきょう}に{関係|かんけい}なく{誰|だれ}でも{入|はい}れます。'),
  ch('q5', 'detail', 'Varför bär många sikher turban?', ['För att täcka det långa håret', 'För att det är kallt', 'För att visa att de är rika', 'För att de ska till en fest'],
     'De låter håret vara oklippt som en del av sin tro, och männen bär ofta en turban för att täcka det långa håret.', '{信仰|しんこう}のために{髪|かみ}を{切|き}らず、その{長|なが}い{髪|かみ}を{覆|おお}うためにターバンを{巻|ま}きます。'),
 ])
conv = ('Ni jämför högtider och seder i olika religioner.',
 ['Vilken japansk högtid har en särskild mat, som osyrat bröd under pesach?', 'Har du varit i ett gudshus för en annan religion än din egen? Hur var det?', 'Vad tycker du om tanken att alla ska äta tillsammans på golvet i en gurdwara?', 'Finns det kläder i Japan som visar vilken tro man har?'])
fd(308, 'judiska-hogtider-och-sikhism', 'Judiska högtider och sikhism', 'ユダヤ{教|きょう}の{祝祭日|しゅくさいじつ}とシク{教|きょう}',
   'Lär dig berätta om judiska högtider som pesach och chanukka och om hur sikher lever sin tro i vardagen. Du kan också jämföra på svenska hur mat, kläder och gemenskap hör ihop med religion.',
   'ペサハやハヌカなどのユダヤ{教|きょう}の{祝祭日|しゅくさいじつ}と、シク{教徒|きょうと}が{日常|にちじょう}で{信仰|しんこう}をどう{生|い}きているかについて{説明|せつめい}できるようになります。また、{食|た}べ{物|もの}・{服装|ふくそう}・{共同体|きょうどうたい}が{宗教|しゅうきょう}とどう{結|むす}びついているかを、スウェーデン{語|ご}で{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'judendom', 'sikhism'])
