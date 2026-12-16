import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hårda, lätta och starka material', [
 'Metaller och trä är inte de enda material som ingenjörer använder. Två andra viktiga grupper är keramer och kompositmaterial.',
 'En keram är ett hårt material som görs av lera eller andra ämnen som bränns vid mycket hög temperatur. Keramer tål värme och rostar inte. Därför används de i motorer, i knivar och i ytan på en spishäll. I köket har många en eldfast form av keramik eller glas, som man kan laga mat i inne i ugnen.',
 'Glas görs till största delen av sand som smälts vid hög värme. Vanligt glas har en svaghet: det splittras lätt i stora, vassa skärvor. Därför används härdat glas i duschväggar, glasdörrar och bilarnas sidorutor. Det har värmts upp och kylts snabbt och är flera gånger starkare än vanligt glas. Om det ändå går sönder blir det små runda bitar som inte skär.',
 'Ett kompositmaterial består av två eller flera material som tillsammans blir bättre än vart och ett för sig. Tunna trådar ger styrka, och harts, ett klibbigt ämne som blir hårt, håller ihop dem. Glasfiber har trådar av glas och är vanligt i båtar, eftersom det inte rostar och är lätt att laga. Kolfiber har trådar av kol. Det är ännu lättare och starkare, men också mycket dyrare.',
 'Det som gör kolfiber så bra är att det är både lätt och styvt. En ram till en cykel av kolfiber böjer sig nästan inte när man trampar, och ändå väger hela cykeln bara några kilo. Därför byggs även flygplan i dag allt mer av kompositmaterial i stället för metall.'],
 [ch('q1', 'detail', 'Vad görs glas till största delen av?', ['Sand', 'Lera', 'Kol', 'Harts'],
     'Glas görs till största delen av sand som smälts vid hög värme.', 'ガラスは、おもに{高温|こうおん}で{溶|と}かした{砂|すな}から{作|つく}られます。'),
  tf('q2', 'detail', 'Härdat glas går sönder i stora, vassa skärvor.', False,
     'Om det ändå går sönder blir det små runda bitar som inte skär.', 'それでも{割|わ}れた{場合|ばあい}は、{手|て}を{切|き}らない{小|ちい}さな{丸|まる}い{粒|つぶ}になります。'),
  ch('q3', 'usage', 'Vilken sorts form kan man laga mat i inne i ugnen?', ['En eldfast form', 'En styv form', 'En splittrad form', 'En härdad form'],
     'I köket har många en eldfast form av keramik eller glas, som man kan laga mat i inne i ugnen.', '{台所|だいどころ}には、オーブンの{中|なか}で{料理|りょうり}ができる、{陶器|とうき}やガラスの{耐熱|たいねつ}{皿|ざら}がある{家|いえ}が{多|おお}いです。'),
  ch('q4', 'inference', 'Varför är glasfiber vanligt i båtar?', ['Det rostar inte och är lätt att laga', 'Det är lättare än kolfiber', 'Det tål mycket hög värme', 'Det är gjort av lera'],
     'Glasfiber har trådar av glas och är vanligt i båtar, eftersom det inte rostar och är lätt att laga.', 'ガラス{繊維|せんい}はガラスの{糸|いと}でできていて、さびず、{修理|しゅうり}もしやすいので、ボートによく{使|つか}われます。'),
  tf('q5', 'inference', 'I ett kompositmaterial har varje del en egen uppgift.', True,
     'Tunna trådar ger styrka, och harts, ett klibbigt ämne som blir hårt, håller ihop dem.', '{細|ほそ}い{糸|いと}が{強|つよ}さを{与|あた}え、{固|かた}まるとかたくなるねばねばした{樹脂|じゅし}がそれをまとめます。')])
conv = ('Ni pratar om material i vardagen och i tekniken.',
 ['Vilka saker av glas eller keramik använder du varje dag?', 'Har du sett härdat glas gå sönder? Hur såg det ut?',
  'Skulle du betala mycket mer för en cykel av kolfiber? Varför?', 'Vilket material tror du att man kommer att använda mer i framtiden?'])
fd(242, 'keramer-glas-och-kompositmaterial', 'Keramer, glas och kompositmaterial', 'セラミックス、ガラス、{複合材料|ふくごうざいりょう}',
   'Lär dig förklara vad keramer, glas och kompositmaterial är och varför de används till olika saker.',
   'セラミックス、ガラス、{複合材料|ふくごうざいりょう}とは{何|なに}か、そしてそれぞれがなぜいろいろな{用途|ようと}に{使|つか}われるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'material'])
