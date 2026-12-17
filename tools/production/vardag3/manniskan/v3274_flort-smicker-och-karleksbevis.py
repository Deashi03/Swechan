import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Fyrtio år tillsammans', [
 'I lördags firade Ingrid och Lars att de har varit gifta i fyrtio år. Barnen och barnbarnen kom på middag, och alla ville höra hur de träffades.',
 '– Det var på en dans 1985, berättade Ingrid. Jag märkte direkt att Lars hade ett gott öga till mig. Han flirtade hela kvällen och sa att jag var den finaste flickan i hela stan. – Det var inte smicker, sa Lars. Det var sant!',
 'Efter dansen skrev Lars ett kärleksbrev till Ingrid. Hon har det kvar i en låda. – Först trodde jag att det bara var en flört, sa hon. Men han skrev ett nytt brev varje vecka i ett halvår.',
 'Barnbarnet Elin frågade vad som är hemligheten bakom ett långt äktenskap. – Man måste förstå varandras kärleksspråk, sa Ingrid. Mitt är ord. Jag vill höra att han tycker om mig. Lars visar sin kärlek genom att göra saker. Han pysslar om mig när jag är sjuk och masserar mina axlar på kvällen.',
 '– Och du smickrar mig fortfarande ibland, sa Ingrid och log. Lars tog fram en liten ask. I den låg ett nytt kärleksbrev, det första på trettio år. Alla klappade händerna. Det var ett fint kärleksbevis.',
 ], [
  ch('q1', 'detail', 'Var träffades Ingrid och Lars?', ['På en dans', 'På jobbet', 'I skolan', 'På ett tåg'],
     '– Det var på en dans 1985, berättade Ingrid.', '1985{年|ねん}のダンスパーティーで{出会|であ}いました。'),
  tf('q2', 'detail', 'Lars skrev ett kärleksbrev till Ingrid efter dansen.', True,
     'Efter dansen skrev Lars ett kärleksbrev till Ingrid.', 'ダンスの{後|あと}、ラーシュはイングリッドにラブレターを{書|か}きました。'),
  ch('q3', 'usage', 'Vad menar Lars med att det inte var smicker?', ['Att han verkligen menade det han sa', 'Att han skämtade', 'Att han ville ha något av Ingrid', 'Att han inte kom ihåg det'],
     '– Det var inte smicker, sa Lars.', 'お{世辞|せじ}ではなく、{本当|ほんとう}にそう{思|おも}っていた、という{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad är Ingrids kärleksspråk?', ['Ord', 'Presenter', 'Hjälp hemma', 'Resor'],
     'Mitt är ord.', 'イングリッドの{愛情表現|あいじょうひょうげん}は{言葉|ことば}です。'),
  tf('q5', 'inference', 'Lars har skrivit många kärleksbrev de senaste åren.', False,
     'I den låg ett nytt kärleksbrev, det första på trettio år.', 'ラブレターは30{年|ねん}ぶりでした。'),
 ])
conv = ('Ni pratar om kärlek och om hur man visar att man tycker om någon.',
 ['Hur visar du att du tycker om någon?', 'Vilket kärleksspråk har du, tror du?', 'Har du skrivit eller fått ett kärleksbrev?', 'Hur flirtar man i Japan och i Sverige?'])
v3(274, 'flort-smicker-och-karleksbevis', 'Flört, smicker och kärleksbevis', 'いちゃつき、お{世辞|せじ}、{愛|あい}の{証|あかし}',
   'Lär dig prata om hur man visar att man tycker om någon, från den första flörten till omtanke i ett långt förhållande.',
   '{最初|さいしょ}のいちゃつきから{長|なが}い{関係|かんけい}での{思|おも}いやりまで、{誰|だれ}かを{好|す}きだという{気持|きも}ちをどう{表|あらわ}すかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kärlek', 'relationer', 'människan'])
