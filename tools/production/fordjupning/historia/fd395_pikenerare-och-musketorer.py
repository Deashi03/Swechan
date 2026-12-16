import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Pik och musköt', [
 'På 1500-talet förändrades kriget i Europa. Krut och eldvapen hade funnits länge, men nu fick allt fler fotsoldater ett gevär. Det vanligaste geväret kallades musköt, och soldaterna som bar den kallades musketörer. Samtidigt blev arméernas artilleri allt större, och kanonerna kunde skjuta sönder både murar och långa rader av soldater.',
 'En musköt var lång och tung. Det tog ungefär en minut att ladda den. Musketören hällde krut i mynningen från sitt kruthorn och lade sedan i en kula. Krutet tändes med en lunta, ett snöre som brann hela tiden. När det regnade slocknade luntan ofta.',
 'Musketörerna hade ingen rustning, och medan de laddade kunde de inte skydda sig. Om fiendens ryttare anföll var de i stor fara. Därför stod de tillsammans med pikenerare. Pikenerarna bar en pik som var omkring fem meter lång, och ofta ett harnesk av järn.',
 'När ryttarna kom ställde sig musketörerna bakom pikerna. Hästarna kunde inte komma fram genom alla spjuten. När ryttarna vände om, kunde musketörerna sikta och skjuta igen. Även en god skytt träffade inte särskilt exakt, men många skott på en gång kunde stoppa en stor fiende.',
 'Omkring år 1700 blev flintlåset vanligt. Med det behövdes ingen lunta, och geväret blev lättare att använda. Samtidigt fick musketörerna ett sätt att försvara sig själva mot ryttare: en kniv som man satte fast längst fram på geväret. Pikenerarna försvann därför ur infanteriet.',
 ], [
  ch('q1', 'detail', 'Hur länge tog det ungefär att ladda en musköt?', ['Ungefär en minut', 'Några sekunder', 'En timme', 'En hel dag'],
     'Det tog ungefär en minut att ladda den.', '{弾|たま}を{込|こ}めるのに{約|やく}1{分|ぷん}かかりました。'),
  tf('q2', 'detail', 'Luntan fungerade bra även när det regnade.', False,
     'När det regnade slocknade luntan ofta.', '{雨|あめ}が{降|ふ}ると、{火縄|ひなわ}はよく{消|き}えてしまいました。'),
  ch('q3', 'inference', 'Varför stod musketörerna tillsammans med pikenerare?', ['De kunde inte skydda sig medan de laddade', 'De hade för få kulor', 'Pikenerarna kunde skjuta längre', 'De ville bära harnesk'],
     'Musketörerna hade ingen rustning, och medan de laddade kunde de inte skydda sig.', 'マスケット{銃兵|じゅうへい}は{鎧|よろい}をつけておらず、{弾|たま}を{込|こ}めている{間|あいだ}は{身|み}を{守|まも}れませんでした。'),
  ch('q4', 'usage', 'Vad är artilleri?', ['En armés kanoner och de som skjuter med dem', 'Soldater med långa spjut', 'Ryttare med harnesk', 'Ett snöre som brinner'],
     'Samtidigt blev arméernas artilleri allt större, och kanonerna kunde skjuta sönder både murar och långa rader av soldater.', '{同時|どうじ}に{軍|ぐん}の{砲兵|ほうへい}はますます{大|おお}きくなり、{大砲|たいほう}は{城壁|じょうへき}も{兵士|へいし}の{長|なが}い{列|れつ}も{撃|う}ち{壊|こわ}すことができました。'),
  tf('q5', 'inference', 'Flintlåset gjorde att pikenerarna inte längre behövdes.', True,
     'Pikenerarna försvann därför ur infanteriet.', 'そのため、{長槍兵|ながやりへい}は{歩兵|ほへい}から{姿|すがた}を{消|け}しました。'),
 ])
conv = ('Ni pratar om hur fotsoldaterna slogs på 1500- och 1600-talet.',
 ['Vilket var farligast, tror du: att vara musketör eller pikenerare?', 'Hur tror du att det kändes att stå i en rad när ryttarna anföll?', 'Varför tror du att flintlåset förändrade så mycket?', 'Vad vet du om eldvapen i Japans historia, till exempel på 1500-talet?'])
fd(395, 'pikenerare-och-musketorer', 'Pikenerare och musketörer', '{長槍兵|ながやりへい}とマスケット{銃兵|じゅうへい}',
   'Lär dig hur fotsoldater med musköter och långa piker samarbetade på 1500- och 1600-talet, och varför piken försvann.',
   '1500{年代|ねんだい}と1600{年代|ねんだい}に、マスケット{銃|じゅう}を{持|も}つ{歩兵|ほへい}と{長|なが}い{槍|やり}を{持|も}つ{歩兵|ほへい}がどのように{協力|きょうりょく}したか、そしてなぜ{長槍|ながやり}が{消|き}えていったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', '1600-talet'])
