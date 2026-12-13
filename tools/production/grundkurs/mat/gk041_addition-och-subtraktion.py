import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# överstiga/understiga: utan gräns, kostnaden, mätningar
fix('s.överstiga.1', defSv='Bli eller vara mer än ett visst tal.', defJa='ある{数|かず}より{多|おお}くなる、または{多|おお}い。',
    explanation={'sv': 'Överstiga betyder att vara mer än något. Man använder ordet mest när det finns ett högsta tal som man inte får gå över: ett pris, en hastighet eller en temperatur. Ordet är lite formellt och vanligt i regler och nyheter. I vardagen säger man oftare ”mer än” eller ”över”.',
                 'ja': '「överstiga」は、ある{数|かず}より{多|おお}くなることです。{値段|ねだん}、{速度|そくど}、{温度|おんど}など、{越|こ}えてはいけない{上限|じょうげん}があるときによく{使|つか}います。{少|すこ}しかたい{言葉|ことば}で、{規則|きそく}やニュースによく{出|で}てきます。ふだんは「mer än」や「över」とよく{言|い}います。'},
    frame={'subject': 'Priset', 'complement': '500 kronor'})
fix('s.understiga.1', defSv='Bli eller vara mindre än ett visst tal.', defJa='ある{数|かず}より{少|すく}なくなる、または{少|すく}ない。',
    explanation={'sv': 'Understiga betyder att vara mindre än något, och är motsatsen till överstiga. Ordet är formellt och används mest i texter om regler, priser och temperaturer. I vardagen säger man oftare ”mindre än” eller ”under”.',
                 'ja': '「understiga」は、ある{数|かず}より{少|すく}なくなることで、「överstiga」の{反対|はんたい}です。かたい{言葉|ことば}で、{規則|きそく}や{値段|ねだん}、{気温|きおん}についての{文章|ぶんしょう}でよく{使|つか}います。ふだんは「mindre än」や「under」とよく{言|い}います。'},
    frame={'subject': 'Temperaturen', 'complement': 'noll grader'})
fix('s.tiopotens.1', explanation={
    'sv': 'En tiopotens är ett tal som 10, 100, 1 000 eller 10 000. Varje tiopotens är tio gånger så stor som den förra. Tiopotenser hjälper oss att förstå storleksordningen hos tal: en miljon har sex nollor.',
    'ja': '10、100、1000、10000のような{数|かず}を「tiopotens（10の{累乗|るいじょう}）」と{言|い}います。{次|つぎ}の{数|かず}はいつも{前|まえ}の{数|かず}の10{倍|ばい}です。{数|かず}の{大|おお}きさ（{桁|けた}）を{理解|りかい}するのに{役立|やくだ}ちます。100{万|まん}には0が6つあります。'})
fix('s.addition.1', explanation={
    'sv': 'Addition är räknesättet plus: man lägger ihop tal. 3 + 4 = 7 är en addition, och 7 är svaret. Ordningen spelar ingen roll: 4 + 3 blir också 7.',
    'ja': '{足|た}し{算|ざん}は「プラス」の{計算|けいさん}で、{数|かず}を{足|た}します。3 + 4 = 7は{足|た}し{算|ざん}で、7が{答|こた}えです。{順番|じゅんばん}を{変|か}えても{答|こた}えは{同|おな}じで、4 + 3も7です。'})
# s.sammanlagt.1 (från m.antal-och-ordningstal): utan totalt och summa
fix('s.sammanlagt.1', explanation={
    'sv': 'Sammanlagt används när man lägger ihop flera tal eller mängder: Vi var sammanlagt tolv personer. Ordet kan stå först i meningen eller före talet.',
    'ja': 'sammanlagt は、いくつかの{数|かず}や{量|りょう}を{足|た}すときに{使|つか}います：「{私|わたし}たちは{合計|ごうけい}で12{人|にん}でした」。{文|ぶん}の{最初|さいしょ}にも、{数|かず}の{前|まえ}にも{置|お}けます。'})
# s.dra-ifrån.2 och .3: utan backen och gardin
fix('s.dra-ifrån.2', examples=[{'sv': 'Hon drog ifrån i slutet av loppet.', 'ja': '{彼女|かのじょ}はレースの{最後|さいご}で{引|ひ}き{離|はな}しました。'}])
fix('s.dra-ifrån.3', defSv='Dra tyget framför ett fönster åt sidan så att det blir ljust.', defJa='{窓|まど}の{前|まえ}の{布|ぬの}（カーテン）を{横|よこ}に{引|ひ}いて、{明|あか}るくする。',
    examples=[{'sv': 'Kan du dra ifrån, så att det blir ljust i rummet?', 'ja': 'カーテンを{開|あ}けて、{部屋|へや}を{明|あか}るくしてくれる？'}])
