import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.bryta-ihop.1', examples=[
    {'sv': 'Hon bröt ihop när hon fick veta att hennes pappa var sjuk.', 'ja': '{彼女|かのじょ}はお{父|とう}さんが{病気|びょうき}だと{知|し}って{泣|な}き{崩|くず}れました。'},
    {'sv': 'Jag var nära att bryta ihop när jag läste brevet.', 'ja': '{手紙|てがみ}を{読|よ}んだとき、{私|わたし}は{泣|な}き{崩|くず}れそうになりました。'}])
reading = ('Yukis första år i Sverige', [
 'Yuki flyttade från Osaka till Göteborg i augusti. Hösten blev svår. Det blev mörkt tidigt, och hon kände ofta hemlängtan. Hon saknade sin familj, maten och ljuden på gatorna hemma. Många dagar var hon deppig och ville bara ligga kvar i sängen.',
 'I december ringde hennes mamma. Yukis mormor hade dött. Yuki stod tyst vid fönstret med telefonen i handen och fick en klump i halsen. När samtalet var slut satte hon sig på golvet. Hon bröt ihop och grät länge.',
 'Dagen efter berättade hon det för sina kollegor. – Jag beklagar sorgen, sa Johan och gav henne en kopp te. Flera andra sa samma sak. Yuki blev glad att de tänkte på henne, fast hon inte kände dem så väl än.',
 'Sedan kom våren, och allt kändes lättare. Ljuset kom tillbaka, och på helgerna åkte Yuki ut till havet med Johan och hans vänner. De var ett muntert gäng som skrattade mycket.',
 'En kväll i juni satt de på klipporna och åt räkor. Solen gick inte ner förrän sent. Yuki njöt av värmen och fick en stark lyckokänsla. Johan tyckte att hon såg belåten ut. – Jag tror att jag har hittat min lycka här, sa hon.'],
 [ch('q1', 'detail', 'Varför var hösten svår för Yuki?', ['Det var mörkt och hon hade hemlängtan', 'Hon hade inget jobb', 'Hon var sjuk hela hösten', 'Hon bodde ensam på landet'],
     'Det blev mörkt tidigt, och hon kände ofta hemlängtan.', '{早|はや}く{暗|くら}くなり、よくホームシックになったからです。'),
  tf('q2', 'detail', 'Yuki bröt ihop medan hon pratade med sin mamma.', False,
     'När samtalet var slut satte hon sig på golvet. Hon bröt ihop och grät länge.', 'ユキが{泣|な}き{崩|くず}れたのは、{電話|でんわ}が{終|お}わってからです。'),
  ch('q3', 'usage', 'Vad säger man till någon när en person i familjen har dött?', ['Jag beklagar sorgen', 'Lycka till', 'Grattis', 'Ha det så kul'],
     '– Jag beklagar sorgen, sa Johan och gav henne en kopp te.', '{家族|かぞく}を{亡|な}くした{人|ひと}には「Jag beklagar sorgen（お{悔|く}やみを{申|もう}し{上|あ}げます）」と{言|い}います。'),
  ch('q4', 'inference', 'Hur mår Yuki på kvällen i juni?', ['Hon är lycklig', 'Hon har hemlängtan', 'Hon är deppig', 'Hon är arg på Johan'],
     'Yuki njöt av värmen och fick en stark lyckokänsla.', 'ユキは{暖|あたた}かさを{楽|たの}しみ、{強|つよ}い{幸福感|こうふくかん}を{感|かん}じました。'),
  tf('q5', 'inference', 'Yukis kollegor visade att de tänkte på henne.', True,
     'Yuki blev glad att de tänkte på henne, fast hon inte kände dem så väl än.', 'まだよく{知|し}らない{同僚|どうりょう}たちが{気|き}にかけてくれて、ユキはうれしく{思|おも}いました。')])
conv = ('Ni pratar om glada och ledsna stunder.',
 ['Har du haft hemlängtan någon gång? Vad saknade du mest?', 'Vad säger man i Japan när någon har förlorat en person i familjen?',
  'Vad gör du när du känner dig deppig?', 'När fick du senast en riktig lyckokänsla?'])
vd(140, 'ett-ar-med-sorg-och-gladje', 'Ett år med sorg och glädje', '{悲|かな}しみと{喜|よろこ}びの1{年|ねん}',
   'Lär dig berätta om svåra och glada stunder: att längta hem, att sörja, att trösta någon och att känna sig riktigt lycklig.',
   'つらいときとうれしいときについて、ホームシックや{悲|かな}しみ、{人|ひと}をなぐさめること、{心|こころ}から{幸|しあわ}せだと{感|かん}じることを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['känslor', 'sorg', 'glädje'])
