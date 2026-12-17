import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.klädstil.1', explanation={'sv': 'Klädstil är hur en person brukar klä sig, till exempel enkelt, färgglatt eller fint. Den visar ofta något om personen.',
    'ja': '「klädstil」は、シンプル、カラフル、きちんとしたなど、その{人|ひと}がいつもどんな{服|ふく}を{着|き}るかということです。その{人|ひと}らしさがよく{表|あらわ}れます。'})
reading = ('Mias nya stil', [
 'Mia är tretton år och har börjat intressera sig för mode. Hon läser om kläder på nätet och tittar på andras outfits.',
 '– Pappa, din skjorta är omodern, säger hon. – Den är tidlös, svarar Erik. – Nej, den ser gammal ut, säger Mia.',
 'Mia vill ha en egen klädstil. Hon tycker att det som är populärt just nu är roligt, men hon vill inte se ut som alla andra.',
 'I dag har hon på sig en stor svart kavaj, en vit t-shirt och jeans. – Vilken snygg outfit! säger Aiko. Svart är klädsamt på dig.',
 'Leo bryr sig inte om mode. Han vill bara ha sportiga kläder som är sköna att springa i.',
 'Farfar Lars kommer på besök. Han klär sig alltid fint och är välklädd, med kavaj och slips. – Du är stilig, farfar, säger Mia. Men hennes favoritplagg är ändå en gammal kofta som var farmors.'],
 [ch('q1', 'detail', 'Vad tycker Mia om Eriks skjorta?', ['Att den är omodern', 'Att den är snygg', 'Att den är tidlös', 'Att den är för stor'],
     '– Pappa, din skjorta är omodern, säger hon.', 'ミアは、お{父|とう}さんのシャツが{時代遅|じだいおく}れだと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad menar Erik när han säger att skjortan är tidlös?', ['Att den alltid ser bra ut, oavsett mode', 'Att den är ny', 'Att den är gammal och ful', 'Att den är för liten'],
     '– Den är tidlös, svarar Erik.', 'エリックは、シャツが{流行|りゅうこう}に{関係|かんけい}なく、いつもすてきに{見|み}えると{言|い}いたいのです。'),
  tf('q3', 'detail', 'Mia vill se ut som alla andra.', False,
     'Hon tycker att det som är populärt just nu är roligt, men hon vill inte se ut som alla andra.', 'ミアは{流行|りゅうこう}を{楽|たの}しんでいますが、みんなと{同|おな}じには{見|み}られたくありません。'),
  ch('q4', 'detail', 'Hur är farfar Lars klädd?', ['Med kavaj och slips', 'I t-shirt och jeans', 'I sportiga kläder', 'I en gammal kofta'],
     'Han klär sig alltid fint och är välklädd, med kavaj och slips.', 'ラーシュおじいさんはジャケットにネクタイ{姿|すがた}で、いつもきちんとした{服装|ふくそう}です。'),
  tf('q5', 'inference', 'Mia tycker om gamla kläder också.', True,
     'Men hennes favoritplagg är ändå en gammal kofta som var farmors.', 'ミアのお{気|き}に{入|い}りは、おばあさんのものだった{古|ふる}いカーディガンです。')])
conv = ('Ni beskriver kläder och stil: era egna outfits, er klädstil och vad som är populärt i Sverige och Japan.',
 ['Hur skulle du beskriva din klädstil?', 'Vilket är ditt favoritplagg? Varför?', 'Vad är populärt att ha på sig i Japan just nu?', 'Vilka kläder tycker du är tidlösa?'])
v3(27, 'att-beskriva-en-outfit', 'Att beskriva en outfit', 'コーディネートを{描写|びょうしゃ}する',
   'Lär dig beskriva hur någon är klädd, säga vad du tycker om kläder och mode, och berätta hur du själv vill klä dig.',
   '{人|ひと}の{服装|ふくそう}を{描写|びょうしゃ}し、{服|ふく}やファッションについての{意見|いけん}を{言|い}い、{自分|じぶん}がどんな{服|ふく}を{着|き}たいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kläder'])
