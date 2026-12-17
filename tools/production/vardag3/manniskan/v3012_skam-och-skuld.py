import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.metodisk.1', usageNote={'sv': 'Metodisk handlar om hur man arbetar: steg för steg och efter en plan. Noggrann handlar mer om att man inte gör några fel.', 'ja': '「metodisk」は、{一歩一歩|いっぽいっぽ}、{計画|けいかく}にしたがって{作業|さぎょう}するという{働|はたら}き{方|かた}のことです。「noggrann」は、むしろ{間違|まちが}いをしないことを{表|あらわ}します。'}, synonyms=[{'senseId': 's.strukturerad.1', 'relation': 'near'}])
fix('s.hafsig.1', defSv='Som är gjord för snabbt och utan att man bryr sig om detaljerna.', defJa='{急|いそ}いで、{細|こま}かいところを{気|き}にせずに{作|つく}られた。')
fix('s.petig.1', usageNote={'sv': 'Petig är vardagligt och lite negativt. En perfektionist vill att allt ska vara perfekt. Grundlig är positivt.', 'ja': '「petig」は{日常的|にちじょうてき}で、{少|すこ}し{否定的|ひていてき}な{言葉|ことば}です。「perfektionist（{完璧主義者|かんぺきしゅぎしゃ}）」は、すべてを{完璧|かんぺき}にしたい{人|ひと}です。「grundlig（{徹底的|てっていてき}な）」はよい{意味|いみ}です。'}, synonyms=[{'senseId': 's.pedantisk.1', 'relation': 'near'}])
reading = ('Flyttkartongerna', [
 'Karin och Kenji ska flytta ihop, och på lördag packar de Kenjis gamla lägenhet. Karin är metodisk. Hon har en lista och packar ett rum i taget, och varje kartong får en lapp med namn.',
 'Kenji är mer ostrukturerad. Han springer mellan rummen och lägger böcker, skor och koppar i samma kartong. – Du får inte hafsa så, säger Karin. Glaset måste packas i papper.',
 'Kenji skrattar. – Du är så petig! Men han vet att hon har rätt. Karin är perfektionist och blir inte nöjd förrän allt ligger på rätt plats.',
 'Efter lunch går det fort. Kenjis packning blir hafsig, och plötsligt hör de ett ljud. En kopp från hans mormor i Japan har gått sönder. Det var rent slarv.',
 'Kenji blir tyst. – Gjort är gjort, säger Karin och lägger handen på hans arm. Resten av kopparna och glasen packar de tillsammans, långsamt och varsamt. Det tar längre tid, men nu är det noggrannhet som gäller.'],
 [ch('q1', 'detail', 'Hur packar Karin?', ['Ett rum i taget, efter en lista', 'Allt i samma kartong', 'Snabbt och utan plan', 'Bara på kvällen'],
     'Hon har en lista och packar ett rum i taget, och varje kartong får en lapp med namn.', 'カリンはリストを{作|つく}り、{一部屋|ひとへや}ずつ{荷造|にづく}りをして、{箱|はこ}ごとに{名前|なまえ}を{書|か}いた{紙|かみ}を{貼|は}ります。'),
  tf('q2', 'detail', 'Kenji lägger olika sorters saker i samma kartong.', True,
     'Han springer mellan rummen och lägger böcker, skor och koppar i samma kartong.', 'ケンジは{本|ほん}も{靴|くつ}もカップも{同|おな}じ{箱|はこ}に{入|い}れます。'),
  ch('q3', 'usage', 'Vad menar Karin med ”gjort är gjort”?', ['Det som har hänt går inte att ändra', 'Nu är packningen klar', 'Kenji måste köpa en ny kopp', 'De ska sluta packa'],
     '– Gjort är gjort, säger Karin och lägger handen på hans arm.', '「gjort är gjort」は「すんだことはしかたない」という{意味|いみ}です。{割|わ}れたカップはもう{元|もと}に{戻|もど}らないので、{気|き}にしすぎないようにと{言|い}っています。'),
  ch('q4', 'inference', 'Varför gick koppen sönder?', ['Kenji packade för snabbt och slarvigt', 'Karin tappade den', 'Kartongen var för liten', 'Den var redan trasig'],
     'Kenjis packning blir hafsig, och plötsligt hör de ett ljud.', 'ケンジが{急|いそ}いでいいかげんに{荷造|にづく}りをしたので、カップが{割|わ}れてしまいました。'),
  tf('q5', 'inference', 'Efter att koppen har gått sönder packar de långsammare.', True,
     'Det tar längre tid, men nu är det noggrannhet som gäller.', 'そのあとは{二人|ふたり}でゆっくり、{丁寧|ていねい}に{荷造|にづく}りをするので、{時間|じかん}がかかります。')])
conv = ('Ni pratar om att vara noggrann eller slarvig.',
 ['Är du metodisk eller mer ostrukturerad när du packar eller städar?', 'Vad kan du vara petig med?', 'När brukar du hafsa? Vad händer då?',
  'Är det bra eller dåligt att vara perfektionist på jobbet?'])
v3(12, 'noggrann-eller-hafsig', 'Noggrann eller hafsig', '{丁寧|ていねい}か、いいかげんか',
   'Lär dig beskriva hur någon arbetar, om det sker steg för steg eller för snabbt, och trösta någon när något har gått fel.',
   '{人|ひと}の{作業|さぎょう}の{仕方|しかた}が{一歩一歩|いっぽいっぽ}{丁寧|ていねい}か、{急|いそ}ぎすぎているかを{説明|せつめい}し、{何|なに}かがうまくいかなかったときに{相手|あいて}をなぐさめられるようになります。',
   'B2', reading, conv, tags=['egenskaper', 'arbete', 'flytt'])
