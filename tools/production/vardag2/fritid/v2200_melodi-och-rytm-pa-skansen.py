import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.rytm.2', defSv='Hur starka och svaga delar av orden följer efter varandra när man talar eller läser högt.',
    defJa='{話|はな}したり{声|こえ}に{出|だ}して{読|よ}んだりするときの、{言葉|ことば}の{強|つよ}い{部分|ぶぶん}と{弱|よわ}い{部分|ぶぶん}の{並|なら}び{方|かた}。')

reading = ('En sommarkväll med allsång', [
 'Yuki har bott i Stockholm i ett år. En tisdag i juli går hon till Skansen med sin vän Kenji. Där ska de vara med på Allsång på Skansen, som man också kan se på tv. Tusentals människor sjunger tillsammans. Kenji lär sig spela piano och älskar all slags musik och alla instrument.',
 'Kvällen börjar, och en artist sjunger en gammal svensk låt. Melodin är enkel och vacker. Yuki lyssnar noga. Hon förstår inte alla ord, men på en stor skärm kan alla läsa texten.',
 'Varje låt har flera verser, och mellan dem sjunger alla samma rader igen. De är lätta att lära sig, och snart sjunger Yuki med. – Det här är som att sjunga hemma, men med tiotusen personer! skrattar hon.',
 'Sedan kommer en snabb låt med en rytmisk melodi. Alla klappar i rytmen. En man bredvid dem kan inte texten, men han klappar ändå och ler.',
 'På väg hem sjunger Kenji fortfarande tyst på en av låtarna. – Jag kommer inte att kunna sova i natt! säger han. Yuki ler. Allsången var hennes bästa kväll i Sverige hittills.',
 ], [
  ch('q1', 'detail', 'Vad gör man på Allsång på Skansen?', ['Man sjunger tillsammans.', 'Man lär sig spela piano.', 'Man äter middag.', 'Man går i skolan.'],
     'Tusentals människor sjunger tillsammans.', '{何千人|なんぜんにん}もの{人|ひと}がいっしょに{歌|うた}います。'),
  ch('q2', 'detail', 'Hur kan alla se vad de ska sjunga?', ['De läser texten på en stor skärm.', 'De får ett papper av Kenji.', 'De lyssnar på radio.', 'De kan alla låtar redan.'],
     'Hon förstår inte alla ord, men på en stor skärm kan alla läsa texten.', '{大|おお}きなスクリーンで{歌詞|かし}を{読|よ}むことができます。'),
  ch('q3', 'usage', 'Vad gör alla när låten har en rytmisk melodi?', ['De klappar i rytmen.', 'De sitter helt stilla.', 'De går hem.', 'De slutar sjunga.'],
     'Alla klappar i rytmen.', 'リズムに{合|あ}わせて、みんなで{手|て}をたたきます。'),
  tf('q4', 'detail', 'Mannen bredvid dem kan texten till den snabba låten.', False,
     'En man bredvid dem kan inte texten, men han klappar ändå och ler.', 'となりの{男|おとこ}の{人|ひと}は{歌詞|かし}を{知|し}りませんが、{手|て}をたたいて{笑顔|えがお}でいます。'),
  tf('q5', 'inference', 'Kenji har glömt alla låtar när de går hem.', False,
     'På väg hem sjunger Kenji fortfarande tyst på en av låtarna.', '{帰|かえ}り{道|みち}でも、ケンジはまだ{小|ちい}さな{声|こえ}で{歌|うた}っています。'),
 ])
conv = ('Ni pratar om musik och om att sjunga tillsammans.',
 ['Vilken musik lyssnar du helst på?', 'Har du sjungit allsång eller karaoke? Hur var det?', 'Finns det en låt som du inte kan sluta tänka på just nu?', 'Spelar du något instrument, eller vill du lära dig?'])
v2(200, 'melodi-och-rytm-pa-skansen', 'Melodi och rytm på Skansen', 'スカンセンでメロディーとリズム',
   'Lär dig prata om musik: att sjunga, spela och lyssna, och hur en låt låter, med en kväll med allsång som exempel.',
   '{歌|うた}う、{演奏|えんそう}する、{聞|き}くといった{音楽|おんがく}の{話|はなし}や、{曲|きょく}がどう{聞|き}こえるかについて、みんなで{歌|うた}う{夜|よる}を{例|れい}に{話|はな}せるようになります。',
   'A2', reading, conv, tags=['fritid', 'musik', 'kultur'],
   factSources=[('Allsång på Skansen är ett tv-program som sänds från friluftsmuseet Skansen i Stockholm på sommaren.', 'SVT; Nationalencyklopedin', 'årligen')])
