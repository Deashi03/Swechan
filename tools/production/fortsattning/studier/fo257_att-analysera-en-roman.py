import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.motiv.3', explanation={'sv': 'Ett motiv är något ganska konkret som dyker upp i en berättelse: en resa, ett brev, ett hus vid havet eller en elak mamma. Temat är i stället den stora idén, till exempel ensamhet eller frihet. Motiven hjälper ofta till att visa temat. I en tavla betyder motiv det som man ser på bilden.',
    'ja': '「motiv」は、{旅|たび}、{手紙|てがみ}、{海辺|うみべ}の{家|いえ}、{意地悪|いじわる}な{母親|ははおや}のように、{物語|ものがたり}に{出|で}てくる{比較的|ひかくてき}{具体的|ぐたいてき}なものです。これに{対|たい}して「tema（テーマ）」は、{孤独|こどく}や{自由|じゆう}のような{大|おお}きな{考|かんが}えです。モチーフはテーマを{見|み}せる{助|たす}けになることがよくあります。{絵|え}について{言|い}うときの「motiv」は、{絵|え}に{描|か}かれている{題材|だいざい}のことです。'})

reading = ('Hur en roman berättar', [
 'När man analyserar en roman på universitetet ställer man ofta två sorters frågor. Den första handlar om hur boken berättar. Den andra handlar om vad boken egentligen handlar om.',
 'Till den första frågan hör perspektivet. Ser vi personerna utifrån, så att vi bara vet vad de gör och säger? Eller får vi följa en inre monolog, där tankarna kommer precis som de dyker upp i huvudet? Många moderna romaner växlar mellan olika personer, så att varje kapitel har en ny röst. Ibland är berättaren opålitlig: hon säger en sak, men läsaren förstår att det är något annat som har hänt.',
 'Den andra frågan gäller tema och motiv. Temat är den stora idén, till exempel ensamhet, frihet eller skuld. Ett motiv är något mer konkret som kommer tillbaka, som en resa, ett brev eller ett stängt fönster. Motiven hjälper ofta till att visa temat.',
 'Om ett tema finns från början till slut kallar man det genomgående. I Vilhelm Mobergs romaner om utvandrarna är längtan ett sådant tema, och resan över havet är ett viktigt motiv. Längtan går som en röd tråd genom alla fyra böckerna. Romanerna är också en skildring av livet för fattiga människor i Sverige på 1800-talet.',
 'Ett tredje sätt att läsa är biografiskt: man kopplar boken till författarens eget liv. Det kan ge nya idéer, men man måste vara försiktig. En berättare som säger ”jag” är inte alltid författaren själv.',
 ], [
 ch('q1', 'usage', 'Vad betyder det att se personerna utifrån?', ['Att man bara vet vad de gör och säger', 'Att man vet vad de tänker', 'Att man själv är med i boken', 'Att man läser boken högt'],
    'Ser vi personerna utifrån, så att vi bara vet vad de gör och säger?',
    '{外|そと}から{見|み}ると、{人物|じんぶつ}が{何|なに}をし、{何|なに}を{言|い}うかしかわかりません。'),
 ch('q2', 'detail', 'Vilket av följande är ett motiv, enligt texten?', ['Ett stängt fönster', 'Ensamhet', 'Frihet', 'Skuld'],
    'Ett motiv är något mer konkret som kommer tillbaka, som en resa, ett brev eller ett stängt fönster.',
    'モチーフは、{閉|し}まった{窓|まど}のような{具体的|ぐたいてき}なものです。{孤独|こどく}や{自由|じゆう}はテーマです。'),
 tf('q3', 'detail', 'I Mobergs romaner om utvandrarna är längtan ett genomgående tema.', True,
    'I Vilhelm Mobergs romaner om utvandrarna är längtan ett sådant tema, och resan över havet är ett viktigt motiv.',
    'モーベリの{小説|しょうせつ}では、あこがれが{最初|さいしょ}から{最後|さいご}まで{続|つづ}くテーマです。'),
 tf('q4', 'inference', 'En opålitlig berättare berättar alltid precis vad som har hänt.', False,
    'Ibland är berättaren opålitlig: hon säger en sak, men läsaren förstår att det är något annat som har hänt.',
    '{信頼|しんらい}できない{語|かた}り{手|て}の{話|はなし}は、{実際|じっさい}に{起|お}きたことと{違|ちが}うことがあります。'),
 ch('q5', 'usage', 'Vad gör man när man läser en bok biografiskt?', ['Man kopplar boken till författarens eget liv', 'Man räknar hur många kapitel boken har', 'Man läser bara bokens början', 'Man jämför boken med en film'],
    'Ett tredje sätt att läsa är biografiskt: man kopplar boken till författarens eget liv.',
    '{作者|さくしゃ}{自身|じしん}の{人生|じんせい}と{本|ほん}を{結|むす}びつけて{読|よ}みます。'),
 ])
conv = ('Ni pratar om hur man analyserar böcker och filmer.', ['Vilken bok eller film har ett tema som du fortfarande tänker på?', 'Vilka motiv är vanliga i japanska berättelser?', 'Tycker du om böcker som växlar mellan olika berättare?', 'Är det bra att läsa en bok biografiskt? Varför eller varför inte?'])
fo(257, 'att-analysera-en-roman', 'Att analysera en roman', '{小説|しょうせつ}を{分析|ぶんせき}する',
   'Du lär dig analysera en roman: beskriva hur den berättar och från vilket perspektiv, skilja mellan tema och motiv och diskutera om man ska koppla boken till författarens liv.',
   '{小説|しょうせつ}を{分析|ぶんせき}できるようになります。どのように、どの{視点|してん}から{語|かた}られているかを{説明|せつめい}し、テーマとモチーフを{区別|くべつ}し、{本|ほん}を{作者|さくしゃ}の{人生|じんせい}と{結|むす}びつけるべきかを{話|はな}し{合|あ}います。',
   'B2', reading, conv, tags=['litteratur', 'läsa', 'analys'], factSources=[
   ('Vilhelm Mobergs romanserie om utvandrarna består av fyra romaner som kom ut 1949–1959.', 'Nationalencyklopedin, Vilhelm Moberg', 'aldrig')])
