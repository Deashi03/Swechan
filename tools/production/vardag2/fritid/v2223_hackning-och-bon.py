import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.häcka.1', examples=[{'sv': 'Svalorna häckar under taket varje år.', 'ja': 'ツバメは{毎年|まいとし}{屋根|やね}の{下|した}で{繁殖|はんしょく}します。'}])
fix('s.bygga-bo.1', examples=[{'sv': 'Talgoxarna bygger bo i ett hål i trädet.', 'ja': 'シジュウカラが{木|き}の{穴|あな}に{巣|す}を{作|つく}っています。'}])
fix('s.kvist.1', examples=[{'sv': 'Fågeln flög iväg med en kvist i näbben.', 'ja': '{鳥|とり}は{小枝|こえだ}をくわえて{飛|と}んでいきました。'}])

reading = ('Livet i fågelhuset', [
 'Olle och hans morfar Per har satt upp ett litet fågelhus med en kamera i. På en skärm i köket kan de se vad som händer inne i huset. I april kommer två talgoxar och börjar bygga bo. De bär in gräs, hår och små kvistar.',
 'I början av maj lägger honan ett ägg varje dag. Till slut ligger nio små vita ägg med röda prickar i boet. Sedan ruvar honan i ungefär två veckor. Hanen kommer med mat till henne.',
 'En morgon ser Olle små äggskal i boet. Ungarna har kommit ut! De har nästan inga fjädrar, men de öppnar näbben stort så fort föräldrarna kommer. En fågelunge äter hundratals insekter om dagen.',
 'Efter knappt tre veckor är ungarna flygfärdiga. En efter en hoppar de ut genom hålet och lämnar boet. – Kommer de tillbaka? frågar Olle. – Inte till fågelhuset, säger morfar. Men kanske häckar de i trädgården nästa år.',
 'Morfar berättar att man inte får störa fåglarna under häckningen. Han berättar också att alla fåglar inte bygger bo på samma sätt. Svalorna gör sina bon av lera under taket på gamla hus.',
 ], [
  ch('q1', 'detail', 'Vad bygger talgoxarna boet av?', ['Gräs, hår och små kvistar', 'Lera', 'Papper och plast', 'Stora stenar'],
     'De bär in gräs, hår och små kvistar.', '{草|くさ}や{毛|け}、{小枝|こえだ}を{運|はこ}び{込|こ}みます。'),
  ch('q2', 'detail', 'Hur länge ruvar honan?', ['I ungefär två veckor', 'I en dag', 'I tre månader', 'Hela sommaren'],
     'Sedan ruvar honan i ungefär två veckor.', 'メスは{約|やく}{二週間|にしゅうかん}{卵|たまご}を{温|あたた}めます。'),
  ch('q3', 'inference', 'Hur förstår Olle att ungarna har kommit ut?', ['Han ser äggskal i boet.', 'Ungarna flyger ut.', 'Hanen slutar komma.', 'Han hör det i köket.'],
     'En morgon ser Olle små äggskal i boet.', '{巣|す}の{中|なか}に{卵|たまご}の{殻|から}が{見|み}えたからです。'),
  tf('q4', 'usage', 'Ungarna kommer tillbaka till fågelhuset när de har lämnat boet.', False,
     '– Inte till fågelhuset, säger morfar.', '{巣立|すだ}った{雛|ひな}は{巣箱|すばこ}には{戻|もど}ってきません。'),
  tf('q5', 'detail', 'Man får störa fåglarna under häckningen.', False,
     'Morfar berättar att man inte får störa fåglarna under häckningen.', '{繁殖期|はんしょくき}には{鳥|とり}を{邪魔|じゃま}してはいけません。'),
 ])
conv = ('Ni pratar om hur fåglar bygger bon och tar hand om sina ungar.',
 ['Har du sett ett fågelbo på nära håll?', 'Vad skulle du göra om du hittade en fågelunge på marken?', 'Vilka fåglar bygger bo nära människor där du bor?', 'Skulle du vilja ha ett fågelhus med kamera?'])
v2(223, 'hackning-och-bon', 'Häckning och bon', '{繁殖|はんしょく}と{巣|す}',
   'Lär dig berätta hur fåglar bygger bo, ruvar sina ägg och tar hand om ungarna tills de kan flyga.',
   '{鳥|とり}がどのように{巣|す}を{作|つく}り、{卵|たまご}を{温|あたた}め、{飛|と}べるようになるまで{雛|ひな}を{育|そだ}てるのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fåglar'],
   factSources=[('Talgoxen lägger ofta 6–12 vita ägg med rödbruna prickar, ett om dagen. Honan ruvar i ungefär två veckor, och ungarna lämnar boet efter knappt tre veckor.', 'BirdLife Sverige, ”Talgoxe”; Nationalencyklopedin, ”talgoxe”', 'aldrig'),
                ('Det är förbjudet att avsiktligt störa vilda fåglar, särskilt under häckningen, och att förstöra deras bon och ägg.', 'Artskyddsförordningen (2007:845) 4 §', 'aldrig')])
