import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sikta.2', defSv='Skaka mjöl genom något med många små hål, så att det blir fint.', defJa='{小|ちい}さな{穴|あな}がたくさんある{道具|どうぐ}に{粉|こな}を{通|とお}して、{細|こま}かくする。')
fix('s.sikta.1', examples=[{'sv': 'Soldaten siktade mot målet.', 'ja': '{兵士|へいし}は{的|まと}を{狙|ねら}いました。'}])
fix('s.mousse.1', defSv='En mjuk dessert med mycket luft i, av till exempel choklad och vispgrädde.', defJa='チョコレートや{泡立|あわだ}てた{生|なま}クリームなどで{作|つく}る、{空気|くうき}をたくさん{含|ふく}んだやわらかいデザート。')

reading = ('En tårta till Erik', [
 'I morgon fyller Erik år, och Aiko och Mia ska göra dessert. De har bestämt sig för en tårta med mousse av choklad. – I Japan är tårtan ofta en lätt sockerkaka med grädde och jordgubbar, säger Aiko. Den här blir mycket tyngre!',
 'Först bakar de tårtbottnen. Mia siktar mjölet i en skål, och Aiko vispar ägg och socker tills det blir vitt och fullt av luft. Sedan ska de vända ner mjölet försiktigt, så att luften stannar kvar. De häller smeten i en springform och gräddar den.',
 'Under tiden smälter Aiko chokladen i vattenbad, så att den inte blir bränd. Mia lägger gelatinet i kallt vatten. Gelatinet gör att moussen stelnar i kylskåpet. Av äggvitorna som blir över gör de små maränger.',
 'Nästa morgon tar de bort ringen på springformen. Mia spritsar små toppar av grädde runt kanten och siktar lite florsocker över. – Den ser ut som en bakelse från konditoriet, fast större, säger hon stolt.',
 'Erik blir glad, men han har en fråga. – Var är kladdkakan? Mia skrattar. Kladdkaka är pappas favorit. – Den bakar vi nästa vecka, lovar Aiko. Mia vill också baka småkakor med rosa glasyr.',
 ], [
 ch('q1', 'detail', 'Vad ska Aiko och Mia göra till Eriks födelsedag?', ['En tårta med mousse av choklad', 'En kladdkaka', 'En sockerkaka med jordgubbar', 'Bullar med glasyr'],
    'De har bestämt sig för en tårta med mousse av choklad.', 'チョコレートムースのケーキを{作|つく}ります。'),
 ch('q2', 'cause', 'Varför vänder de ner mjölet försiktigt?', ['Så att luften stannar kvar', 'Så att mjölet inte tar slut', 'Så att skålen inte går sönder', 'Så att äggen blir varma'],
    'Sedan ska de vända ner mjölet försiktigt, så att luften stannar kvar.', '{空気|くうき}がぬけないようにするためです。'),
 ch('q3', 'usage', 'Vad gör gelatinet?', ['Det gör att moussen stelnar', 'Det gör moussen sötare', 'Det ger chokladen färg', 'Det får tårtbottnen att jäsa'],
    'Gelatinet gör att moussen stelnar i kylskåpet.', 'ゼラチンはムースを{固|かた}めます。'),
 tf('q4', 'detail', 'Aiko smälter chokladen direkt i en kastrull på spisen.', False,
    'Under tiden smälter Aiko chokladen i vattenbad, så att den inte blir bränd.', 'チョコレートは{湯|ゆ}せんで{溶|と}かします。'),
 tf('q5', 'inference', 'Erik tycker mycket om kladdkaka.', True,
    'Kladdkaka är pappas favorit.', 'クラッドカーカはエリックの{大好物|だいこうぶつ}です。'),
 ])
conv = ('Ni planerar en dessert till en fest och pratar om vad ni kan baka.',
 ['Vilken dessert bakar du helst?', 'Hur ser en födelsedagstårta ut i Japan och i Sverige?', 'Har du provat att spritsa grädde eller göra mousse? Hur gick det?', 'Vilka japanska sötsaker skulle du vilja bjuda svenska vänner på?'])
v3(137, 'dessertbakning', 'Dessertbakning', 'デザート{作|づく}り',
   'Hur man talar om att baka tårtor och andra desserter: formarna, stegen i receptet och det sista arbetet med att göra desserten fin. Du lär dig följa ett dessertrecept och berätta vad du har bakat.',
   'ケーキなどのデザートを{作|つく}ることについて{話|はな}すしかたを{学|まな}びます。{型|かた}、レシピの{手順|てじゅん}、そして{最後|さいご}の{飾|かざ}りつけ。デザートのレシピを{読|よ}んだり、{自分|じぶん}が{作|つく}ったものについて{話|はな}したりできるようになります。',
   'B1', reading, conv, tags=['mat', 'hobby', 'bakning', 'dessert'])
