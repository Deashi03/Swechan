import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kännetecken.1', examples=[{'sv': 'Hans kännetecken är det röda håret.', 'ja': '{彼|かれ}の{特徴|とくちょう}は{赤|あか}い{髪|かみ}です。'},
    {'sv': 'Polisen frågade om mannen hade några kännetecken.', 'ja': '{警察|けいさつ}は、その{男|おとこ}に{何|なに}か{特徴|とくちょう}があったかどうか{聞|き}きました。'}])
reading = ('Ont i ryggen', [
 'Jonas halkade på isen utanför jobbet och föll rakt på rumpan. Nu har han ett stort blåmärke på stjärten, och det gör ont i korsryggen när han sitter.',
 'Efter en vecka går han till vårdcentralen och träffar en läkare. – Var sitter smärtan? frågar hon. Jonas visar den nedre delen av ryggen. – Ja, i ländryggen, säger hon. Det är det ord vi använder i vården.',
 'Hon ber honom stå rakt. – Du har en ganska stor svank, säger hon. Den är naturlig, men musklerna runt den måste vara starka. Stelhet på morgonen är ett vanligt kännetecken för den här sortens problem.',
 'Sedan vill hon sätta tejp på hans rygg. – Du har mycket kroppsbehåring, så tejpen fastnar kanske inte så bra, säger hon. Jonas skrattar. – Då skulle du se mitt brösthår!',
 'Hemma ligger hans lilla dotter Elsa och sover. Hon har bara lite mjukt fjun på huvudet. Jonas sätter sig försiktigt bredvid henne. Han måste göra sina övningar varje dag i tre veckor.'],
 [ch('q1', 'detail', 'Hur fick Jonas blåmärket?', ['Han halkade på isen och föll', 'Han spelade fotboll', 'Han slog sig på en dörr', 'Han ramlade av cykeln'],
     'Jonas halkade på isen utanför jobbet och föll rakt på rumpan.', 'ヨナスは{職場|しょくば}の{外|そと}で{氷|こおり}の{上|うえ}ですべり、しりもちをつきました。'),
  ch('q2', 'usage', 'Varför säger läkaren ”ländryggen” och inte ”korsryggen”?', ['Det är det ord man använder i vården', 'Det är en annan del av kroppen', 'Det är ett ord för barn', 'Det är ett finare ord för rumpa'],
     'Det är det ord vi använder i vården.', '「ländrygg」は「korsrygg（{腰|こし}）」のよりかたい{言葉|ことば}で、{医療|いりょう}の{現場|げんば}で{使|つか}われます。'),
  tf('q3', 'detail', 'Läkaren säger att det inte är naturligt att ha svank.', False,
     'Den är naturlig, men musklerna runt den måste vara starka.', '{腰|こし}の{反|そ}りは{自然|しぜん}なものですが、まわりの{筋肉|きんにく}を{強|つよ}くする{必要|ひつよう}があります。'),
  ch('q4', 'inference', 'Varför fastnar tejpen kanske inte så bra?', ['Jonas har mycket hår på kroppen', 'Tejpen är gammal', 'Ryggen är våt', 'Jonas rör sig för mycket'],
     '– Du har mycket kroppsbehåring, så tejpen fastnar kanske inte så bra, säger hon.', 'ヨナスは{体毛|たいもう}が{多|おお}いので、テープがうまくつかないかもしれません。'),
  tf('q5', 'inference', 'Jonas blir frisk på en dag.', False,
     'Han måste göra sina övningar varje dag i tre veckor.', 'ヨナスは3{週間|しゅうかん}、{毎日|まいにち}{運動|うんどう}をしなければならないので、すぐには{治|なお}りません。')])
conv = ('Ni pratar om kroppen och om att ha ont.',
 ['Har du haft ont i ryggen? Vad hjälpte?', 'Hur får man ett blåmärke?', 'Vilka ord för kroppen använder man med barn och vilka med en läkare?',
  'Har du något kännetecken som andra känner igen dig på?'])
v3(75, 'rygg-hud-och-har', 'Rygg, hud och hår', '{背中|せなか}と{肌|はだ}と{毛|け}',
   'Lär dig beskriva var i ryggen det gör ont, berätta om blåmärken och hår på kroppen och förstå orden som används i vården.',
   '{背中|せなか}のどこが{痛|いた}いかを{説明|せつめい}し、あざや{体毛|たいもう}について{話|はな}し、{医療|いりょう}で{使|つか}われる{言葉|ことば}がわかるようになります。',
   'B1', reading, conv, tags=['kroppen', 'vård'])
