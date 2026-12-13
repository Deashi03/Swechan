import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Bara ett uppdrag till', [
 'Yuki har köpt ett nytt spel till datorn. Det har en öppen värld, så hon kan gå vart hon vill. Den första kvällen gör hon inga uppdrag alls. Hon går bara runt i spelvärlden med sin spelfigur och tittar på skogar, berg och små byar.',
 'I en by får hon sitt första uppdrag. Ett barn har försvunnit i skogen. Det är ett huvuduppdrag och hör till spelets berättelse. Men på vägen dit träffar hon en gammal man som har tappat sin hund. Det är ett sidouppdrag, och när hon hittar hunden får hon en karta av mannen.',
 'Kartan visar var en låda med guld ligger gömd i en grotta. Yuki går dit, men grottan är full av fiender, och längst in väntar en boss. Hon förlorar tre gånger.',
 'Som tur är kan man spara precis utanför grottan. Varje gång hon förlorar börjar hon om därifrån och kan försöka igen. Fjärde gången klarar hon bossen och tar guldet.',
 'Klockan är två på natten. Yuki sparar och stänger av. I gamla spel gick man från bana till bana, tänker hon. Här finns det alltid något mer att göra. Barnet i skogen får vänta till i morgon.'],
 [ch('q1', 'detail', 'Vad gör Yuki den första kvällen?', ['Hon går runt i spelvärlden', 'Hon gör alla huvuduppdrag', 'Hon letar efter guld', 'Hon spelar mot en boss'],
     'Hon går bara runt i spelvärlden med sin spelfigur och tittar på skogar, berg och små byar.', '{最初|さいしょ}の{夜|よる}は、キャラクターでゲームの{世界|せかい}を{歩|ある}き{回|まわ}って、{森|もり}や{山|やま}や{小|ちい}さな{村|むら}を{見|み}るだけでした。'),
  ch('q2', 'usage', 'Vilket uppdrag är ett sidouppdrag?', ['Att hitta mannens hund', 'Att hitta barnet i skogen', 'Att klara bossen', 'Att spara spelet'],
     'Det är ett sidouppdrag, och när hon hittar hunden får hon en karta av mannen.', '{犬|いぬ}を{探|さが}すのはやってもやらなくてもいいサブクエストで、{見|み}つけると{地図|ちず}がもらえます。'),
  ch('q3', 'inference', 'Varför kan Yuki försöka igen så snabbt?', ['Man kan spara utanför grottan', 'Bossen blir svagare varje gång', 'Hon har en karta', 'Hon börjar om från byn'],
     'Som tur är kan man spara precis utanför grottan.', '{洞窟|どうくつ}のすぐ{外|そと}でセーブできるので、そこからすぐにやり{直|なお}せます。'),
  tf('q4', 'detail', 'Yuki klarar bossen första gången.', False,
     'Hon förlorar tre gånger.', '{三回|さんかい}{負|ま}けて、{四回目|よんかいめ}に{勝|か}ちました。'),
  tf('q5', 'inference', 'Yuki har gjort klart huvuduppdraget när hon stänger av.', False,
     'Barnet i skogen får vänta till i morgon.', '{森|もり}の{子|こ}どもを{探|さが}すメインクエストは、まだ{終|お}わっていません。')])
conv = ('Ni berättar för varandra om ett spel, en film eller en bok med en spännande värld.',
 ['Tycker du om spel där man får gå vart man vill, eller vill du ha tydliga uppdrag?', 'Gör du alla sidouppdrag eller bara huvuduppdragen?',
  'Har du någon gång fastnat på en svår boss eller en svår bana?', 'Hur länge kan du spela innan du måste sluta?'])
vd(18, 'spelvarldar-och-uppdrag', 'Spelvärldar och uppdrag', 'ゲームの{世界|せかい}とクエスト',
   'Du lär dig att berätta vad som händer i ett spel: hur spelvärlden ser ut, vilka uppdrag man får och vad som väntar i slutet av en bana.',
   'ゲームの{中|なか}で{起|お}こることを{話|はな}せるようになります。ゲームの{世界|せかい}のようす、{与|あた}えられるクエスト、ステージの{最後|さいご}に{待|ま}っているものについて{話|はな}します。',
   'B1', reading, conv, tags=['spel', 'datorspel', 'fritid'])
