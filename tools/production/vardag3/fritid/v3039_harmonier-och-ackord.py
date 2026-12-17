import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.harmoni.2', explanation={'sv': 'I musik är harmoni det som uppstår när olika toner hörs samtidigt, till exempel när en kör sjunger i flera stämmor. Melodin är det man sjunger för sig själv; harmonierna är tonerna runt omkring som gör att det låter fullt.',
    'ja': '{音楽|おんがく}の「harmoni」は、たとえば{合唱団|がっしょうだん}がいくつものパートに{分|わ}かれて{歌|うた}うときのように、{違|ちが}う{音|おと}が{同時|どうじ}に{鳴|な}ることで{生|う}まれるものです。メロディーは{一人|ひとり}で{口|くち}ずさむ{部分|ぶぶん}で、ハーモニーはそのまわりで{音|おと}を{豊|ゆた}かにする{音|おと}です。'})
fix('s.unisont.1', examples=[{'sv': 'Första versen sjunger vi unisont.', 'ja': '{一番|いちばん}は{全員|ぜんいん}で{同|おな}じメロディーを{歌|うた}います。'},
    {'sv': 'Hela publiken sjöng unisont med i slutet av låten.', 'ja': '{観客全員|かんきゃくぜんいん}が、{曲|きょく}の{最後|さいご}を{同|おな}じメロディーで{一緒|いっしょ}に{歌|うた}いました。'}],
    explanation={'sv': 'När en kör sjunger unisont sjunger alla samma toner, även om männen ofta sjunger dem lägre. Det låter starkt och enkelt. Motsatsen är att sjunga i flera stämmor.',
                 'ja': '{合唱団|がっしょうだん}が「unisont」で{歌|うた}うときは、{男性|だんせい}が{低|ひく}く{歌|うた}うことはよくあっても、{全員|ぜんいん}が{同|おな}じ{音|おと}を{歌|うた}います。{力強|ちからづよ}く、シンプルに{聞|き}こえます。{反対|はんたい}は、いくつものパートに{分|わ}かれて{歌|うた}うことです。'})
fix('s.flerstämmig.1', examples=[{'sv': 'Kören sjunger en flerstämmig julsång.', 'ja': '{合唱団|がっしょうだん}は{多声|たせい}のクリスマスソングを{歌|うた}います。'},
    {'sv': 'Slutet sjungs flerstämmigt, men början unisont.', 'ja': '{曲|きょく}の{終|お}わりはパートに{分|わ}かれて{歌|うた}いますが、{始|はじ}めは{全員|ぜんいん}で{同|おな}じメロディーを{歌|うた}います。'}])

reading = ('Kören sjunger i stämmor', [
 'Kören där Yuki sjunger ska ha en konsert i kyrkan före jul. I september provsjunger två nya personer, Emma och Johan. Körledaren Karin lyssnar och säger att båda får vara med. Emma blir sopran och Johan blir tenor. Yuki sjunger alt, och en äldre man, Lars, sjunger bas.',
 'Karin delar in kören i fyra stämmor. Varje stämma övar sin egen melodi. Först låter det konstigt, men när alla sjunger tillsammans blir det vackra harmonier. Yuki tycker att det är som magi.',
 'Den första låten är en gammal svensk julsång. Den första versen sjunger alla unisont, och sedan blir det flerstämmigt i slutet av låten. Kenji, Yukis vän, spelar piano. Han har övat på låten i flera veckor.',
 'På en repetition låter det fel. – Det skär sig, säger Karin. Altarna sjunger en halvton för lågt. Hon spelar grundtonen på pianot, och altarna hittar rätt ton igen.',
 'På konserten är kyrkan full. När den sista harmonin är slut är det helt tyst en sekund. Sedan börjar alla klappa. – I Japan är körsång också populärt, säger Yuki efteråt. Men att sjunga svenska julsånger i en kyrka i december, det är något speciellt.',
 ], [
  ch('q1', 'detail', 'Vilken stämma sjunger Yuki?', ['Alt', 'Sopran', 'Tenor', 'Bas'],
     'Yuki sjunger alt, och en äldre man, Lars, sjunger bas.', 'ユキはアルトを{歌|うた}っています。'),
  ch('q2', 'detail', 'Vad gör Kenji på konserten?', ['Han spelar piano', 'Han sjunger tenor', 'Han leder kören', 'Han spelar trummor'],
     'Kenji, Yukis vän, spelar piano.', 'ケンジはピアノを{弾|ひ}きます。'),
  ch('q3', 'usage', 'Vad betyder det att alla sjunger unisont?', ['Alla sjunger samma melodi', 'Alla sjunger olika melodier', 'Alla sjunger mycket tyst', 'Bara en person sjunger'],
     'Den första versen sjunger alla unisont, och sedan blir det flerstämmigt i slutet av låten.', '{全員|ぜんいん}が{同|おな}じメロディーを{歌|うた}うという{意味|いみ}です。'),
  tf('q4', 'detail', 'Det skär sig eftersom altarna sjunger för högt.', False,
     'Altarna sjunger en halvton för lågt.', 'アルトは{半音|はんおん}{低|ひく}すぎました。'),
  tf('q5', 'inference', 'Publiken tyckte om konserten.', True,
     'Sedan börjar alla klappa.', '{全員|ぜんいん}が{拍手|はくしゅ}を{始|はじ}めたので、{気|き}に{入|い}ったことがわかります。'),
 ])
conv = ('Ni pratar om körsång och om att spela tillsammans.',
 ['Har du sjungit i en kör? Vilken stämma skulle passa din röst?', 'Tycker du bäst om när alla sjunger unisont eller flerstämmigt?', 'Har du provsjungit eller provspelat någon gång?', 'Vilken sång skulle du vilja sjunga i en kör?'])
v3(39, 'korsang-och-stammor', 'Körsång och stämmor', '{合唱|がっしょう}とパート',
   'Lär dig tala om att sjunga i kör: att provsjunga, vilka röster och stämmor en kör har och skillnaden mellan att sjunga unisont och flerstämmigt.',
   '{合唱団|がっしょうだん}で{歌|うた}うことについて、オーディション、{合唱団|がっしょうだん}の{声|こえ}の{種類|しゅるい}とパート、ユニゾンとパートに{分|わ}かれて{歌|うた}うことの{違|ちが}いを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'kör', 'fritid'])
