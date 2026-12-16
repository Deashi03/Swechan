import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.metamorfos.1',
    defSv='När ett djur ändrar form helt under sitt liv, till exempel när en groda eller en fjäril växer upp.',
    defJa='カエルやチョウが{育|そだ}つときのように、{動物|どうぶつ}が{一生|いっしょう}の{間|あいだ}に{姿|すがた}をすっかり{変|か}えること。',
    examples=[{'sv': 'Fjärilar och skalbaggar går igenom en metamorfos.', 'ja': 'チョウや{甲虫|こうちゅう}は{変態|へんたい}をします。'},
              {'sv': 'Under metamorfosen byggs djurets kropp om helt.', 'ja': '{変態|へんたい}の{間|あいだ}に、{動物|どうぶつ}の{体|からだ}はすっかり{作|つく}り{変|か}えられます。'}],
    explanation={'sv': 'Metamorfos betyder att ett djur ändrar form helt under sitt liv. Ett känt fall är grodan: ur grodrommen kommer små djur som simmar som fiskar, och sedan får de ben och blir grodor. Också fjärilar går igenom en metamorfos. Ordet kommer från grekiska och betyder förvandling. I vardagen säger man oftare förvandling.',
                 'ja': '「metamorfos」は、{動物|どうぶつ}が{一生|いっしょう}の{間|あいだ}に{姿|すがた}をすっかり{変|か}えることです。よく{知|し}られた{例|れい}はカエルです。カエルの{卵|たまご}から{魚|さかな}のように{泳|およ}ぐ{小|ちい}さな{動物|どうぶつ}が{生|う}まれ、やがて{足|あし}が{生|は}えてカエルになります。チョウも{変態|へんたい}をします。ギリシャ{語|ご}から{来|き}た{言葉|ことば}で「{変身|へんしん}」という{意味|いみ}です。ふだんは「förvandling」とよく{言|い}います。'})
reading = ('Livscykler och näringens kretslopp', [
 'Alla djur och växter har en livscykel. Den börjar med ett ägg eller ett frö och slutar med en vuxen organism som själv får ungar eller frön. Sedan börjar cykeln om igen. Hos många djur ser ungarna ut som små vuxna, men hos andra ändrar kroppen form helt. Det kallas metamorfos.',
 'Grodan är ett bra exempel. På våren lägger grodhonan sin grodrom i vattnet. Äggläggningen sker ofta på samma plats år efter år. Ur äggen kommer små djur som simmar som fiskar och andas i vattnet. Efter några veckor får de ben och lungor och kan gå upp på land.',
 'Fjärilen går igenom fyra stadier. Ur ägget kommer en larv som äter blad och växer snabbt. Sedan blir larven en puppa. Puppan ligger stilla i ett hårt skal, men inne i den byggs kroppen om. Till slut kommer en vuxen fjäril ut.',
 'När djur och växter dör, bryts de ner, och deras ämnen går tillbaka till naturen. Kolets kretslopp är ett exempel: växter tar koldioxid från luften, djur äter växterna, och när de andas eller bryts ner, går kolet tillbaka till luften.',
 'På en gård ger man växterna växtnäring, till exempel stallgödsel från kor och hästar. Men om det regnar mycket kan vattnet skölja bort näringen ur jorden. Det kallas urlakning. Då hamnar näringen i sjöar och vattendrag i stället för i växterna.'],
 [ch('q1', 'detail', 'Var lägger grodhonan sin grodrom?', ['I vattnet', 'På land', 'I ett träd', 'Under en sten i skogen'],
     'På våren lägger grodhonan sin grodrom i vattnet.', '{春|はる}になると、カエルの{雌|めす}は{水|みず}の{中|なか}に{卵|たまご}を{産|う}みます。'),
  ch('q2', 'detail', 'Vad händer inne i puppan?', ['Kroppen byggs om', 'Larven äter blad', 'Fjärilen lägger ägg', 'Kolet går tillbaka till luften'],
     'Puppan ligger stilla i ett hårt skal, men inne i den byggs kroppen om.', 'さなぎは{固|かた}い{殻|から}の{中|なか}でじっとしていますが、{中|なか}では{体|からだ}が{作|つく}り{変|か}えられています。'),
  tf('q3', 'inference', 'En fjäril går igenom en metamorfos.', True,
     'Hos många djur ser ungarna ut som små vuxna, men hos andra ändrar kroppen form helt.', 'チョウは{卵|たまご}、{幼虫|ようちゅう}、さなぎを{経|へ}て{姿|すがた}をすっかり{変|か}えるので、{変態|へんたい}をする{動物|どうぶつ}です。'),
  ch('q4', 'usage', 'Vad kallas det när regnvatten sköljer bort näring ur jorden?', ['Urlakning', 'Äggläggning', 'Stallgödsel', 'Livscykel'],
     'Men om det regnar mycket kan vattnet skölja bort näringen ur jorden. Det kallas urlakning.', '{雨|あめ}の{水|みず}が{土|つち}から{養分|ようぶん}を{洗|あら}い{流|なが}すことを「urlakning（{溶脱|ようだつ}）」と{言|い}います。'),
  tf('q5', 'detail', 'I kolets kretslopp går kolet aldrig tillbaka till luften.', False,
     'Kolets kretslopp är ett exempel: växter tar koldioxid från luften, djur äter växterna, och när de andas eller bryts ner, går kolet tillbaka till luften.', '{動物|どうぶつ}が{呼吸|こきゅう}したり、{分解|ぶんかい}されたりすると、{炭素|たんそ}は{空気|くうき}に{戻|もど}ります。')])
conv = ('Ni pratar om djurs och växters liv och om näringen i naturen.',
 ['Har du sett grodrom eller en puppa i naturen?', 'Vilket djur tycker du har den mest spännande livscykeln?',
  'Är det bra eller dåligt att använda stallgödsel på åkrarna? Varför?', 'Hur kan man göra så att mindre näring rinner ut i sjöarna?'])
fd(473, 'livscykler-och-kretslopp', 'Livscykler och näringens kretslopp', '{生活環|せいかつかん}と{養分|ようぶん}の{循環|じゅんかん}',
   'Lär dig beskriva hur djur och växter går från ägg eller frö till vuxna, och hur näring och kol går runt i naturen.',
   '{動物|どうぶつ}や{植物|しょくぶつ}が{卵|たまご}や{種|たね}から{大人|おとな}になるまでの{過程|かてい}と、{養分|ようぶん}や{炭素|たんそ}が{自然|しぜん}の{中|なか}をどう{循環|じゅんかん}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])
