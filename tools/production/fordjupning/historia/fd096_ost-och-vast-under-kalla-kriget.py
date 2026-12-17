import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.östblocket.1', explanation={
 'sv': 'Ett block är här en grupp länder som håller ihop. Länderna i östblocket hade egna regeringar, men Sovjetunionen bestämde mycket. När folket i Ungern 1956 försökte bli fritt, skickade Sovjetunionen in sin armé.',
 'ja': 'ここでの「block」は、まとまっている{国|くに}のグループのことです。{東側諸国|ひがしがわしょこく}にはそれぞれの{政府|せいふ}がありましたが、ソ{連|れん}が{多|おお}くのことを{決|き}めていました。1956{年|ねん}にハンガリーの{人々|ひとびと}が{自由|じゆう}になろうとしたとき、ソ{連|れん}は{軍隊|ぐんたい}を{送|おく}り{込|こ}みました。'})
reading = ('En värld delad i två', [
 'Under kalla kriget stod två system mot varandra. Sovjetunionen byggde sitt samhälle på kommunismen. Där ägde staten fabrikerna, och bara ett parti fick finnas. USA och dess vänner byggde i stället på demokrati och privata företag.',
 'Europa delades i två delar. I öster låg östblocket, och i väster låg västvärlden. År 1961 byggdes Berlinmuren mitt genom staden. Många familjer kunde inte träffas på många år, och den som försökte fly över muren kunde bli skjuten.',
 'Båda supermakterna byggde kärnvapen, och kapprustningen pågick i många år. På 1980-talet hade de tillsammans mer än 60 000 kärnvapen. Tanken var avskräckning: ingen skulle våga börja ett krig, eftersom båda sidor skulle förstöras. Hösten 1962 var världen mycket nära ett krig med kärnvapen, när Sovjetunionen hade placerat kärnvapen på Kuba.',
 'Kampen fördes också på andra sätt. Spioner tog reda på motståndarens hemligheter. År 1957 skickade Sovjetunionen upp den första satelliten, Sputnik, och rymdkapplöpningen började. År 1969 landade människor från USA på månen.',
 'På 1970-talet kom en period av avspänning. Supermakterna skrev avtal om att inte bygga fler av vissa kärnvapen, och det blev lättare att resa mellan öst och väst. Den 9 november 1989 föll Berlinmuren, och snart var kalla kriget slut.',
 ], [
  ch('q1', 'detail', 'Vem ägde fabrikerna i Sovjetunionen?', ['Staten', 'Arbetarna själva', 'Privata företag', 'USA'],
     'Där ägde staten fabrikerna, och bara ett parti fick finnas.', 'そこでは{国家|こっか}が{工場|こうじょう}を{所有|しょゆう}し、{政党|せいとう}は{一|ひと}つしか{許|ゆる}されませんでした。'),
  ch('q2', 'usage', 'Vad var tanken med avskräckning?', ['Ingen skulle våga börja ett krig', 'Länderna skulle resa mer', 'Spioner skulle ta reda på hemligheter', 'Man skulle bygga färre vapen'],
     'Tanken var avskräckning: ingen skulle våga börja ett krig, eftersom båda sidor skulle förstöras.', '{抑止|よくし}の{考|かんが}えとは、{両方|りょうほう}が{破壊|はかい}されるので、{誰|だれ}も{戦争|せんそう}を{始|はじ}めようとしない、というものでした。'),
  ch('q3', 'detail', 'Vad hände år 1957?', ['Sovjetunionen skickade upp den första satelliten', 'Berlinmuren föll', 'Människor landade på månen', 'Berlinmuren byggdes'],
     'År 1957 skickade Sovjetunionen upp den första satelliten, Sputnik, och rymdkapplöpningen började.', '1957{年|ねん}にソ{連|れん}が{最初|さいしょ}の{人工衛星|じんこうえいせい}スプートニクを{打|う}ち{上|あ}げ、{宇宙開発競争|うちゅうかいはつきょうそう}が{始|はじ}まりました。'),
  tf('q4', 'inference', 'Det var farligt att försöka ta sig över Berlinmuren.', True,
     'Många familjer kunde inte träffas på många år, och den som försökte fly över muren kunde bli skjuten.', '{多|おお}くの{家族|かぞく}が{何年|なんねん}も{会|あ}えず、{壁|かべ}を{越|こ}えて{逃|に}げようとした{人|ひと}は{撃|う}たれることもありました。'),
  tf('q5', 'detail', 'Under avspänningen blev det svårare att resa mellan öst och väst.', False,
     'Supermakterna skrev avtal om att inte bygga fler av vissa kärnvapen, och det blev lättare att resa mellan öst och väst.', '{超大国|ちょうたいこく}は、ある{種類|しゅるい}の{核兵器|かくへいき}をこれ{以上|いじょう}{作|つく}らないという{条約|じょうやく}を{結|むす}び、{東|ひがし}と{西|にし}の{間|あいだ}の{旅行|りょこう}もしやすくなりました。'),
 ])
conv = ('Ni pratar om kalla kriget och om vad som finns kvar av det i dag.',
 ['Fungerar avskräckning, tycker du? Varför eller varför inte?', 'Vad tror du att det betydde för en familj att bo på var sin sida om Berlinmuren?',
  'Varför tror du att rymdkapplöpningen var så viktig för supermakterna?', 'Hur märktes kalla kriget i Japan?'])
fd(96, 'ost-och-vast-under-kalla-kriget', 'Öst och väst under kalla kriget', '{冷戦|れいせん}の{東|ひがし}と{西|にし}',
   'Lär dig berätta hur Europa och världen var delade under kalla kriget, hur supermakterna tävlade om vapen och rymden och hur spänningen till slut minskade.',
   '{冷戦|れいせん}の{間|あいだ}、ヨーロッパと{世界|せかい}がどのように{分|わ}かれていたか、{超大国|ちょうたいこく}が{兵器|へいき}や{宇宙|うちゅう}でどう{競|きそ}い{合|あ}ったか、そして{緊張|きんちょう}が{最後|さいご}にどうやわらいだかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'kalla kriget'])
