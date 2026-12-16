import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två sätt att värma ett hus', [
 'Att värma upp ett hus i Sverige kräver mycket energi. Många vill ha en inomhustemperatur på runt 21 grader, även när det är tjugo grader kallt ute. Två vanliga lösningar är värmepump och fjärrvärme.',
 'En värmepump flyttar värme från ett kallt ställe till ett varmt. Det kan låta konstigt, men det är samma sak som ett kylskåp gör, fast tvärtom. I rören går ett köldmedium som kokar redan vid mycket låga temperaturer. När det blir gas tar det upp värme utifrån, och när det trycks ihop lämnar det värmen inne i huset.',
 'En vanlig sort är en luftvärmepump. Den har en innedel på väggen i huset och en utedel med en fläkt utanför. Hur bra pumpen är visar värmefaktorn. En värmefaktor på tre betyder att pumpen ger tre gånger så mycket värme som den el den använder. När det är mycket kallt ute blir värmefaktorn lägre. En gammal utedel kan också bullra, och därför ska man tänka på var den ska stå, så att grannarna inte hör den för mycket.',
 'I städerna har många hus i stället fjärrvärme. Då värms vatten i ett stort värmeverk och skickas i rör under gatorna till husen. Värmeverken eldar ofta med flis, alltså små bitar av grenar och toppar från skogen. En annan viktig källa är avfallsförbränning, där sopor som inte kan återvinnas blir till värme.',
 'Oavsett system kan man själv hjälpa till. Om ett element är kallt längst upp har det ofta samlats luft i det. Då ska man lufta elementet, så att vattnet kan fylla det igen. Det tar bara några minuter och kan göra stor skillnad.'],
 [ch('q1', 'detail', 'Vad gör köldmediet när det blir gas?', ['Det tar upp värme utifrån', 'Det lämnar värmen inne i huset', 'Det fryser till is', 'Det går ut genom fläkten'],
     'När det blir gas tar det upp värme utifrån, och när det trycks ihop lämnar det värmen inne i huset.', 'ガスになるときに{外|そと}から{熱|ねつ}を{吸収|きゅうしゅう}し、{圧縮|あっしゅく}されると{家|いえ}の{中|なか}で{熱|ねつ}を{放出|ほうしゅつ}します。'),
  tf('q2', 'detail', 'En värmefaktor på tre betyder att pumpen använder tre gånger så mycket el som den ger värme.', False,
     'En värmefaktor på tre betyder att pumpen ger tre gånger så mycket värme som den el den använder.', '{成績係数|せいせきけいすう}が3というのは、{使|つか}う{電気|でんき}の3{倍|ばい}の{熱|ねつ}を{出|だ}すということです。'),
  ch('q3', 'usage', 'Vad ska man göra om ett element är kallt längst upp?', ['Lufta det', 'Värma upp det med en kamin', 'Byta köldmedium', 'Stänga av fläkten'],
     'Då ska man lufta elementet, så att vattnet kan fylla det igen.', 'そのときはラジエーターの{空気|くうき}を{抜|ぬ}いて、{水|みず}がまた{中|なか}を{満|み}たせるようにします。'),
  ch('q4', 'inference', 'Varför ska man tänka på var utedelen placeras?', ['Den kan störa grannarna med sitt ljud', 'Den måste stå nära värmeverket', 'Den behöver flis', 'Den fungerar bara i källaren'],
     'En gammal utedel kan också bullra, och därför ska man tänka på var den ska stå, så att grannarna inte hör den för mycket.', '{古|ふる}い{室外機|しつがいき}はうるさいことがあるので、{近所|きんじょ}の{人|ひと}の{迷惑|めいわく}にならないよう{置|お}き{場所|ばしょ}を{考|かんが}えるべきです。'),
  tf('q5', 'inference', 'Fjärrvärme kan bygga på sådant som annars skulle vara rester eller sopor.', True,
     'Värmeverken eldar ofta med flis, alltså små bitar av grenar och toppar från skogen.', '{熱供給|ねつきょうきゅう}プラントでは、{森|もり}の{枝|えだ}や{木|き}の{先|さき}を{細|こま}かくした{木|き}くずをよく{燃|も}やします。')])
conv = ('Ni pratar om hur man värmer hus och vilka val man har.',
 ['Vilken inomhustemperatur tycker du är skön?', 'Har du sett en värmepump eller ett värmeverk? Var?',
  'Vad tycker du om att man bränner sopor för att få värme?', 'Hur värms bostäder där du kommer ifrån?'])
fd(190, 'varmepump-eller-fjarrvarme', 'Värmepump eller fjärrvärme', 'ヒートポンプか{地域暖房|ちいきだんぼう}か',
   'Lär dig förklara hur en värmepump fungerar, vad fjärrvärme är och vad man själv kan göra för att få bättre värme hemma.',
   'ヒートポンプのしくみ、{地域暖房|ちいきだんぼう}とは{何|なに}か、そして{家|いえ}の{暖房|だんぼう}をよくするために{自分|じぶん}でできることを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'uppvärmning'])
