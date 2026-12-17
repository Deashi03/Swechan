import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.kvalster.1', explanation={'sv': 'Kvalster, eller dammkvalster, är så små att man inte kan se dem. De lever i damm och äter små bitar av hud som vi tappar. Många som har allergi eller problem med luftvägarna blir sämre av kvalster. Det hjälper att vädra, tvätta lakan i 60 grader och inte ha för många mjuka saker i sovrummet.',
    'ja': '「kvalster（{家|いえ}のダニ）」は、{目|め}に{見|み}えないほど{小|ちい}さな{生|い}き{物|もの}です。ほこりの{中|なか}にすみ、{人|ひと}から{落|お}ちた{皮膚|ひふ}のかけらを{食|た}べます。アレルギーや{気道|きどう}の{病気|びょうき}のある{人|ひと}の{多|おお}くはダニで{症状|しょうじょう}が{悪化|あっか}します。{換気|かんき}をする、シーツを60{度|ど}で{洗|あら}う、{寝室|しんしつ}にやわらかいものを{置|お}きすぎない、などが{効果的|こうかてき}です。'})
fix('s.allergisk-reaktion.1', defSv='När kroppen reagerar på något man är allergisk mot, till exempel med utslag eller med att något blir svullet.')
fix('s.anafylaxi.1', explanation={'sv': 'Anafylaxi är den svåraste sortens allergisk reaktion. Den kommer snabbt, ofta inom några minuter, och kan göra halsen svullen, ge svårt att andas, utslag och att man svimmar. Det kan hända av till exempel nötter, mediciner eller getingstick. Man ska ge adrenalin och ringa 112 direkt.',
    'ja': '「anafylaxi」は、もっとも{重|おも}いアレルギー{反応|はんのう}です。{数分|すうふん}で{急|きゅう}に{起|お}こることが{多|おお}く、{喉|のど}の{腫|は}れ・{呼吸困難|こきゅうこんなん}・{発疹|ほっしん}・{気絶|きぜつ}などを{起|お}こします。ナッツ・{薬|くすり}・ハチに{刺|さ}されることなどが{原因|げんいん}になります。すぐにアドレナリンを{注射|ちゅうしゃ}し、112に{電話|でんわ}します。'})
reading = ('Ett mejl från förskolan', [
 'Hej alla föräldrar! Nu börjar pollensäsongen, och många barn och vuxna får hösnuva. Om ert barn nyser mycket och har kliande ögon, prata gärna med oss. Vi kan stänga fönstren när det är mycket pollen i luften.',
 'Vi vill också påminna om att vi har flera barn med pälsdjursallergi. Om ni har katt, hund eller något annat pälsdjur hemma, försök att inte ha på er samma kläder när ni hämtar och lämnar. Hår från djuren kan ge en allergisk reaktion.',
 'Vi tvättar mjukdjuren och kuddarna varje månad. Kvalster trivs i damm och i mjuka saker, och de är allergiframkallande för många. Ni får gärna ta hem ert barns mjukdjur och tvätta det i 60 grader.',
 'Ett av barnen i gruppen Ekorren har mycket svår allergi mot nötter. Ett allergitest har visat att hon kan få anafylaxi, som kan vara livsfarligt. Därför får inga nötter finnas på förskolan, inte heller i fikat på föräldramötet.',
 'All personal har lärt sig använda en adrenalinpenna, och den finns alltid i en låda i köket. Om ni har frågor, ring eller skriv till oss. Varma hälsningar, Anna och Kenji på förskolan Solen'],
 [ch('q1', 'detail', 'Vad kan förskolan göra när det är mycket pollen?', ['Stänga fönstren', 'Ge barnen medicin', 'Stänga förskolan', 'Gå ut mer'],
     'Vi kan stänga fönstren när det är mycket pollen i luften.', '{花粉|かふん}が{多|おお}いときは{窓|まど}を{閉|し}めることができます。'),
  ch('q2', 'usage', 'Varför ska föräldrar med pälsdjur inte ha samma kläder?', ['Hår från djuren kan ge en allergisk reaktion.', 'Kläderna blir smutsiga.', 'Barnen tycker inte om djur.', 'Det luktar illa.'],
     'Hår från djuren kan ge en allergisk reaktion.', '{動物|どうぶつ}の{毛|け}でアレルギー{反応|はんのう}が{起|お}きることがあるからです。'),
  tf('q3', 'detail', 'Förskolan tvättar mjukdjuren varje vecka.', False,
     'Vi tvättar mjukdjuren och kuddarna varje månad.', '{毎週|まいしゅう}ではなく、{毎月|まいつき}{洗|あら}っています。'),
  tf('q4', 'inference', 'Man får inte ta med kakor med nötter till föräldramötet.', True,
     'Därför får inga nötter finnas på förskolan, inte heller i fikat på föräldramötet.', '{保護者会|ほごしゃかい}のお{茶|ちゃ}の{時間|じかん}にもナッツは{禁止|きんし}です。'),
  ch('q5', 'detail', 'Var finns adrenalinpennan?', ['I en låda i köket', 'I barnets väska', 'Hos föräldrarna', 'På vårdcentralen'],
     'All personal har lärt sig använda en adrenalinpenna, och den finns alltid i en låda i köket.', 'アドレナリン{自己注射薬|じこちゅうしゃやく}はいつも{台所|だいどころ}の{引|ひ}き{出|だ}しにあります。')],
)
conv = ('Ni pratar om allergier i vardagen.',
 ['Har du eller någon du känner allergi? Mot vad?', 'Hur märker du att pollensäsongen har börjat?',
  'Vad tycker du om regler mot nötter på förskolor och skolor?', 'Är allergier lika vanliga i Japan som i Sverige, tror du?'])
v4(89, 'allergier-pa-forskolan', 'Allergier i vardagen', '{日常|にちじょう}のアレルギー',
   'Lär dig förstå information om allergier, till exempel från en förskola, och prata om pollen, pälsdjur och svåra allergiska reaktioner.',
   '{保育園|ほいくえん}などからのアレルギーのお{知|し}らせを{理解|りかい}し、{花粉|かふん}・{動物|どうぶつ}・{重|おも}いアレルギー{反応|はんのう}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'allergi'])
