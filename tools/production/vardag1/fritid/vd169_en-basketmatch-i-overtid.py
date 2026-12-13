import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.dribbla.1', defSv='Föra bollen framåt genom att slå den mot golvet eller sparka den lite i taget, så att man har kvar den hela tiden.',
    defJa='ボールを{床|ゆか}について、または{少|すこ}しずつ{蹴|け}りながら、{自分|じぶん}のボールにしたまま{前|まえ}に{進|すす}む。')
fix('s.skjuta.1', examples=[{'sv': 'Jägaren sköt ett stort djur i skogen.', 'ja': '{猟師|りょうし}は{森|もり}で{大|おお}きな{動物|どうぶつ}を{撃|う}ちました。'}])
reading = ('Lisas viktiga match', [
 'Lisa spelar basket i ett lag i Västerås. På lördag har laget en viktig match, och hon har bjudit sin japanska kollega Naoko att titta. Naoko har aldrig sett en basketmatch i Sverige.',
 'Matchen börjar snabbt. Lisa dribblar förbi två spelare och skjuter, men bollen går inte i korgen. Hon försöker igen och träffar. Efter halva matchen leder det andra laget med sex poäng.',
 'Då tar Lisas tränare timeout. Laget samlas runt honom, och han pratar snabbt och pekar. När spelet börjar igen spelar laget mycket bättre. Lisa sätter en trepoängare från långt håll.',
 'När det är en minut kvar står det lika. En spelare i det andra laget gör fel mot Lisa, och hon får två straffkast. Hon sätter bara det ena. Sedan får det andra laget ett straffkast och sätter det. Det står lika när tiden är slut, så matchen går till övertid.',
 'I övertiden är Lisas lag starkast och vinner med fem poäng. – Ingen tycker om att förlora, säger Lisa efteråt. Men i dag var det vi som vann! Naoko lovar att komma och titta igen.'],
 [ch('q1', 'detail', 'Vad hände första gången Lisa sköt?', ['Bollen gick inte i korgen', 'Hon satte en trepoängare', 'Hon fick två straffkast', 'Tränaren tog timeout'],
     'Lisa dribblar förbi två spelare och skjuter, men bollen går inte i korgen.', 'リサはドリブルで{二人|ふたり}をかわしてシュートしましたが、ボールはゴールに{入|はい}りませんでした。'),
  ch('q2', 'usage', 'Varför tar tränaren timeout?', ['För att prata med laget om hur de ska spela', 'För att matchen är slut', 'För att Lisa ska skjuta straffkast', 'För att det står lika'],
     'Laget samlas runt honom, och han pratar snabbt och pekar.', 'チームが{集|あつ}まり、コーチが{指|さ}し{示|しめ}しながら{作戦|さくせん}を{話|はな}します。タイムアウトはそのための{短|みじか}い{休|やす}みです。'),
  tf('q3', 'inference', 'Lisas lag ledde efter halva matchen.', False,
     'Efter halva matchen leder det andra laget med sex poäng.', '{前半|ぜんはん}が{終|お}わったとき、リードしていたのは{相手|あいて}チームでした。'),
  tf('q4', 'detail', 'Lisa satte båda sina straffkast.', False,
     'Hon sätter bara det ena.', 'リサが{決|き}めたフリースローは{一本|いっぽん}だけでした。'),
  ch('q5', 'inference', 'Varför gick matchen till övertid?', ['Det stod lika när tiden var slut', 'Lisa ville spela mer', 'Tränaren tog timeout', 'Det andra laget ledde'],
     'Det står lika när tiden är slut, så matchen går till övertid.', '{時間|じかん}が{終|お}わったときに{同点|どうてん}だったので、{延長|えんちょう}になりました。')])
conv = ('Ni pratar om basket och om att titta på sport.',
 ['Har du spelat basket? Vad var svårast?', 'Har du sett en match som gick till övertid? Hur kändes det?',
  'Hur känns det att förlora en viktig match?', 'Vilka sporter är populärast att titta på i Japan och i Sverige?'])
vd(169, 'en-basketmatch-i-overtid', 'En basketmatch i övertid', '{延長戦|えんちょうせん}になったバスケの{試合|しあい}',
   'Lär dig att berätta om en basketmatch: hur spelarna gör poäng, vad som händer när det står lika och vem som vinner.',
   'バスケットボールの{試合|しあい}について、{選手|せんしゅ}がどうやって{点|てん}を{取|と}るか、{同点|どうてん}のときにどうなるか、どちらが{勝|か}つかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'bollsport'])
