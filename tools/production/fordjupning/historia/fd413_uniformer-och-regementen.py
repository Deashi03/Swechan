import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Blå rockar och gula fanor', [
 'Under 1500-talet hade soldaterna inga uniformer. De bar sina egna kläder, och i striden kunde det vara svårt att se vem som var vän och vem som var fiende. Därför bar soldaterna ofta ett band i en viss färg eller en liten grön gren i hatten.',
 'Under 1600-talet blev arméerna större och mer ordnade. Soldaterna delades in i kompanier med ungefär 150 man. Några kompanier bildade en bataljon, och bataljonerna bildade ett regemente. Varje kompani leddes av en kapten. Närmast de meniga soldaterna stod korpralerna, som hade ansvar för en liten grupp.',
 'Mot slutet av 1600-talet fick nästan hela den svenska armén blå uniformer med gula detaljer. Varje rekryt fick rock, byxor, hatt, skor och en väska. Regementena fick namn efter det landskap där soldaterna bodde, och varje regemente hade egna fanor.',
 'Uniformerna var inte bara vackra. Ett stort slag började ofta med en lång kanonad, och snart låg tjock krutrök över hela slagfältet. Då måste soldaterna kunna känna igen sina egna. Fanan visade var kompaniet stod, och trummorna gav signaler som alla kunde höra.',
 'Kanonerna användes också mot städer. En armé kunde bombardera en stad i flera veckor, tills invånarna gav upp. På 1600-talet bodde soldaterna ändå sällan i stora hus för soldater. När de inte var ute i krig bodde de hemma på sina gårdar.',
 ], [
  ch('q1', 'detail', 'Hur kände soldaterna igen varandra innan det fanns uniformer?', ['De bar ett band i en viss färg eller en grön gren i hatten', 'De hade alla samma hjälm', 'De ropade sina namn', 'De bar fanor på ryggen'],
     'Därför bar soldaterna ofta ett band i en viss färg eller en liten grön gren i hatten.', 'そのため{兵士|へいし}たちは、{決|き}まった{色|いろ}の{帯|おび}をつけたり、{帽子|ぼうし}に{緑|みどり}の{小枝|こえだ}をさしたりしていました。'),
  ch('q2', 'usage', 'Vad bildade några kompanier tillsammans?', ['En bataljon', 'Ett regemente', 'En korpral', 'En fana'],
     'Några kompanier bildade en bataljon, och bataljonerna bildade ett regemente.', 'いくつかの{中隊|ちゅうたい}が{大隊|だいたい}を{作|つく}り、{大隊|だいたい}が{集|あつ}まって{連隊|れんたい}になりました。'),
  tf('q3', 'detail', 'Regementena fick namn efter landskap.', True,
     'Regementena fick namn efter det landskap där soldaterna bodde, och varje regemente hade egna fanor.', '{連隊|れんたい}は{兵士|へいし}が{住|す}んでいた{地方|ちほう}の{名前|なまえ}をとって{名|な}づけられ、それぞれ{自分|じぶん}の{軍旗|ぐんき}を{持|も}っていました。'),
  ch('q4', 'inference', 'Varför var det viktigt att känna igen sina egna?', ['Det låg tjock krutrök över slagfältet', 'Soldaterna kände inte varandra', 'Det var mörkt på natten', 'Fienden hade samma fanor'],
     'Ett stort slag började ofta med en lång kanonad, och snart låg tjock krutrök över hela slagfältet.', '{大|おお}きな{戦|たたか}いは、よく{長|なが}い{砲撃|ほうげき}で{始|はじ}まり、まもなく{戦場|せんじょう}{全体|ぜんたい}が{濃|こ}い{硝煙|しょうえん}に{覆|おお}われました。'),
  tf('q5', 'inference', 'På 1600-talet bodde de flesta svenska soldater på sina gårdar när det inte var krig.', True,
     'När de inte var ute i krig bodde de hemma på sina gårdar.', '{戦争|せんそう}に{出|で}ていないときは、{兵士|へいし}たちは{自分|じぶん}の{農場|のうじょう}で{暮|く}らしていました。'),
 ])
conv = ('Ni pratar om hur arméerna var ordnade på 1600-talet.',
 ['Varför tror du att uniformer blev vanliga på 1600-talet?', 'Vad tror du att en rekryt tyckte var svårast den första tiden?', 'Varför var fanan så viktig för soldaterna?', 'Hur såg samurajernas kläder och fanor ut i Japan?'])
fd(413, 'uniformer-och-regementen', 'Uniformer och regementen', '{軍服|ぐんぷく}と{連隊|れんたい}',
   'Lär dig hur arméerna på 1600-talet delades in i kompanier och regementen och varför soldaterna fick uniformer.',
   '1600{年代|ねんだい}の{軍隊|ぐんたい}が{中隊|ちゅうたい}や{連隊|れんたい}にどのように{分|わ}けられ、なぜ{兵士|へいし}が{軍服|ぐんぷく}を{着|き}るようになったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', '1600-talet'])
