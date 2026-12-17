import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.svetsrök.1', explanation={
 'sv': 'Svetsrök innehåller mycket små partiklar och gaser som är farliga att andas in. Därför ska röken sugas bort nära svetsfogen, och ibland behöver svetsaren andningsskydd. Myndigheterna räknar svetsrök som cancerframkallande.',
 'ja': '{溶接|ようせつ}ヒュームには、{吸|す}い{込|こ}むと{危険|きけん}なとても{細|こま}かい{粒子|りゅうし}やガスが{含|ふく}まれています。そのため、{継|つ}ぎ{目|め}の{近|ちか}くで{煙|けむり}を{吸|す}い{出|だ}す{必要|ひつよう}があり、{溶接工|ようせつこう}が{呼吸用|こきゅうよう}の{保護具|ほごぐ}をつけることもあります。{当局|とうきょく}は{溶接|ようせつ}ヒュームを{発|はつ}がん{性|せい}があるものとしています。'})
fix('s.säkerhetsföreskrift.1', explanation={
 'sv': 'Säkerhetsföreskrifter talar om till exempel vilken skyddsutrustning man ska ha, hur en maskin ska användas och vad man gör om något händer. Ordet används oftast i plural. Arbetsgivaren skriver dem utifrån lagar och myndigheternas regler, och alla på arbetsplatsen måste följa dem.',
 'ja': '{安全規則|あんぜんきそく}には、たとえばどんな{保護具|ほごぐ}をつけるか、{機械|きかい}をどう{使|つか}うか、{何|なに}か{起|お}きたときにどうするかが{書|か}かれています。たいてい{複数形|ふくすうけい}で{使|つか}います。{雇用主|こようぬし}が{法律|ほうりつ}や{当局|とうきょく}の{規則|きそく}に{基|もと}づいて{作|つく}り、{職場|しょくば}の{全員|ぜんいん}が{守|まも}らなければなりません。'})
reading = ('Att arbeta säkert i verkstaden', [
 'I en verkstad finns det många risker: tunga saker, vassa kanter, farliga ämnen, högt ljud och värme. Därför har varje verkstad säkerhetsföreskrifter, regler om hur man ska arbeta för att undvika olyckor. Alla som börjar arbeta där måste läsa dem och följa dem.',
 'Grunden är rätt skyddsutrustning. Skyddsskor har ett hårt skydd över tårna, så att foten inte skadas om något tungt faller ner. När man arbetar med syror eller andra farliga ämnen har man skyddshandskar av gummi eller plast.',
 'Den som svetsar behöver extra skydd. Den vanligaste metoden i verkstäder använder svetstråd, en tunn metalltråd på en rulle som matas fram och smälter i ljusbågen. Runt ljusbågen strömmar en skyddsgas som skyddar den smälta metallen mot luften. Annars blir svetsfogen, skarven mellan de två delarna, full av små hål och svag.',
 'Svetsaren har alltid en svetshjälm med mörkt glas, som skyddar ögonen och ansiktet mot det starka ljuset och gnistorna. När man svetsar bildas också svetsrök med mycket små bitar av metall. Den är farlig att andas in, så den ska sugas bort nära svetsfogen.',
 'Ska man skära genom tjockt stål använder man en skärbrännare, ett verktyg med en mycket het låga. Även då behöver man skydd för ögonen och kläder som inte brinner lätt. Allt arbete är inte lika farligt. Att sätta upp en hylla är enkelt: man borrar ett hål i väggen, sätter i en plugg av plast och skruvar fast hyllan. Men även då ska man ha skyddsglasögon när man borrar.'],
 [ch('q1', 'detail', 'Vad gör skyddsgasen?', ['Den skyddar den smälta metallen mot luften', 'Den kyler ner svetsaren', 'Den suger bort röken', 'Den gör ljuset svagare'],
     'Runt ljusbågen strömmar en skyddsgas som skyddar den smälta metallen mot luften.', 'シールドガスはアークのまわりに{流|なが}れて、{溶|と}けた{金属|きんぞく}を{空気|くうき}から{守|まも}ります。'),
  tf('q2', 'detail', 'Skyddsskor har ett hårt skydd över tårna.', True,
     'Skyddsskor har ett hårt skydd över tårna, så att foten inte skadas om något tungt faller ner.', '{安全靴|あんぜんぐつ}はつま{先|さき}が{硬|かた}い{素材|そざい}で{守|まも}られています。'),
  ch('q3', 'usage', 'Vad sätter man i hålet i väggen innan man skruvar?', ['En plugg', 'En svetstråd', 'En skyddshandske', 'En svetsfog'],
     'Att sätta upp en hylla är enkelt: man borrar ett hål i väggen, sätter i en plugg av plast och skruvar fast hyllan.', 'ねじを{締|し}める{前|まえ}に、{壁|かべ}の{穴|あな}にプラスチックのアンカーを{入|い}れます。'),
  tf('q4', 'inference', 'Utan skyddsgas blir svetsfogen starkare.', False,
     'Annars blir svetsfogen, skarven mellan de två delarna, full av små hål och svag.', 'シールドガスがないと、{継|つ}ぎ{目|め}は{小|ちい}さな{穴|あな}だらけで{弱|よわ}くなります。'),
  ch('q5', 'inference', 'Varför ska svetsröken sugas bort nära svetsfogen?', ['Den är farlig att andas in', 'Den gör glaset i hjälmen mörkt', 'Den gör att svetstråden tar slut', 'Den gör svetsfogen svag'],
     'Den är farlig att andas in, så den ska sugas bort nära svetsfogen.', '{溶接|ようせつ}ヒュームは{吸|す}い{込|こ}むと{危険|きけん}なので、{継|つ}ぎ{目|め}の{近|ちか}くで{吸|す}い{出|だ}します。')])
conv = ('Ni pratar om säkerhet när man arbetar med verktyg.',
 ['Vilken skyddsutrustning har du använt? När?', 'Har du satt upp en hylla eller en tavla själv? Hur gjorde du?',
  'Tycker du att säkerhetsföreskrifter ibland är för många? Varför?', 'Vilket arbete i en verkstad tror du är farligast?'])
fd(118, 'skyddsutrustning-i-verkstad', 'Skyddsutrustning i verkstad', '{作業場|さぎょうば}の{保護具|ほごぐ}',
   'Lär dig förklara vilka risker som finns i en verkstad, hur man skyddar sig och vad som behövs för att svetsa säkert och bra.',
   '{作業場|さぎょうば}にどんな{危険|きけん}があるか、どのように{身|み}を{守|まも}るか、そして{安全|あんぜん}にうまく{溶接|ようせつ}するには{何|なに}が{必要|ひつよう}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['verktyg', 'säkerhet'])
