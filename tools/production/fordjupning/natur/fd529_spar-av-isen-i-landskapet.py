import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att läsa landskapet', [
 'Inlandsisen försvann från Sverige för mer än tiotusen år sedan, men den har lämnat spår överallt. Den som vet vad man ska titta efter kan läsa landskapet nästan som en bok.',
 'Ute vid kusten ser man ofta rundhällar, låga och släta klippor som isen har slipat. På dem kan man ibland se isräfflor, långa raka repor som stenar i isen har gjort. Isräfflorna visar åt vilket håll isen rörde sig. I berget kan det också finnas en jättegryta, ett runt och djupt hål. Den bildades när smältvatten snurrade runt stenar i en liten grop och nötte ner berget under lång tid.',
 'Smältvattnet förde med sig sand och grus, som det avsatte där farten minskade. Där en isälv rann ut i havet eller i en sjö, byggdes ett isälvsdelta upp, ett platt område av sand och grus. Ibland stängde isen in smältvattnet, så att det bildades en issjö framför kanten på isen. Ibland låg ett stort block av is kvar när resten hade försvunnit. När blocket till slut smälte, blev det en rund grop i marken, en dödisgrop. Många små runda sjöar är gamla dödisgropar.',
 'I fjällen har glaciärerna format dalarna. En dal som en flod har gjort ser ut som ett V, men en glaciär gör en bred dal med branta sidor och flack botten, en U-dal. Lapporten nära Abisko är en känd U-dal.',
 'Längst i norr finns fortfarande frusen mark. I myrarna finns palsar, låga kullar med en kärna av is som är frusen året runt. När klimatet blir varmare, tinar många palsar. Längre söderut fryser marken bara på vintern. Vid tjällossningen på våren blir den mjuk och blöt, och tunga lastbilar kan då förstöra mindre vägar.'],
 [ch('q1', 'detail', 'Vad visar isräfflorna?', ['Åt vilket håll isen rörde sig', 'Hur gammal isen var', 'Var smältvattnet rann ut', 'Hur tjock isen var'],
     'Isräfflorna visar åt vilket håll isen rörde sig.', '{氷河擦痕|ひょうがさっこん}は、{氷|こおり}がどの{方向|ほうこう}に{動|うご}いたかを{示|しめ}します。'),
  ch('q2', 'usage', 'Hur bildades en jättegryta?', ['Smältvatten snurrade runt stenar i en grop', 'Jättar lagade mat där', 'Ett block av is smälte', 'En sten föll från himlen'],
     'Den bildades när smältvatten snurrade runt stenar i en liten grop och nötte ner berget under lång tid.', '{融氷水|ゆうひょうすい}が{小|ちい}さなくぼみの{中|なか}で{石|いし}をぐるぐる{回|まわ}し、{長|なが}い{時間|じかん}をかけて{岩|いわ}をけずってできました。'),
  tf('q3', 'inference', 'En liten rund sjö i skogen kan vara en gammal dödisgrop.', True,
     'Många små runda sjöar är gamla dödisgropar.', '{小|ちい}さな{丸|まる}い{湖|みずうみ}の{多|おお}くは、{昔|むかし}のケトルホールです。'),
  tf('q4', 'detail', 'En dal som en glaciär har format ser ut som ett V.', False,
     'En dal som en flod har gjort ser ut som ett V, men en glaciär gör en bred dal med branta sidor och flack botten, en U-dal.', '{川|かわ}がつくった{谷|たに}はV{字|じ}{形|がた}ですが、{氷河|ひょうが}がつくった{谷|たに}はU{字|じ}{形|がた}です。'),
  ch('q5', 'inference', 'Varför kan tunga lastbilar förstöra vägar vid tjällossningen?', ['Marken är mjuk och blöt', 'Vägarna är frusna', 'Det finns palsar under vägen', 'Det ligger mycket snö'],
     'Vid tjällossningen på våren blir den mjuk och blöt, och tunga lastbilar kan då förstöra mindre vägar.', '{春|はる}の{凍結融解期|とうけつゆうかいき}には{地面|じめん}がやわらかくぬれるので、{重|おも}いトラックが{小|ちい}さな{道|みち}をこわしてしまうことがあります。')])
conv = ('Ni pratar om spår av istiden som man kan se i naturen.',
 ['Har du sett en jättegryta eller isräfflor? Var?', 'Finns det spår av glaciärer i Japan?',
  'Vad tror du händer med myrarna i norr när palsarna tinar?', 'Varför är det intressant att kunna läsa landskapet?'])
fd(529, 'spar-av-isen-i-landskapet', 'Spår av isen i landskapet', '{風景|ふうけい}に{残|のこ}る{氷|こおり}の{跡|あと}',
   'Lär dig känna igen och förklara de spår som inlandsisen och smältvattnet har lämnat i landskapet, och beskriva frusen mark i norr.',
   '{大陸氷河|たいりくひょうが}と{融氷水|ゆうひょうすい}が{風景|ふうけい}に{残|のこ}した{跡|あと}を{見分|みわ}けて{説明|せつめい}し、{北|きた}の{凍|こお}った{土地|とち}について{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geologi', 'istid'])
