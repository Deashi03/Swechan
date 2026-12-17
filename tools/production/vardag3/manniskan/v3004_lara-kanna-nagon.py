import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En ny vän', [
 'När Aiko kom till Uppsala var alla främlingar för henne. Hon var nyinflyttad och tyckte att det var svårt att ta kontakt med svenskar. Ingen tog initiativ.',
 'En dag gick hon på en kurs i dans. Läraren bad alla att presentera sig och kallprata lite. Som isbrytare fick de berätta om sin favoritmat.',
 'Där började Aiko lära känna Sara. Sara ställde frågor om Japan, och de upptäckte att de hade ett gemensamt intresse: matlagning. De hittade tonen direkt. Det fanns en bra personkemi mellan dem.',
 'Aiko ville göra ett gott intryck, så hon tog med hembakade kakor nästa gång. De bytte nummer efter kursen, och Sara bjöd in Aiko på middag.',
 'Det blev en fin bekantskap. – Jag stiftade bekantskap med min bästa vän på en kurs, brukar Aiko säga. De bor nära varandra och slår följe till jobbet varje dag.'],
 [ch('q1', 'detail', 'Varför var det svårt för Aiko i början?', ['Alla var främlingar för henne', 'Hon kunde inte svenska alls', 'Hon hade inget jobb', 'Hon bodde långt bort'],
     'När Aiko kom till Uppsala var alla främlingar för henne.', 'ウプサラに{来|き}たとき、{周|まわ}りは{知|し}らない{人|ひと}ばかりでした。'),
 ch('q2', 'usage', 'Varför fick alla berätta om sin favoritmat?', ['För att börja prata och slappna av', 'För att laga mat tillsammans', 'För att läraren var hungrig', 'För att välja en restaurang'],
     'Som isbrytare fick de berätta om sin favoritmat.', '「isbrytare」は、{人|ひと}が{話|はな}し{始|はじ}めてリラックスできるようにするものです。{好|す}きな{食|た}べ{物|もの}の{話|はなし}で{場|ば}をなごませました。'),
 tf('q3', 'detail', 'Aiko och Sara har samma intresse: matlagning.', True,
     'Sara ställde frågor om Japan, och de upptäckte att de hade ett gemensamt intresse: matlagning.', '{二人|ふたり}には{料理|りょうり}という{共通|きょうつう}の{趣味|しゅみ}があります。'),
 ch('q4', 'detail', 'Vad tog Aiko med nästa gång?', ['Hembakade kakor', 'Blommor', 'En bok', 'Japanskt te'],
     'Aiko ville göra ett gott intryck, så hon tog med hembakade kakor nästa gång.', 'よい{印象|いんしょう}を{与|あた}えたかったので、{次|つぎ}の{回|かい}に{手作|てづく}りのお{菓子|かし}を{持|も}っていきました。'),
 tf('q5', 'inference', 'Aiko och Sara bor långt från varandra.', False,
     'De bor nära varandra och slår följe till jobbet varje dag.', '{二人|ふたり}は{近|ちか}くに{住|す}んでいて、{毎日|まいにち}いっしょに{仕事|しごと}に{行|い}きます。')])
conv = ('Ni pratar om att lära känna nya människor.',
 ['Hur brukar du ta kontakt med nya människor?', 'Vad är en bra isbrytare, tycker du?', 'Var har du träffat dina bästa vänner?', 'Hur gör man ett gott intryck i ditt land?'])
v3(4, 'lara-kanna-nagon', 'Lära känna någon', '{人|ひと}と{知|し}り{合|あ}う',
   'Lär dig ta kontakt med nya människor, kallprata och lära känna någon, så att en ny bekantskap kan bli en vänskap.',
   '{新|あたら}しい{人|ひと}に{話|はな}しかけたり{世間話|せけんばなし}をしたりして{相手|あいて}と{知|し}り{合|あ}い、{新|あたら}しい{出会|であ}いを{友情|ゆうじょう}に{育|そだ}てられるようになります。',
   'B1', reading, conv, tags=['vänskap', 'lära känna', 'samtal'])
