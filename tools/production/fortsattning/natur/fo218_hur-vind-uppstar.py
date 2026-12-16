import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.luftström.1', examples=[
 {'sv': 'En kall luftström kommer från norr.', 'ja': '{北|きた}から{冷|つめ}たい{気流|きりゅう}が{来|き}ます。'},
 {'sv': 'Fågeln lät sig bäras av en luftström över dalen.', 'ja': '{鳥|とり}は{谷|たに}の{上|うえ}の{気流|きりゅう}に{乗|の}って{運|はこ}ばれていきました。'}],
 explanation={'sv': 'En luftström är luft som strömmar åt ett håll. Den kan vara liten, som luften från ett öppet fönster, eller mycket stor, som de luftströmmar som går runt hela jorden. Fåglar och flygplan kan använda luftströmmar för att flyga lättare.',
  'ja': '「luftström」は、ある{方向|ほうこう}に{流|なが}れる{空気|くうき}です。{開|あ}いた{窓|まど}から{入|はい}る{風|かぜ}のように{小|ちい}さいものもあれば、{地球|ちきゅう}を{一周|いっしゅう}する{大|おお}きなものもあります。{鳥|とり}や{飛行機|ひこうき}は{気流|きりゅう}を{利用|りよう}して、{楽|らく}に{飛|と}ぶことができます。'})
reading = ('Varför blåser det?', [
 'Vind är luft som rör sig. Men varför rör sig luften? Svaret är att solen inte värmer jorden lika mycket överallt. Varm luft utvidgar sig och blir lättare än kall luft. Den stiger, och lufttrycket vid marken blir lägre. Kall luft drar ihop sig och sjunker, och där blir trycket högre.',
 'Mellan ett högtryck och ett lågtryck finns det en tryckskillnad. Luften strömmar då från det höga trycket mot det låga. Den luftströmmen är vind. Ju större tryckskillnaden är, desto hårdare blåser det.',
 'Vid en kust kan man se detta i liten skala. En solig sommardag blir land varmt snabbare än havet. Luften över land stiger, och sval luft från havet strömmar in. Det kallas sjöbris, och därför är det ofta svalare vid stranden än inne i staden.',
 'På natten händer det motsatta. Land har en snabbare avkylning än vatten, så luften över havet blir varmare än luften över land. Då vänder vinden och blåser från land ut mot havet. Det kallas landbris, och den är oftast svagare än sjöbrisen.',
 'Monsunen i Sydasien fungerar på ett liknande sätt, men över ett helt år. På sommaren blir landet varmare än havet, och vinden blåser in från havet med mycket regn. På vintern blåser vinden i stället från land ut mot havet, och det blir torrt.'],
 [ch('q1', 'detail', 'Vad händer med luft som blir varm?', ['Den utvidgar sig och stiger', 'Den drar ihop sig och sjunker', 'Den blir tyngre', 'Den blir till vatten'],
     'Varm luft utvidgar sig och blir lättare än kall luft.', '{空気|くうき}は{温|あたた}まると{膨張|ぼうちょう}し、{冷|つめ}たい{空気|くうき}より{軽|かる}くなって{上|あ}がります。'),
  tf('q2', 'usage', 'Luften strömmar från lågt tryck mot högt tryck.', False,
     'Luften strömmar då från det höga trycket mot det låga.', '{空気|くうき}は{気圧|きあつ}の{高|たか}いところから{低|ひく}いところへ{流|なが}れます。'),
  ch('q3', 'detail', 'Varför kommer det sjöbris en solig dag?', ['Land blir varmt snabbare än havet', 'Havet blir varmt snabbare än land', 'Monsunen kommer', 'Det blir natt'],
     'En solig sommardag blir land varmt snabbare än havet.', '{晴|は}れた{夏|なつ}の{日|ひ}は、{陸|りく}が{海|うみ}より{早|はや}く{温|あたた}まるからです。'),
  tf('q4', 'inference', 'En natt med landbris är luften över land kallare än luften över havet.', True,
     'Land har en snabbare avkylning än vatten, så luften över havet blir varmare än luften över land.', '{夜|よる}は{陸|りく}が{海|うみ}より{早|はや}く{冷|ひ}えるので、{陸|りく}の{上|うえ}の{空気|くうき}のほうが{冷|つめ}たくなります。'),
  ch('q5', 'detail', 'När ger monsunen mycket regn?', ['På sommaren', 'På vintern', 'På natten', 'Hela året'],
     'På sommaren blir landet varmare än havet, och vinden blåser in från havet med mycket regn.', '{夏|なつ}には{海|うみ}から{風|かぜ}が{吹|ふ}き{込|こ}み、たくさんの{雨|あめ}が{降|ふ}ります。')])
conv = ('Ni pratar om vind och väder där ni har bott.',
 ['Har du märkt sjöbris vid en strand eller en sjö? Hur kändes det?', 'Vilka vindar är vanliga i Japan under olika årstider?',
  'Hur märker du att det blir en tryckskillnad, till exempel i ett flygplan?', 'Vilket väder tycker du bäst om vid kusten?'])
fo(218, 'hur-vind-uppstar', 'Hur vind uppstår', '{風|かぜ}が{生|う}まれるしくみ',
   'Lär dig förklara varför det blåser och varför vinden vid en kust byter håll mellan dag och natt.',
   'なぜ{風|かぜ}が{吹|ふ}くのか、そしてなぜ{海岸|かいがん}では{昼|ひる}と{夜|よる}で{風|かぜ}の{向|む}きが{変|か}わるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'meteorologi', 'vind'])
