import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.mässhall.1', defSv='En stor byggnad eller ett stort rum där det hålls mässor.')
fix('s.raritet.1', defSv='En sak som är mycket sällsynt och som därför många vill ha.')
fix('s.stygn.2', defSv='Ett litet stygn som läkaren syr i huden för att stänga ett sår.',
    defJa='{医者|いしゃ}が{傷|きず}を{閉|と}じるために{皮膚|ひふ}を{縫|ぬ}う、{小|ちい}さなひと{針|はり}。')
reading = ('En lördag på samlarmässan', [
 'I mars är det samlarmässa i Västerås. Mia har väntat i flera veckor, och hela familjen åker dit. Redan klockan nio står besökarna i kö utanför mässhallen. Entrén kostar 80 kronor för vuxna, men barn går in gratis. Erik köper biljetter i kassan.',
 'Inne i hallen står över hundra utställare bakom långa bord. Utbudet är stort: frimärken, mynt, vykort, leksaker och samlarkort. Det är trängsel vid de populäraste borden. Mia rotar i en låda med kort för fem kronor styck och hittar tre kort som hon saknar.',
 'Aiko stannar vid ett bord där en samlare ställer ut japanska leksaker från 1960-talet. Han visar upp en raritet som inte är till salu: en robot i sin låda. På bordet bredvid köper Aiko en gammal duk med blommor, sydd för hand med små stygn. Många utställare tar inte kort, så Erik betalar kontant.',
 'Det bästa med en mässa är ändå människorna. Mia pratar länge med en flicka som samlar på samma serie. Här träffar man likasinnade, och ingen tycker att det är konstigt att kunna allt om gamla kort.',
 'På vägen hem ser de en skylt: bakluckeloppis på söndag. – Dit åker vi också, säger Mia. En loppis är mindre än en mässa, men man vet aldrig vad man hittar.'],
 [ch('q1', 'detail', 'Vad kostar entrén för barn?', ['Ingenting', '80 kronor', '40 kronor', 'Fem kronor'],
     'Entrén kostar 80 kronor för vuxna, men barn går in gratis.', '{大人|おとな}は80クローナですが、{子|こ}どもは{無料|むりょう}です。'),
  ch('q2', 'usage', 'Vad gör Mia när hon rotar i lådan med kort?', ['Hon letar bland många kort med händerna', 'Hon säljer sina gamla kort', 'Hon sätter prislappar på korten', 'Hon ställer ut sin samling'],
     'Mia rotar i en låda med kort för fem kronor styck och hittar tre kort som hon saknar.', '「rota」は、たくさんの{物|もの}の{中|なか}を{手|て}でかき{回|まわ}して{探|さが}すことです。'),
  ch('q3', 'detail', 'Varför betalar Erik kontant?', ['Många utställare tar inte kort', 'Entrén måste betalas kontant', 'Han har glömt sitt kort', 'Mia vill betala själv'],
     'Många utställare tar inte kort, så Erik betalar kontant.', 'カードが{使|つか}えない{出展者|しゅってんしゃ}が{多|おお}いからです。'),
  tf('q4', 'detail', 'Roboten som samlaren visar upp går att köpa.', False,
     'Han visar upp en raritet som inte är till salu: en robot i sin låda.', 'そのロボットは{珍品|ちんぴん}で、{売|う}り{物|もの}ではありません。'),
  tf('q5', 'inference', 'Mia tycker om att träffa andra som samlar på samma sak.', True,
     'Mia pratar länge med en flicka som samlar på samma serie.', 'ミアは{同|おな}じシリーズを{集|あつ}めている{女|おんな}の{子|こ}と{長|なが}く{話|はな}しました。')])
conv = ('Ni pratar om mässor och loppisar för samlare.',
 ['Har du varit på en mässa eller en stor loppis? Vad fanns det där?', 'Vad skulle du själv ställa ut på en samlarmässa?',
  'I Japan finns stora mässor för serier och spel. Hur skiljer de sig från en svensk samlarmässa, tror du?', 'Var träffar du likasinnade?'])
v3(250, 'samlarmassor', 'Samlarmässor', 'コレクターズフェア',
   'Lär dig berätta om ett besök på en samlarmässa eller en loppis: hur man hittar bland borden, letar efter något speciellt och betalar, och varför det är roligt att träffa andra samlare.',
   'コレクターズフェアやフリーマーケットに{行|い}ったことを{話|はな}せるようになります。テーブルの{間|あいだ}の{回|まわ}り{方|かた}、{特別|とくべつ}な{物|もの}の{探|さが}し{方|かた}、{支払|しはら}い、そしてほかの{収集家|しゅうしゅうか}に{会|あ}う{楽|たの}しさです。',
   'B1', reading, conv, tags=['hobby', 'samlande', 'mässa'])
