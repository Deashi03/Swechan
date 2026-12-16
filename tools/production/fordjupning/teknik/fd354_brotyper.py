import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mitträcke.1', defSv='Ett räcke av tjocka kablar av stål eller av plåt mitt på vägen, som skiljer bilar som kör åt olika håll.',
 defJa='{道路|どうろ}の{真|ま}ん{中|なか}にある、{太|ふと}い{鋼鉄|こうてつ}のケーブルや{鉄板|てっぱん}でできた{柵|さく}。{反対方向|はんたいほうこう}に{走|はし}る{車|くるま}を{分|わ}ける。')
fix('s.balkbro.1', explanation={
 'sv': 'En balkbro är den vanligaste bron och den som är lättast att bygga. Den liknar en planka över en bäck: brobanan är en lång balk som vilar på stöd i ändarna och ibland på pelare i mitten. I en bågbro bär en böjd båge i stället tyngden.',
 'ja': '{桁橋|けたばし}は、いちばん{普通|ふつう}で{簡単|かんたん}な{橋|はし}です。{小川|おがわ}にかけた{板|いた}のようなもので、{長|なが}い{桁|けた}が{両端|りょうたん}の{支|ささ}えや{真|ま}ん{中|なか}の{柱|はしら}の{上|うえ}にのっています。「bågbro（アーチ{橋|きょう}）」では、{曲|ま}がったアーチが{代|か}わりに{重|おも}さを{支|ささ}えます。'})
fix('s.bågbro.1', explanation={
 'sv': 'I en bågbro trycker tyngden ner längs bågen mot marken på båda sidor. Gamla stenbroar har ofta flera bågar efter varandra. Moderna bågbroar kan ha en stor båge av stål över eller under brobanan.',
 'ja': 'アーチ{橋|きょう}では、{重|おも}さがアーチに{沿|そ}って{両側|りょうがわ}の{地面|じめん}に{伝|つた}わります。{古|ふる}い{石橋|いしばし}には、アーチがいくつも{並|なら}んでいることがよくあります。{現代|げんだい}のアーチ{橋|きょう}には、{橋|はし}の{床|ゆか}の{上|うえ}や{下|した}に{大|おお}きな{鋼|はがね}のアーチが{一|ひと}つあるものもあります。'})
fix('s.vajer.1', defSv='Ett tjockt och starkt rep av många tunna ståltrådar.',
 defJa='{鋼鉄|こうてつ}の{針金|はりがね}をより{合|あ}わせた、{太|ふと}くて{丈夫|じょうぶ}なロープ。')
fix('s.snedkabelbro.1', explanation={
 'sv': 'På en snedkabelbro går kablarna raka från tornen, pylonerna, ner till brobanan. På en hängbro hänger brobanan i stället i kablar som går rakt ner från två stora vajrar, och vajrarna går i en båge mellan tornen.',
 'ja': '{斜張橋|しゃちょうきょう}のケーブルは、{塔|とう}（pylon）から{橋|はし}の{床|ゆか}まで、まっすぐに{張|は}られています。「hängbro（{吊|つ}り{橋|ばし}）」では、{塔|とう}と{塔|とう}の{間|あいだ}に{弧|こ}を{描|えが}く{二本|にほん}の{太|ふと}いワイヤーから、まっすぐ{下|した}に{伸|の}びるケーブルで{橋|はし}の{床|ゆか}がつり{下|さ}げられています。'})
