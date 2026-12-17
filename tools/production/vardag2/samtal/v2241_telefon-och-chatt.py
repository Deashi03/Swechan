import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Aiko ringer', [
 'Aiko tycker inte om att prata i telefon. Hon chattar hellre. I chatten kan hon redigera ett meddelande om hon har skrivit fel, och hon förstår det mesta av chattspråket. Men i Sverige måste man ofta ringa, till exempel till vården, banken och hyresvärden.',
 'I måndags skulle Aiko ringa sin hyresvärd. Först kom en röst: ”Var god dröj.” Till slut svarade en kvinna, som lovade att koppla vidare samtalet till rätt person. Men den personen var inte där. – Vi ringer tillbaka i morgon, sa kvinnan, och Aiko la på.',
 'På kvällen hade Aiko tre missade samtal. Ett var från ett okänt nummer. Hon trodde att det var en telefonförsäljare, så hon ringde inte upp. Ett annat var från hennes mamma i Japan.',
 'Aiko ringde sin mamma. Hela familjen satt runt bordet, och mamma hade henne på högtalare. Alla ville prata på en gång.',
 'Efteråt skickade hon ett meddelande till sin syster. Hon såg på läskvittot att systern hade läst det, men inget svar kom. Nu har Aiko bestämt sig: hon ska ringa oftare, även när det känns jobbigt.',
 ], [
  ch('q1', 'detail', 'Vad hörde Aiko först när hon ringde hyresvärden?', ['En röst som sa ”Var god dröj”', 'Hyresvärden själv', 'En telefonförsäljare', 'Sin mamma'],
     'Först kom en röst: ”Var god dröj.”', '{最初|さいしょ}に「{少々|しょうしょう}お{待|ま}ちください」という{声|こえ}が{聞|き}こえました。'),
  ch('q2', 'usage', 'Vad lovade kvinnan att göra med samtalet?', ['Koppla vidare det till rätt person', 'Lägga på direkt', 'Spela in det', 'Ringa Aikos mamma'],
     'Till slut svarade en kvinna, som lovade att koppla vidare samtalet till rätt person.', '{女性|じょせい}は、{電話|でんわ}を{担当|たんとう}の{人|ひと}につなぐと{約束|やくそく}しました。'),
  ch('q3', 'inference', 'Varför ringde Aiko inte upp det okända numret?', ['Hon trodde att det var en telefonförsäljare.', 'Hon hade inte tid.', 'Hennes mobil var trasig.', 'Hon kände inte till numret i Japan.'],
     'Hon trodde att det var en telefonförsäljare, så hon ringde inte upp.', '{電話|でんわ}セールスだと{思|おも}ったので、かけ{直|なお}しませんでした。'),
  tf('q4', 'inference', 'Aikos familj i Japan kunde höra henne under samtalet.', True,
     'Hela familjen satt runt bordet, och mamma hade henne på högtalare.', 'お{母|かあ}さんはスピーカーにしていたので、{家族|かぞく}みんなに{聞|き}こえました。'),
  tf('q5', 'detail', 'Systern hade inte läst Aikos meddelande.', False,
     'Hon såg på läskvittot att systern hade läst det, men inget svar kom.', '{既読|きどく}マークで、{妹|いもうと}がメッセージを{読|よ}んだことがわかりました。'),
 ])
conv = ('Ni pratar om att ringa och chatta, i Sverige och i Japan.',
 ['Ringer du hellre, eller chattar du? Varför?', 'Vad gör du när ett okänt nummer ringer?',
  'Vad tycker du om läskvitton?', 'Vilket chattspråk använder du med dina vänner?'])
v2(241, 'telefon-och-chatt', 'Telefon och chatt', '{電話|でんわ}とチャット',
   'Lär dig klara vanliga telefonsamtal till företag och myndigheter och prata om hur du chattar.',
   '{会社|かいしゃ}や{役所|やくしょ}へのよくある{電話|でんわ}ができるようになり、チャットの{使|つか}い{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kommunikation', 'telefon'])
