import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.utbytesprogram.1', defSv='Ett avtal mellan skolor eller länder som gör att studenter, elever eller lärare kan studera eller arbeta i varandras länder.',
    defJa='{学生|がくせい}・{生徒|せいと}・{教員|きょういん}がお{互|たが}いの{国|くに}で{学|まな}んだり{働|はたら}いたりできるようにする、{学校|がっこう}や{国|くに}の{間|あいだ}の{取|と}り{決|き}め。')

reading = ('Ett år i Japan', [
 'Sara läser japanska på universitetet i Lund och drömmer om att studera i Japan. Universitetet har flera partneruniversitet där, och varje år kan några studenter åka dit som utbytesstudenter.',
 'För att få en plats måste Sara skicka in en ansökan före sista ansökningsdag. Till ansökan ska hon bifoga ett motiveringsbrev och ett rekommendationsbrev från en lärare. Det är meriterande om man har varit aktiv i studentlivet. I år finns det tre platser och tjugo sökande.',
 'I april får Sara ett mejl: hon har fått en plats! Hon söker också ett stipendium från en stiftelse, och hennes ansökan blir beviljad. Ett stipendium behöver hon inte betala tillbaka. Hon får dessutom ett resebidrag från universitetet. Studiemedlet från CSN kan hon behålla, eftersom hon fortsätter att studera.',
 'Saras termin i Japan börjar i september. Först går hon en språkkurs i fyra veckor. Hon bor hos en värdfamilj som lär henne att laga japansk mat. På universitetet träffar hon utbytesstudenter från hela världen.',
 'Stipendier finns inte bara för studenter på universitetet. En ung snickare kan få ett stipendium för att arbeta en tid i Tyskland, där många hantverkare har ett mästarbrev. Resan ordnas ofta i samarbete med en yrkesskola. Många hantverk är bristyrken i Sverige, och därför vill flera stiftelser hjälpa unga hantverkare att lära sig mer.',
 'Många studenter i Europa åker utomlands genom EU:s utbytesprogram Erasmus+. – Att vara stipendiat har förändrat mitt liv, skriver Sara i sin rapport efteråt.',
 ], [
 ch('q1', 'detail', 'Vad måste Sara bifoga till sin ansökan?', ['Ett motiveringsbrev och ett rekommendationsbrev', 'Ett pass och en biljett', 'Ett CV och ett betyg från gymnasiet', 'En karta och ett foto'],
    'Till ansökan ska hon bifoga ett motiveringsbrev och ett rekommendationsbrev från en lärare.',
    '{志望動機書|しぼうどうきしょ}と{推薦状|すいせんじょう}です。', correct=2),
 ch('q2', 'detail', 'Hur många sökande finns det i år?', ['Tjugo', 'Tre', 'Fyra', 'Hundra'],
    'I år finns det tre platser och tjugo sökande.',
    '20{人|にん}です。', correct=3),
 ch('q3', 'usage', 'Vad betyder det att ansökan blir beviljad?', ['Att Sara får det hon har sökt', 'Att Sara måste skriva en ny ansökan', 'Att ansökan kommer bort', 'Att Sara får vänta ett år'],
    'Hon söker också ett stipendium från en stiftelse, och hennes ansökan blir beviljad.',
    '{申請|しんせい}が{認|みと}められたということです。', correct=3),
 tf('q4', 'detail', 'Sara bor hos en värdfamilj i Japan.', True,
    'Hon bor hos en värdfamilj som lär henne att laga japansk mat.',
    'ホストファミリーの{家|いえ}に{住|す}んでいます。'),
 tf('q5', 'inference', 'Sara måste betala tillbaka stipendiet.', False,
    'Ett stipendium behöver hon inte betala tillbaka.',
    '{奨学金|しょうがくきん}は{返|かえ}す{必要|ひつよう}がありません。'),
 ])
conv = ('Ni pratar om stipendier och utbytesstudier.', ['Har du varit utbytesstudent eller känner du någon som har varit det?', 'Vilket land skulle du vilja åka till som utbytesstudent?', 'Vad skulle du skriva i ett motiveringsbrev?', 'Skulle du vilja bo hos en värdfamilj? Varför eller varför inte?'])
fo(205, 'stipendier-och-utbyten', 'Stipendier och utbyten', '{奨学金|しょうがくきん}と{交換留学|こうかんりゅうがく}',
   'Du lär dig hur man söker en plats som utbytesstudent eller ett stipendium, vad en ansökan brukar innehålla och hur en termin utomlands kan se ut, både för studenter och för unga hantverkare.',
   '{交換留学生|こうかんりゅうがくせい}の{枠|わく}や{奨学金|しょうがくきん}に{応募|おうぼ}する{方法|ほうほう}、{応募書類|おうぼしょるい}にふつう{何|なに}を{入|い}れるか、そして{学生|がくせい}や{若|わか}い{職人|しょくにん}にとって{海外|かいがい}での{一学期|いちがっき}がどんなものかを{学|まな}びます。',
   'B1', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[{'text': 'Svenska universitet har avtal med partneruniversitet, och utbytesstudenter betalar ingen studieavgift vid partneruniversitetet.', 'source': 'Universitets- och högskolerådet (UHR)', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Studiemedel kan beviljas för studier utomlands, även under en utbytestermin.', 'source': 'CSN', 'checked': '2026-12-03', 'recheck': 'årligen'}, {'text': 'Erasmus+ är EU:s program för utbildning, ungdom och idrott och har gett miljontals människor möjlighet att studera eller arbeta i ett annat land.', 'source': 'Europeiska kommissionen', 'checked': '2026-12-03', 'recheck': 'årligen'}])