reading = ('Addition och subtraktion', [
 'Det finns fyra räknesätt: plus, minus, gånger och delat med. Den här texten handlar om de två första. Addition betyder att man lägger ihop tal. I 3 + 4 = 7 lägger man ihop 3 och 4, och svaret är 7. I en addition spelar ordningen ingen roll: 4 + 3 blir också 7.',
 'Subtraktion betyder att man drar ifrån ett tal från ett annat. I 9 − 5 = 4 drar man ifrån 5 från 9. Svaret i en subtraktion kallas differensen. Differensen mellan 9 och 5 är alltså 4. Här spelar ordningen roll: 5 − 9 är inte 4, utan −4.',
 'Med tiopotenser, alltså 10, 100, 1 000 och så vidare, är det lätt att räkna i huvudet. Om man lägger ihop 467 och 100, ändras bara siffran för hundratal, och svaret blir 567. Om man ska lägga ihop 38 och 27, kan man först lägga ihop 38 och 30. Det blir 68. Sedan drar man ifrån 3, eftersom 30 är 3 mer än 27. Svaret blir 65.',
 'Kenji och Sara handlar mat. Kenji betalar 120 kronor och Sara betalar 85 kronor. Sammanlagt betalar de 205 kronor. Differensen mellan 120 och 85 är 35, så Kenji betalar 35 kronor mer än Sara.',
 'Orden överstiga och understiga är vanliga i regler och nyheter. De betyder ungefär mer än och mindre än. Kenji och Sara ville inte betala mer än 200 kronor, men maten översteg 200 kronor med 5 kronor. Och när temperaturen understiger noll grader, blir det minusgrader.'],
 [ch('q1', 'detail', 'Vad kallas svaret i en subtraktion?', ['Differens', 'Addition', 'Tiopotens', 'Räknesätt'],
     'Svaret i en subtraktion kallas differensen.', '{引|ひ}き{算|ざん}の{答|こた}えは「differens（{差|さ}）」と{言|い}います。'),
  tf('q2', 'detail', 'I en addition spelar ordningen ingen roll.', True,
     'I en addition spelar ordningen ingen roll: 4 + 3 blir också 7.', '{足|た}し{算|ざん}では、{順番|じゅんばん}を{変|か}えても{答|こた}えは{同|おな}じです。'),
  ch('q3', 'inference', 'Hur mycket hade Kenji och Sara betalat sammanlagt, om Sara hade köpt något för 10 kronor till?', ['215 kronor', '205 kronor', '195 kronor', '130 kronor'],
     'Sammanlagt betalar de 205 kronor.', '{合計|ごうけい}は205クローナなので、さらに10クローナ{足|た}すと215クローナです。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Om priset … 200 kronor, är det för dyrt för oss.”', ['överstiger', 'understiger', 'lägger ihop', 'drar ifrån'],
     'De betyder ungefär mer än och mindre än.', '「överstiga」は「〜より{多|おお}い」という{意味|いみ}なので、200クローナを{超|こ}えると{高|たか}すぎます。'),
  tf('q5', 'inference', '5 − 9 och 9 − 5 har samma svar.', False,
     'Här spelar ordningen roll: 5 − 9 är inte 4, utan −4.', '{引|ひ}き{算|ざん}では{順番|じゅんばん}が{大切|たいせつ}です。9 − 5は4ですが、5 − 9は−4です。')])
conv = ('Ni pratar om att räkna i huvudet i vardagen, till exempel när man handlar.',
 ['Hur räknar du i huvudet när du lägger ihop två priser?', 'Lärde du dig andra sätt att räkna i Japan än i Sverige?',
  'När räknar du ut en differens i vardagen, till exempel mellan två priser eller två tider?', 'Vilka regler känner du till där något inte får överstiga ett visst tal?'])
gk(41, 'addition-och-subtraktion', 'Addition och subtraktion', '{足|た}し{算|ざん}と{引|ひ}き{算|ざん}',
   'Lär dig förklara de två första räknesätten med rätt ord, räkna smart i huvudet och beskriva när ett tal är mer eller mindre än ett annat.',
   '{最初|さいしょ}の2つの{計算|けいさん}を{正|ただ}しい{言葉|ことば}で{説明|せつめい}し、{工夫|くふう}して{暗算|あんざん}し、ある{数|かず}がほかの{数|かず}より{多|おお}いか{少|すく}ないかを{表|あらわ}せるようになります。',
   'B1', reading, conv, tags=['matematik', 'räkning'])
