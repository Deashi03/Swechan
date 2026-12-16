import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.gråsäl.1', defSv='Ett stort däggdjur som lever i havet och vilar på klippor. Det har ett långt huvud och grå päls med mörka fläckar.',
 defJa='{海|うみ}にすみ、{岩|いわ}の{上|うえ}で{休|やす}む{大|おお}きな{哺乳類|ほにゅうるい}（アザラシの{一種|いっしゅ}）。{頭|あたま}が{長|なが}く、{黒|くろ}っぽい{斑点|はんてん}のある{灰色|はいいろ}の{毛|け}をしている。')
reading = ('Från klippkusten till kalfjället', [
 'Längs stora delar av Sveriges kust går klipporna ända ner i havet. Här finns inte mycket sand, men under vattnet är det fullt av liv. En bit under ytan växer blåstång tätt längs stranden och bildar ett tångbälte. Blåstången har små runda blåsor med luft, som gör att den står upp i vattnet mot ljuset.',
 'Tångbältet är som en skog under vattnet. Där gömmer sig små fiskar och kräftdjur, och där lägger många fiskar sina ägg. På stenarna sitter blåmusslor tätt ihop. De suger in vatten och tar mat ur det, och på så sätt gör de vattnet klarare. Havstulpanen ser ut som en liten vit vulkan på stenen, men den är faktiskt ett kräftdjur som sitter fast hela livet.',
 'Ute på klipporna kan man ibland se en gråsäl som vilar i solen. En stor hane kan väga över 200 kilo. På en liten ö utanför Gotland häckar tusentals sillgrisslor tätt ihop på smala hyllor i klippan.',
 'Långt från kusten, i fjällen, är naturen helt annorlunda. Högst upp i skogen växer fjällbjörken. Den är låg och böjd, eftersom den måste klara kyla, snö och hård vind. Ovanför trädgränsen börjar kalfjället, där inga träd alls kan växa.',
 'Kalfjället är vindpinat och kallt. Snön ligger kvar länge, och sommaren är kort. Ändå blommar många små växter där under några veckor i juli. De växer tätt intill marken, där det är lite varmare och vinden inte är lika hård.'],
 [ch('q1', 'detail', 'Vad gör blåsorna på blåstången?', ['De gör att tången står upp mot ljuset', 'De ger mat åt fiskarna', 'De gör vattnet saltare', 'De håller fast tången på stenen'],
     'Blåstången har små runda blåsor med luft, som gör att den står upp i vattnet mot ljuset.', 'ヒバマタには{空気|くうき}の{入|はい}った{小|ちい}さな{丸|まる}い{袋|ふくろ}があり、そのおかげで{水|みず}の{中|なか}で{光|ひかり}に{向|む}かって{立|た}っていられます。'),
  ch('q2', 'usage', 'Varför kan man säga att tångbältet är som en skog under vattnet?', ['Många djur gömmer sig och lägger ägg där', 'Det växer träd på botten där', 'Det är alltid mörkt där', 'Det ligger på land vid stranden'],
     'Där gömmer sig små fiskar och kräftdjur, och där lägger många fiskar sina ägg.', '{海藻帯|かいそうたい}には{小|ちい}さな{魚|さかな}や{甲殻類|こうかくるい}が{隠|かく}れ、{多|おお}くの{魚|さかな}が{卵|たまご}を{産|う}みます。'),
  tf('q3', 'inference', 'Blåmusslor kan göra havsvattnet klarare.', True,
     'De suger in vatten och tar mat ur det, och på så sätt gör de vattnet klarare.', 'ムール{貝|がい}は{水|みず}を{吸|す}い{込|こ}んでその{中|なか}の{食|た}べ{物|もの}をとるので、{水|みず}がきれいになります。'),
  tf('q4', 'detail', 'Havstulpanen är en sorts mussla.', False,
     'Havstulpanen ser ut som en liten vit vulkan på stenen, men den är faktiskt ett kräftdjur som sitter fast hela livet.', 'フジツボは{石|いし}の{上|うえ}の{小|ちい}さな{白|しろ}い{火山|かざん}のように{見|み}えますが、{実|じつ}は{一生|いっしょう}くっついたまま{暮|く}らす{甲殻類|こうかくるい}です。'),
  ch('q5', 'inference', 'Varför är fjällbjörken låg och böjd?', ['Den måste klara kyla, snö och hård vind', 'Den växer på sand vid havet', 'Den är alltid mycket ung', 'Djur äter av den varje dag'],
     'Den är låg och böjd, eftersom den måste klara kyla, snö och hård vind.', '{寒|さむ}さや{雪|ゆき}、{強|つよ}い{風|かぜ}に{耐|た}えなければならないので、{低|ひく}く{曲|ま}がっています。')])
conv = ('Ni pratar om havet och fjällen.',
 ['Var vill du hellre vara på semester: vid klippkusten eller i fjällen? Varför?', 'Har du ätit blåmusslor? Hur lagade man dem?',
  'Har du sett säl eller sjöfåglar i naturen?', 'Hur ser landskapet ut högt upp på berg i Japan?'])
fd(331, 'klippkust-och-kalfjall', 'Klippkust och kalfjäll', '{岩|いわ}の{海岸|かいがん}と{高山|こうざん}の{荒|あ}れ{地|ち}',
   'Lär dig beskriva livet under och över vattnet vid en klippkust, och hur växterna klarar sig högt upp i fjällen.',
   '{岩|いわ}の{多|おお}い{海岸|かいがん}で{水|みず}の{中|なか}と{外|そと}にすむ{生|い}き{物|もの}について{説明|せつめい}し、{山|やま}の{高|たか}いところで{植物|しょくぶつ}がどう{生|い}きているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'hav', 'fjäll'])
