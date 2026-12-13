import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.trolldryck.1', defSv='En dryck i sagor och spel som har en hemlig kraft. I spel dricker man den för att få tillbaka liv eller bli starkare.',
    defJa='{物語|ものがたり}やゲームに{出|で}てくる、ふしぎな{力|ちから}をもつ{飲|の}み{物|もの}。ゲームでは、{体力|たいりょく}を{回復|かいふく}したり{強|つよ}くなったりするために{飲|の}む。')
fix('s.klippa-ut.1', defSv='Ta bort text eller en bild från ett ställe på datorn för att sätta in den någon annanstans.',
    defJa='パソコンで、{文章|ぶんしょう}や{画像|がぞう}をある{場所|ばしょ}から{取|と}り{除|のぞ}いて、{別|べつ}の{場所|ばしょ}に{入|い}れられるようにする。')
fix('s.mall.2', examples=[{'sv': 'Hon ritade av mallen på tyget och klippte ut två likadana bitar.', 'ja': '{彼女|かのじょ}は{型紙|かたがみ}を{布|ぬの}に{写|うつ}して、{同|おな}じ{形|かたち}の{布|ぬの}を{二枚|にまい}{切|き}り{取|と}りました。'}])
reading = ('Ett spel av papper', [
 'Ida och Jonas har gjort ett eget indiespel. Det tog dem två år, och de arbetade på kvällarna efter jobbet. Nu finns spelet som mobilspel, och i dag skriver en tidning om det.',
 'Jonas är gamer och har spelat datorspel sedan han var liten. Han skrev all kod. Ida ritar hellre för hand. Alla figurer i spelet är gjorda av papper: Ida ritade dem med en mall och klippte ut dem med sax. Sedan tog hon bilder av dem.',
 'I spelet ska en liten pappersfigur hitta en skatt längst in i ett gammalt hus. På vägen finns det fiender, men man kan dricka en trolldryck för att bli starkare.',
 'Den svåraste delen är ett tak med stor lutning. Figuren glider hela tiden ner, och man måste hoppa i rätt ögonblick. – Många skriver till oss och klagar på taket, skrattar Ida.',
 'Därför har de nu lagt till en sparpunkt mitt på taket. Spelet sparar där av sig självt, så att man inte måste börja om från början. – Vi vill att spelet ska vara svårt, men inte för svårt, säger Jonas.'],
 [ch('q1', 'detail', 'Hur gjorde Ida figurerna i spelet?', ['Hon klippte ut dem i papper', 'Hon ritade dem på datorn', 'Hon köpte dem', 'Jonas gjorde dem'],
     'Alla figurer i spelet är gjorda av papper: Ida ritade dem med en mall och klippte ut dem med sax.', 'イーダは{型紙|かたがみ}を{使|つか}って{紙|かみ}にキャラクターを{描|か}き、はさみで{切|き}り{抜|ぬ}きました。'),
  tf('q2', 'usage', 'En gamer är en person som spelar mycket datorspel.', True,
     'Jonas är gamer och har spelat datorspel sedan han var liten.', '「gamer」はゲームをたくさんする{人|ひと}のことです。ヨナスは{子|こ}どものころからゲームをしています。'),
  ch('q3', 'detail', 'Vad kan figuren göra för att bli starkare?', ['Dricka en trolldryck', 'Hitta skatten', 'Hoppa från taket', 'Spara spelet'],
     'På vägen finns det fiender, men man kan dricka en trolldryck för att bli starkare.', 'ポーションを{飲|の}むと{強|つよ}くなれます。'),
  tf('q4', 'inference', 'Taket är den lättaste delen i spelet.', False,
     'Den svåraste delen är ett tak med stor lutning.', '{傾|かたむ}きの{大|おお}きい{屋根|やね}が、いちばん{難|むずか}しいところです。'),
  ch('q5', 'inference', 'Varför har de lagt till en sparpunkt?', ['Så att man inte måste börja om från början', 'Så att spelet blir svårare', 'Så att man hittar skatten', 'Så att spelet blir längre'],
     'Spelet sparar där av sig självt, så att man inte måste börja om från början.', 'そこで{自動的|じどうてき}にセーブされるので、{最初|さいしょ}からやり{直|なお}さなくてもよくなりました。')])
conv = ('Ni pratar om spel och om saker som man kan göra själv.',
 ['Spelar du mobilspel? Vilka och när?', 'Har du spelat något indiespel som du tycker om?',
  'Skulle du vilja göra ett eget spel? Hur skulle det vara?', 'Tycker du om att rita, klippa och göra saker för hand?'])
vd(68, 'att-gora-ett-eget-spel', 'Att göra ett eget spel', '{自分|じぶん}でゲームを{作|つく}る',
   'Lär dig att berätta om spel som du spelar eller vill göra, och om hur man gör saker för hand med papper och sax.',
   '{自分|じぶん}が{遊|あそ}ぶゲームや{作|つく}ってみたいゲームについて、また{紙|かみ}とはさみで{手作|てづく}りする{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['spel', 'datorspel', 'fritid', 'hobby'])
