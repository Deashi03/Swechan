import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.hittelön.1', explanation={'sv': 'Hittelön är en belöning till den som har hittat något och lämnat det till ägaren eller till myndigheterna. När staten löser in ett fornfynd betalar den ofta en hittelön till den som hittade det. Ordet används också när man hittar en plånbok som någon har tappat och ägaren vill tacka.',
 'ja': '「hittelön」は、{何|なに}かを{見|み}つけて{持|も}ち{主|ぬし}や{役所|やくしょ}に{届|とど}けた{人|ひと}への{謝礼|しゃれい}です。{国|くに}が{埋蔵|まいぞう}{文化財|ぶんかざい}を{買|か}い{取|と}るとき、{見|み}つけた{人|ひと}に{報労金|ほうろうきん}を{払|はら}うことがよくあります。なくした{財布|さいふ}を{見|み}つけてもらった{持|も}ち{主|ぬし}がお{礼|れい}をするときにも{使|つか}います。'})
reading = ('Hur gammal är skatten?', [
 'Efter fyndet på åkern hade staten bestämt att lösa in skatten, och Per hade fått hittelön. Nu ville Karin veta hur gammal skatten var. Krukan var fragmentarisk, men den kunde ändå hjälpa. Datering är en av arkeologins viktigaste uppgifter, och man kan datera ett fynd på flera sätt.',
 'Den första metoden är relativ datering. Med hjälp av lagerföljden kan man säga att ett föremål är äldre eller yngre än ett annat. Man kan också använda typologi: man jämför föremålets form med andra föremål av samma slag och ser hur formen har förändrats.',
 'För en absolut datering behövs andra metoder. I krukan fanns en bit kol, och den skickades till ett laboratorium. Där använde man radiokolmetoden, som också kallas kol 14-metoden. Kol 14 är en isotop. När en växt har dött försvinner den långsamt. Halveringstiden är ungefär 5 700 år.',
 'Laboratoriet måste räkna om svaret med hjälp av andra mätningar, och det har alltid en felmarginal: mellan 940 och 1000 efter Kristus. Under krukan låg också en bit ek. Med dendrokronologi jämförde man årsringarna med andra träd och kom fram till att eken växte fram till omkring år 960.',
 'Det yngsta myntet var från omkring år 970, så mynten var samtida med kolet och eken. Skatten grävdes alltså ner för drygt tusen år sedan. – Ingen metod är helt exakt, sa Karin, men tillsammans ger de en ungefärlig ålder som vi kan lita på. På samma åker finns också spår av en boplats från omkring 2000 före Kristus.',
 ], [
  ch('q1', 'usage', 'Vad är relativ datering?', ['Att bestämma om något är äldre eller yngre än något annat', 'Att räkna ut exakt vilket år något hände', 'Att fråga en släkting hur gammal något är', 'Att mäta hur tungt ett föremål är'],
     'Med hjälp av lagerföljden kan man säga att ett föremål är äldre eller yngre än ett annat.', 'ほかの{物|もの}より{古|ふる}いか{新|あたら}しいかを{決|き}めることです。', correct=3),
  ch('q2', 'detail', 'Vad skickades till laboratoriet?', ['En bit kol', 'Ett mynt', 'En bit ek', 'Ett smycke'],
     'I krukan fanns en bit kol, och den skickades till ett laboratorium.', '{研究所|けんきゅうじょ}に{送|おく}られたのは{炭|すみ}のかけらです。', correct=2),
  ch('q3', 'detail', 'Vilken metod använde man på eken?', ['Dendrokronologi', 'Radiokolmetoden', 'Typologi', 'Superpositionsprincipen'],
     'Med dendrokronologi jämförde man årsringarna med andra träd och kom fram till att eken växte fram till omkring år 960.', 'オークには{年輪年代学|ねんりんねんだいがく}を{使|つか}いました。', correct=2),
  tf('q4', 'detail', 'Resultatet från radiokolmetoden var helt exakt.', False,
     'Laboratoriet måste räkna om svaret med hjälp av andra mätningar, och det har alltid en felmarginal: mellan 940 och 1000 efter Kristus.', '{結果|けっか}にはいつも{誤差|ごさ}があります。'),
  tf('q5', 'inference', 'Boplatsen på åkern är äldre än skatten.', True,
     'På samma åker finns också spår av en boplats från omkring 2000 före Kristus.', '{集落|しゅうらく}は{紀元前|きげんぜん}2000{年|ねん}ごろで、{宝物|ほうもつ}は{紀元後|きげんご}1000{年|ねん}ごろなので、{集落|しゅうらく}のほうが{古|ふる}いです。'),
 ])
conv = ('Ni pratar om hur man tar reda på hur gamla saker är.',
 ['Vilken dateringsmetod tycker du verkar mest spännande, och varför?', 'Vad är det äldsta föremål du har sett?', 'Varför tror du att flera metoder tillsammans ger ett säkrare svar?', 'Hur räknar man år i ditt land?'])
fd(140, 'datering-av-foremal', 'Datering av föremål', '{遺物|いぶつ}の{年代|ねんだい}{測定|そくてい}',
   'Lär dig hur arkeologer tar reda på hur gammalt ett fynd är. Du får veta hur relativ datering skiljer sig från absolut datering, hur radiokolmetoden och årsringar fungerar och varför varje svar har en felmarginal.',
   '{考古学者|こうこがくしゃ}が{発見|はっけん}{物|ぶつ}の{年代|ねんだい}をどう{調|しら}べるかを{学|まな}びます。{相対|そうたい}{年代|ねんだい}と{絶対|ぜったい}{年代|ねんだい}の{違|ちが}い、{放射性炭素|ほうしゃせいたんそ}{年代|ねんだい}{測定|そくてい}や{年輪|ねんりん}の{仕組|しく}み、そしてなぜどの{答|こた}えにも{誤差|ごさ}があるのかを{学|まな}びます。',
   'B2', reading, conv, tags=['arkeologi', 'kulturarv', 'datering'])
