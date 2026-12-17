import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.termosfär.1', examples=[
 {'sv': 'Rymdstationen ISS åker runt jorden i termosfären.', 'ja': '{国際宇宙|こくさいうちゅう}ステーションは{熱圏|ねつけん}で{地球|ちきゅう}のまわりを{回|まわ}っています。'},
 {'sv': 'I termosfären kan de få partiklarna bli över tusen grader varma.', 'ja': '{熱圏|ねつけん}では、わずかな{粒子|りゅうし}が{千度|せんど}{以上|いじょう}になることがあります。'}])
fix('s.skiktmoln.1', explanation={
 'sv': 'Skiktmoln ligger på medelhög höjd, ungefär två till sju kilometer upp. De är grå eller blågrå och täcker ofta hela himlen som ett jämnt skikt. När molnet är tunt syns solen som en blek skiva, men utan skarpa skuggor. Skiktmoln kommer ofta när varmare luft är på väg in, och sedan kan det börja regna.',
 'ja': '「skiktmoln（{高層雲|こうそううん}）」は、{中|ちゅう}くらいの{高|たか}さ、およそ{二|に}～{七|なな}キロメートルにある{雲|くも}です。{灰色|はいいろ}か{青|あお}みがかった{灰色|はいいろ}で、{空|そら}{全体|ぜんたい}を{平|たい}らな{層|そう}のように{覆|おお}うことがよくあります。{薄|うす}いときは{太陽|たいよう}がぼんやり{見|み}えますが、はっきりした{影|かげ}はできません。{暖|あたた}かい{空気|くうき}が{近|ちか}づいてくるときによく{現|あらわ}れ、そのあと{雨|あめ}になることがあります。'})
reading = ('Från meteorer till regnmoln', [
 'Ovanför troposfären och stratosfären finns fler lager i atmosfären. Mesosfären ligger ungefär 50–85 kilometer upp. Där är det kallare än någon annanstans i atmosfären, ibland nästan minus 90 grader. De flesta små stenar som kommer från rymden brinner upp här. Vi ser dem som en meteor, en snabb ljus linje på himlen.',
 'Ännu högre upp ligger termosfären. Luften är så tunn att det nästan är som i rymden. Här åker rymdstationen ISS runt jorden, ungefär 400 kilometer upp, och även många satelliter.',
 'Moln finns nästan bara i det lägsta lagret, troposfären. Meteorologer delar in molnen i tio huvudtyper efter hur de ser ut och hur högt de ligger. Om man känner igen olika molntyper kan man ofta gissa hur vädret blir.',
 'Högst upp ligger fjädermoln. De är tunna och vita och består av iskristaller. Om de blir fler och tjockare kan det komma regn om ett dygn. På medelhög höjd finns skiktmoln, som täcker himlen som ett jämnt grått lager. Bakom dem ser solen ut som en blek skiva.',
 'Längst ner ligger dimmoln. De är grå och har ingen tydlig form, och de kan dölja toppen på höga hus. Når molnet ända ner till marken kallas det dimma. Regnmoln är tjocka och mörkgrå. De kan ge regn eller snö i många timmar.'],
 [ch('q1', 'detail', 'Var är det kallast i atmosfären?', ['I mesosfären', 'I termosfären', 'I troposfären', 'Nära marken'],
     'Där är det kallare än någon annanstans i atmosfären, ibland nästan minus 90 grader.', '{中間圏|ちゅうかんけん}は{大気|たいき}の{中|なか}でいちばん{寒|さむ}く、マイナス90{度|ど}{近|ちか}くになることもあります。'),
  tf('q2', 'detail', 'Rymdstationen ISS åker runt jorden i termosfären.', True,
     'Här åker rymdstationen ISS runt jorden, ungefär 400 kilometer upp, och även många satelliter.', '{国際宇宙|こくさいうちゅう}ステーションや{多|おお}くの{人工衛星|じんこうえいせい}は、{熱圏|ねつけん}で{地球|ちきゅう}のまわりを{回|まわ}っています。'),
  ch('q3', 'usage', 'Vilken molntyp kan dölja toppen på höga hus?', ['Dimmoln', 'Fjädermoln', 'Skiktmoln', 'Meteor'],
     'De är grå och har ingen tydlig form, och de kan dölja toppen på höga hus.', '{低|ひく}い{灰色|はいいろ}の「dimmoln（{層雲|そううん}）」は、{高|たか}い{建物|たてもの}の{上|うえ}の{部分|ぶぶん}を{隠|かく}すことがあります。'),
  tf('q4', 'inference', 'Om fjädermolnen blir fler och tjockare kan man vänta sig regn.', True,
     'Om de blir fler och tjockare kan det komma regn om ett dygn.', '{巻雲|けんうん}が{増|ふ}えて{厚|あつ}くなると、{一日|いちにち}ぐらいで{雨|あめ}になることがあります。'),
  ch('q5', 'detail', 'Vad består fjädermoln av?', ['Iskristaller', 'Små stenar', 'Rök', 'Stora regndroppar'],
     'De är tunna och vita och består av iskristaller.', '{巻雲|けんうん}は{薄|うす}くて{白|しろ}く、{氷晶|ひょうしょう}でできています。')])
conv = ('Ni pratar om himlen, molnen och rymden.',
 ['Vilka molntyper ser du på himlen i dag?', 'Har du sett en meteor? Var var du då?',
  'Använder du molnen för att gissa hur vädret blir?', 'Skulle du vilja resa ut i rymden? Varför eller varför inte?'])
fd(69, 'molntyper', 'Molntyper', '{雲|くも}の{種類|しゅるい}',
   'Lär dig beskriva atmosfärens övre lager och känna igen olika molntyper, så att du kan säga något om hur vädret kan bli.',
   '{大気|たいき}の{上|うえ}のほうの{層|そう}について{説明|せつめい}し、いろいろな{雲|くも}の{種類|しゅるい}を{見分|みわ}けて、{天気|てんき}がどうなりそうかを{言|い}えるようになります。',
   'B2', reading, conv, tags=['meteorologi', 'moln', 'atmosfär'])
