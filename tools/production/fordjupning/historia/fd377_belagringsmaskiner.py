import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.blida.1', defSv='En stor kastmaskin som kastar tunga stenar högt och långt med hjälp av en lång arm och en tung vikt.',
    explanation={'sv': 'En blida är en kastmaskin med en lång arm. I ena änden sitter en mycket tung vikt, och i den andra en sten. När vikten faller kastar armen stenen högt och långt. Blidan var den starkaste kastmaskinen under medeltiden och kunde slå sönder murar.',
                 'ja': '「blida」は、{長|なが}い{腕|うで}を{持|も}つ{投石機|とうせきき}です。{片方|かたほう}のはしにとても{重|おも}い{重|おも}りが、もう{片方|かたほう}に{石|いし}がのっています。{重|おも}りが{落|お}ちると、{腕|うで}が{石|いし}を{高|たか}く{遠|とお}くへ{飛|と}ばします。{中世|ちゅうせい}でいちばん{強|つよ}い{投石機|とうせきき}で、{城壁|じょうへき}を{壊|こわ}すこともできました。{英語|えいご}などでは trebuchet と{言|い}います。'})
reading = ('Maskiner mot muren', [
 'När en stad inte ville ge upp tog angriparna fram sina belägringsmaskiner. De flesta var stora maskiner av trä, och det kunde ta många dagar att bygga dem.',
 'Den starkaste kastmaskinen var blidan. Den hade en lång arm. I ena änden satt en mycket tung motvikt, och i den andra en stor sten. När motvikten föll kastade armen stenen högt över muren. En sådan sten hade enorm slagkraft.',
 'För att slå hål på själva muren använde man andra maskiner. En murbräcka var en tung stock som soldaterna slog mot porten, slag efter slag. En ballista avfyrade långa pilar och stenar på långt håll. Sådana projektiler kunde slå sönder både trä och sten.',
 'Mot höga murar rullade angriparna fram ett belägringstorn. Det var ett högt torn på hjul. Uppifrån tornet kunde soldaterna gå rakt över på muren. Tornet var klätt med blöta skinn så att försvararna inte skulle kunna bränna det.',
 'Försvararna försökte förstås avvärja anfallen. De sköt brinnande pilar mot maskinerna och kastade stenar på soldaterna vid porten. Men om angriparna hade tid och starka maskiner slog stenarna dag efter dag mot samma ställe. Till slut gick en del av muren sönder, och genom hålet kunde soldaterna storma in i staden.',
 ], [
  ch('q1', 'detail', 'Vad fick armen på blidan att kasta stenen?', ['En tung motvikt som föll', 'Många soldater som drog', 'Ett starkt rep', 'En stor eld'],
     'När motvikten föll kastade armen stenen högt över muren.', '{重|おも}りが{落|お}ちると、{腕|うで}が{石|いし}を{城壁|じょうへき}の{上|うえ}へ{高|たか}く{投|な}げました。'),
  ch('q2', 'usage', 'Vad gjorde man med en murbräcka?', ['Slog den mot porten', 'Kastade stenar över muren', 'Klättrade upp på muren', 'Sköt pilar på långt håll'],
     'En murbräcka var en tung stock som soldaterna slog mot porten, slag efter slag.', '{破城槌|はじょうつい}は、{兵士|へいし}たちが{門|もん}に{何度|なんど}も{打|う}ちつけた{重|おも}い{木|き}の{幹|みき}でした。'),
  tf('q3', 'detail', 'En ballista sköt bara på mycket kort håll.', False,
     'En ballista avfyrade långa pilar och stenar på långt håll.', 'バリスタは{長|なが}い{矢|や}や{石|いし}を{遠|とお}くまで{撃|う}ち{出|だ}しました。'),
  ch('q4', 'inference', 'Varför var belägringstornet klätt med blöta skinn?', ['Så att det inte skulle brinna', 'Så att det skulle bli tyngre', 'Så att det skulle se större ut', 'Så att soldaterna skulle hålla sig varma'],
     'Tornet var klätt med blöta skinn så att försvararna inte skulle kunna bränna det.', '{塔|とう}は、{守|まも}る{側|がわ}に{焼|や}かれないように、ぬれた{皮|かわ}で{覆|おお}われていました。'),
  tf('q5', 'inference', 'Med tid och starka maskiner kunde angriparna till slut ta sig in.', True,
     'Till slut gick en del av muren sönder, och genom hålet kunde soldaterna storma in i staden.', 'やがて{城壁|じょうへき}の{一部|いちぶ}が{壊|こわ}れ、その{穴|あな}から{兵士|へいし}たちは{町|まち}へ{攻|せ}め{込|こ}むことができました。'),
 ])
conv = ('Ni pratar om maskinerna som man använde vid en belägring.',
 ['Vilken av maskinerna tycker du verkar mest effektiv? Varför?', 'Hur tror du att försvararna kunde skydda sig mot en blida?', 'Varför tror du att maskinerna oftast var gjorda av trä?', 'Har du sett en kopia av en gammal kastmaskin någon gång?'])
fd(377, 'belagringsmaskiner', 'Belägringsmaskiner', '{攻城兵器|こうじょうへいき}',
   'Lär dig hur de stora maskinerna vid en belägring fungerade: maskiner som kastade sten, slog mot porten eller rullades fram till muren.',
   '{石|いし}を{投|な}げる{機械|きかい}、{門|もん}に{打|う}ちつける{機械|きかい}、{城壁|じょうへき}まで{転|ころ}がしていく{機械|きかい}など、{包囲戦|ほういせん}で{使|つか}われた{大|おお}きな{機械|きかい}の{仕組|しく}みを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', 'belägring'])
