import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.penningpolitik.1', explanation={
    'sv': 'Penningpolitik är det som Riksbanken gör för att påverka hur mycket pengarna är värda. Det viktigaste verktyget är styrräntan. Om priserna stiger för snabbt höjer Riksbanken räntan, och om ekonomin är svag kan den sänka räntan. Regeringen får inte bestämma över penningpolitiken.',
    'ja': '「penningpolitik（{金融政策|きんゆうせいさく}）」は、お{金|かね}の{価値|かち}に{影響|えいきょう}を{与|あた}えるために{中央銀行|ちゅうおうぎんこう}が{行|おこな}うことです。いちばん{大切|たいせつ}な{道具|どうぐ}は{政策金利|せいさくきんり}です。{物価|ぶっか}が{速|はや}く{上|あ}がりすぎると{金利|きんり}を{上|あ}げ、{経済|けいざい}が{弱|よわ}いと{金利|きんり}を{下|さ}げることがあります。{政府|せいふ}は{金融政策|きんゆうせいさく}を{決|き}めることができません。'})
reading = ('Räntan, staten och ditt konto', [
 'I Sverige är det Riksbanken som ansvarar för penningpolitiken. Målet är prisstabilitet, alltså att priserna inte ska stiga eller sjunka för snabbt. Sedan 1990-talet har Riksbanken ett inflationsmål på två procent per år. Regeringen får inte bestämma över penningpolitiken.',
 'Riksbankens viktigaste verktyg är styrräntan. Om priserna stiger för snabbt höjer Riksbanken styrräntan. Det kallas ibland en åtstramning, eftersom det blir dyrare att låna och människor köper mindre. Om priserna i stället sjunker under en längre tid kallas det deflation. Japan hade deflation under många år. Det kan låta bra, men om alla väntar med att köpa säljer företagen mindre.',
 'Staten har också en egen ekonomi. Om staten gör av med mer pengar än den får in i skatt måste den låna, och då växer statsskulden. Efter krisen i början av 1990-talet var statsskulden mycket stor. Då kom flera år av åtstramningar: staten minskade sina utgifter och höjde en del skatter. I dag har Sverige en ganska låg statsskuld jämfört med många andra länder.',
 'Räntan påverkar också vanliga människors pengar. Nästan alla vuxna i Sverige har ett bankkonto, och många har både ett lönekonto och ett sparkonto. Lönen kommer in på lönekontot, och därifrån betalar man räkningar. På sparkontot får man ränta på sina pengar. När styrräntan är hög brukar bankerna ge högre ränta på sparkonton, och när den är låg blir räntan på sparkontot också låg.',
 'Den som vill öppna ett konto måste visa legitimation och svara på frågor om sina pengar, till exempel var de kommer ifrån. Enligt lagen måste banken nämligen veta vilka kunderna är.'],
 [ch('q1', 'detail', 'Hur stort är Riksbankens inflationsmål?', ['Två procent per år', 'Noll procent per år', 'Fem procent per år', 'Tio procent per år'],
     'Sedan 1990-talet har Riksbanken ett inflationsmål på två procent per år.', 'インフレ{目標|もくひょう}は{年|ねん}2パーセントです。'),
  ch('q2', 'usage', 'Vilket ord passar? När priserna sjunker under en längre tid kallas det …', ['deflation', 'inflation', 'åtstramning', 'prisstabilitet'],
     'Om priserna i stället sjunker under en längre tid kallas det deflation.', '{物価|ぶっか}が{長|なが}い{間|あいだ}{下|さ}がり{続|つづ}けることを「deflation（デフレ）」と{言|い}います。'),
  tf('q3', 'inference', 'När styrräntan sjunker får man ofta mindre ränta på sitt sparkonto.', True,
     'När styrräntan är hög brukar bankerna ge högre ränta på sparkonton, och när den är låg blir räntan på sparkontot också låg.', '{政策金利|せいさくきんり}が{低|ひく}いと、{貯蓄口座|ちょちくこうざ}の{金利|きんり}も{低|ひく}くなります。'),
  tf('q4', 'detail', 'Lönen kommer oftast in på sparkontot.', False,
     'Lönen kommer in på lönekontot, och därifrån betalar man räkningar.', '{給料|きゅうりょう}は{給与振込口座|きゅうよふりこみこうざ}に{入|はい}ります。'),
  ch('q5', 'inference', 'Varför växer statsskulden?', ['Staten gör av med mer pengar än den får in', 'Riksbanken höjer styrräntan', 'Priserna sjunker under en längre tid', 'Fler människor öppnar sparkonton'],
     'Om staten gör av med mer pengar än den får in i skatt måste den låna, och då växer statsskulden.', '{国|くに}が{税収|ぜいしゅう}より{多|おお}くのお{金|かね}を{使|つか}うと、お{金|かね}を{借|か}りなければならず、{借金|しゃっきん}が{増|ふ}えます。')])
conv = ('Ni pratar om räntor, priser och hur ni sköter era egna pengar.',
 ['Har du märkt att priserna har stigit eller sjunkit de senaste åren? Vad har blivit dyrare?', 'Vad tror du händer i ett land som har deflation under många år?',
  'Hur många bankkonton har du, och vad använder du dem till?', 'Hur går det till att öppna ett konto i Japan jämfört med i Sverige?'])
fd(8, 'penningpolitik-och-sparande', 'Penningpolitik och eget sparande', '{金融政策|きんゆうせいさく}と{自分|じぶん}の{貯金|ちょきん}',
   'Lär dig förklara hur Riksbanken arbetar för stabila priser, varför staten ibland måste spara och hur räntan påverkar dina egna konton.',
   'スウェーデン{国立|こくりつ}{銀行|ぎんこう}が{物価|ぶっか}を{安定|あんてい}させるために{何|なに}をするか、{国|くに}がなぜ{支出|ししゅつ}を{減|へ}らすことがあるのか、そして{金利|きんり}が{自分|じぶん}の{口座|こうざ}にどう{影響|えいきょう}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'bank'])
