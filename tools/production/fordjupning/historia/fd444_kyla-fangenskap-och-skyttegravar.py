import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Soldatens liv i två krig', [
 'Hur var det att vara soldat förr? I den här texten jämför vi karolinerna i början av 1700-talet med soldaterna i första världskriget, tvåhundra år senare.',
 'I Karl XII:s armé fanns grenadjärer, starka soldater som valdes ut bland de bästa. Från början kastade de små granater med handen. Officerarna bar ofta en värja, ett smalt och rakt svärd. Med armén följde också fältpräster. Varje dag höll de bön, och före ett slag bad soldaterna tillsammans. Tron var en viktig del av soldatens liv.',
 'Kriget mot tsaren i Ryssland blev mycket svårt. Vintern 1708–1709 var en av de kallaste på flera hundra år. Många soldater blev förfrusna, och en del förlorade fingrar och tår. Efter nederlaget vid Poltava hamnade tusentals karoliner i fångenskap i Ryssland. Ännu värre var det i Norge 1718–1719. Efter kungens död började en armé ett återtåg över fjällen mitt i vintern, och tusentals soldater dog av kylan i snön.',
 'I första världskriget var kriget helt annorlunda. På västfronten, i Belgien och Frankrike, grävde båda sidor ner sig i långa skyttegravar. Där bodde soldaterna i månader, i lera och vatten. Framför skyttegravarna satte man upp taggtråd i flera rader, så att ingen skulle kunna springa fram. Fronten rörde sig nästan inte på fyra år.',
 'De två krigen skiljer sig mycket åt, men en sak var lika: de flesta soldater dog inte i stora slag. De dog av kyla, sjukdomar och av att leva länge under svåra förhållanden.'],
 [ch('q1', 'detail', 'Vad gjorde grenadjärerna från början?', ['De kastade små granater med handen', 'De höll bön före slaget', 'De byggde skyttegravar', 'De red på hästar'],
     'Från början kastade de små granater med handen.', '{擲弾兵|てきだんへい}はもともと、{小|ちい}さな{手榴弾|しゅりゅうだん}を{手|て}で{投|な}げていました。'),
  ch('q2', 'usage', 'Vad gjorde fältprästerna i armén?', ['De höll bön varje dag', 'De tog hand om sår', 'De ledde anfallen', 'De bar värjor'],
     'Varje dag höll de bön, och före ett slag bad soldaterna tillsammans.', '{従軍牧師|じゅうぐんぼくし}は{毎日|まいにち}お{祈|いの}りをし、{戦|たたか}いの{前|まえ}には{兵士|へいし}たちが{一緒|いっしょ}に{祈|いの}りました。'),
  tf('q3', 'detail', 'Under återtåget i Norge dog tusentals soldater av kylan.', True,
     'Efter kungens död började en armé ett återtåg över fjällen mitt i vintern, och tusentals soldater dog av kylan i snön.', '{王|おう}の{死後|しご}、{軍|ぐん}は{真冬|まふゆ}に{山|やま}を{越|こ}えて{退却|たいきゃく}し、{何千人|なんぜんにん}もの{兵士|へいし}が{雪|ゆき}の{中|なか}で{凍死|とうし}しました。'),
  ch('q4', 'inference', 'Varför satte man upp taggtråd framför skyttegravarna?', ['Så att ingen skulle kunna springa fram', 'Så att soldaterna kunde hänga upp kläder', 'Så att vattnet skulle rinna bort', 'Så att fronten skulle röra sig'],
     'Framför skyttegravarna satte man upp taggtråd i flera rader, så att ingen skulle kunna springa fram.', '{誰|だれ}も{前|まえ}へ{走|はし}って{来|こ}られないように、{塹壕|ざんごう}の{前|まえ}に{有刺鉄線|ゆうしてっせん}を{何列|なんれつ}も{張|は}りました。'),
  tf('q5', 'inference', 'Enligt texten dog de flesta soldater i stora slag.', False,
     'De två krigen skiljer sig mycket åt, men en sak var lika: de flesta soldater dog inte i stora slag.', '{二|ふた}つの{戦争|せんそう}は{大|おお}きく{違|ちが}いますが、{兵士|へいし}の{多|おお}くが{大|おお}きな{戦|たたか}いで{死|し}んだのではない{点|てん}は{同|おな}じでした。')])
conv = ('Ni jämför livet som soldat i två olika krig.',
 ['Vad tror du var svårast för soldaterna: kylan eller livet i skyttegraven?', 'Varför tror du att tron var så viktig för karolinerna?',
  'Vad vet du om första världskriget från skolan?', 'Hur minns man soldater från gamla krig i Japan?'])
fd(444, 'kyla-fangenskap-och-skyttegravar', 'Kyla, fångenskap och skyttegravar', '{寒|さむ}さ、{捕虜生活|ほりょせいかつ}、{塹壕|ざんごう}',
   'Lär dig beskriva hur karolinerna levde och led i kyla och fångenskap, och hur soldaterna i första världskriget levde i skyttegravarna. Du kan också jämföra de två krigen.',
   'カロリン{兵|へい}が{寒|さむ}さや{捕虜生活|ほりょせいかつ}の{中|なか}でどう{暮|く}らし、{苦|くる}しんだか、また{第一次世界大戦|だいいちじせかいたいせん}の{兵士|へいし}が{塹壕|ざんごう}でどう{暮|く}らしたかを{説明|せつめい}できるようになります。{二|ふた}つの{戦争|せんそう}を{比|くら}べることもできます。',
   'C1', reading, conv, tags=['historia', 'krig', 'stormaktstiden'])