reading = ('Hur en bro bär', [
 'En bro måste bära sin egen tyngd och all trafik som kör på den. Det finns flera sätt att lösa det, och varje brotyp passar för olika avstånd. Det viktigaste måttet är spännvidden, alltså avståndet mellan två stöd under bron. Ju större spännvidd, desto starkare måste bron vara.',
 'Den bro som är lättast att bygga är en balkbro. Där ligger brobanan rakt på stöd, ungefär som en planka över en bäck. I båda ändarna vilar bron på land, på ett brofäste, som ofta är en stor vägg av betong. Om avståndet är långt står det också pelare i mitten. De flesta små broar över motorvägarna är balkbroar.',
 'En bågbro vilar i stället på en eller flera böjda bågar. Tyngden trycker ner längs bågen mot marken på båda sidor. Samma princip finns i ett valv, ett böjt tak av sten som kan bära mycket tyngd. Romarna byggde bågbroar och valv av sten som fortfarande står kvar efter två tusen år.',
 'För riktigt långa avstånd behövs kablar. På en snedkabelbro står höga torn, pyloner, och från dem går raka kablar snett ner till brobanan. Öresundsbron mellan Sverige och Danmark är en snedkabelbro. Kablarna är vajrar, alltså tjocka rep av många tunna ståltrådar.',
 'Broar är en del av vägen, och vägen ska vara säker. På många svenska landsvägar har man byggt mötesfria vägar, där ett mitträcke skiljer bilarna som kör åt olika håll. Då kan bilar inte krocka framifrån, och antalet döda i trafiken har minskat mycket sedan de första vägarna byggdes.'],
 [ch('q1', 'detail', 'Vad är spännvidd?', ['Avståndet mellan två stöd under en bro', 'Hur hög en bro är', 'Hur tung trafiken är', 'Hur bred brobanan är'],
     'Det viktigaste måttet är spännvidden, alltså avståndet mellan två stöd under bron.', 'スパンとは、{橋|はし}の{下|した}の{二|ふた}つの{支|ささ}えの{間|あいだ}の{距離|きょり}です。'),
  ch('q2', 'usage', 'Var vilar en bro på land?', ['På ett brofäste', 'På en pylon', 'På en vajer', 'På ett mitträcke'],
     'I båda ändarna vilar bron på land, på ett brofäste, som ofta är en stor vägg av betong.', '{橋|はし}の{両端|りょうたん}は、{陸|りく}の{上|うえ}の{橋台|きょうだい}にのっています。'),
  tf('q3', 'detail', 'Öresundsbron är en bågbro.', False,
     'Öresundsbron mellan Sverige och Danmark är en snedkabelbro.', 'エーレスンド{橋|きょう}はアーチ{橋|きょう}ではなく、{斜張橋|しゃちょうきょう}です。'),
  ch('q4', 'inference', 'Vilken brotyp väljer man troligen för ett mycket långt avstånd?', ['En bro med kablar', 'En liten balkbro', 'En bro utan stöd', 'En bro av trä'],
     'För riktigt långa avstånd behövs kablar.', 'とても{長|なが}い{距離|きょり}には、ケーブルのある{橋|はし}が{必要|ひつよう}です。'),
  tf('q5', 'inference', 'Ett mitträcke gör att bilar inte kan krocka framifrån.', True,
     'Då kan bilar inte krocka framifrån, och antalet döda i trafiken har minskat mycket sedan de första vägarna byggdes.', '{中央分離柵|ちゅうおうぶんりさく}があれば、{正面衝突|しょうめんしょうとつ}は{起|お}こりません。')])
conv = ('Ni pratar om broar ni har sett eller åkt över.',
 ['Vilken är den längsta bro du har åkt över?', 'Vilken brotyp tycker du är vackrast? Varför?',
  'Finns det någon känd bro i din hemstad? Hur ser den ut?', 'Vad tycker du om mötesfria vägar? Har du kört på en?'])
fd(354, 'brotyper', 'Brotyper', '{橋|はし}の{種類|しゅるい}',
   'Lär dig förklara hur olika sorters broar bär tyngden och varför man väljer en viss brotyp för ett visst avstånd.',
   'いろいろな{種類|しゅるい}の{橋|はし}がどうやって{重|おも}さを{支|ささ}えるか、そしてなぜある{距離|きょり}にある{種類|しゅるい}の{橋|はし}を{選|えら}ぶのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['bro', 'byggteknik'])
