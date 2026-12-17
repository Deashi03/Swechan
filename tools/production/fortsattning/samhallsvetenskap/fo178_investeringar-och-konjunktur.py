import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.innovation.1', examples=[
    {'sv': 'Sverige lägger mycket pengar på forskning och innovation.', 'ja': 'スウェーデンは{研究|けんきゅう}とイノベーションに{多|おお}くのお{金|かね}を{使|つか}っています。'},
    {'sv': 'Det moderna bilbältet var en svensk innovation.', 'ja': '{現代|げんだい}のシートベルトはスウェーデンで{生|う}まれたイノベーションでした。'}])
fix('s.reallön.1', examples=[
    {'sv': 'Om priserna stiger snabbare än lönerna sjunker reallönen.', 'ja': '{物価|ぶっか}が{給料|きゅうりょう}より{速|はや}く{上|あ}がると、{実質賃金|じっしつちんぎん}は{下|さ}がります。'},
    {'sv': 'De som arbetar vill att reallönerna ska öka.', 'ja': '{働|はたら}く{人|ひと}たちは、{実質賃金|じっしつちんぎん}が{上|あ}がることを{望|のぞ}んでいます。'}])
fix('s.högkonjunktur.1', explanation={'sv': 'Högkonjunktur betyder att ekonomin växer snabbt. Företagen behöver mer personal, lönerna stiger och många köper mer. Om ekonomin växer för snabbt kan priserna stiga mycket. Motsatsen är lågkonjunktur.',
    'ja': '「högkonjunktur（{好景気|こうけいき}）」は、{経済|けいざい}が{速|はや}く{成長|せいちょう}している{状態|じょうたい}です。{会社|かいしゃ}はもっと{人手|ひとで}を{必要|ひつよう}とし、{給料|きゅうりょう}が{上|あ}がり、{多|おお}くの{人|ひと}がたくさん{買|か}い{物|もの}をします。{成長|せいちょう}が{速|はや}すぎると、{値段|ねだん}が{大|おお}きく{上|あ}がることがあります。{反対|はんたい}は「lågkonjunktur（{不景気|ふけいき}）」です。'})
reading = ('Vad driver ekonomin?', [
 'Under 1900-talet växte Sveriges ekonomi snabbt, och landet fick ett välstånd som få hade kunnat tänka sig hundra år tidigare. Hur gick det till? Ett viktigt svar är att produktiviteten ökade, så att varje person kunde producera mer.',
 'En del av förklaringen är investeringar. När ett företag investerar i en ny maskin kostar det mycket i början, men efter några år kan företaget producera mer för samma pengar. Staten investerar också, till exempel i infrastruktur som vägar, järnvägar och internet.',
 'Nya idéer spelar också stor roll. En innovation kan vara en ny produkt eller ett nytt sätt att arbeta. Automatisering gör att maskiner tar över tunga och farliga jobb, och digitaliseringen har gjort att mycket som förr gjordes på papper nu görs med datorer.',
 'När produktiviteten stiger kan företagen betala högre löner utan att höja priserna lika mycket. Då ökar reallönen, alltså hur mycket man kan köpa för sin lön.',
 'Men ekonomin växer inte lika snabbt hela tiden. Konjunkturen går upp och ner. Under en högkonjunktur säljer företagen mycket och det är lätt att få jobb. Efter en tid brukar det vända, och ekonomin växer långsammare igen.'],
 [ch('q1', 'detail', 'Vad är ett viktigt svar på varför Sverige blev rikt?', ['Produktiviteten ökade', 'Priserna sjönk', 'Fler arbetade på kvällen', 'Konjunkturen var alltid hög'],
     'Ett viktigt svar är att produktiviteten ökade, så att varje person kunde producera mer.', '{生産性|せいさんせい}が{上|あ}がり、{一人|ひとり}ひとりがより{多|おお}く{生産|せいさん}できるようになったからです。'),
  tf('q2', 'detail', 'En investering i en ny maskin kostar mycket i början.', True,
     'När ett företag investerar i en ny maskin kostar det mycket i början, men efter några år kan företaget producera mer för samma pengar.', '{新|あたら}しい{機械|きかい}への{投資|とうし}は、{最初|さいしょ}は{多|おお}くのお{金|かね}がかかります。'),
  ch('q3', 'usage', 'Vilket ord betyder att maskiner tar över arbete som människor gjorde förut?', ['Automatisering', 'Infrastruktur', 'Reallön', 'Välstånd'],
     'Automatisering gör att maskiner tar över tunga och farliga jobb, och digitaliseringen har gjort att mycket som förr gjordes på papper nu görs med datorer.', '{人|ひと}がしていた{仕事|しごと}を{機械|きかい}がするようになることを「automatisering（{自動化|じどうか}）」と{言|い}います。'),
  ch('q4', 'inference', 'Varför kan reallönen öka när produktiviteten stiger?', ['Lönerna kan stiga mer än priserna', 'Alla priser blir högre', 'Färre människor arbetar', 'Staten betalar lönerna'],
     'När produktiviteten stiger kan företagen betala högre löner utan att höja priserna lika mycket.', '{生産性|せいさんせい}が{上|あ}がると、{値段|ねだん}をそれほど{上|あ}げずに{給料|きゅうりょう}を{上|あ}げられるからです。'),
  tf('q5', 'inference', 'Under en högkonjunktur är det svårt att få jobb.', False,
     'Under en högkonjunktur säljer företagen mycket och det är lätt att få jobb.', '{好景気|こうけいき}のときは{仕事|しごと}が{見|み}つけやすいです。')])
conv = ('Ni pratar om hur tekniken har förändrat arbetslivet.',
 ['Vilken innovation har förändrat ditt liv mest?', 'Är automatisering bra eller dåligt för dem som arbetar?',
  'Vilken infrastruktur borde staten investera mer i?', 'Hur märker man i vardagen om konjunkturen är bra eller dålig?'])
fo(178, 'investeringar-och-konjunktur', 'Investeringar och konjunktur', '{投資|とうし}と{景気|けいき}',
   'Lär dig förklara vad som får ekonomin att växa och varför den går upp och ner.',
   '{何|なに}が{経済|けいざい}を{成長|せいちょう}させるのか、また{景気|けいき}がなぜ{上下|じょうげ}するのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi'])
