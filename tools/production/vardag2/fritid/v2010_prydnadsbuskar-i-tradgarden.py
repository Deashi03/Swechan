import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.syren.1', defSv='En stor buske med små blåröda eller vita blommor som luktar mycket gott i början av sommaren.',
    defJa='{初夏|しょか}に、とてもいい{香|かお}りのする{小|ちい}さな{紫色|むらさきいろ}や{白|しろ}の{花|はな}を{咲|さ}かせる{大|おお}きな{低木|ていぼく}。')
fix('s.ros.1', defSv='En buske med vackra blommor som ofta luktar gott. Grenarna har ofta taggar.',
    defJa='よくいい{香|かお}りのする、きれいな{花|はな}を{咲|さ}かせる{低木|ていぼく}。{枝|えだ}にとげがあることが{多|おお}い。')
fix('s.kart.1', explanation={'sv': 'En kart är en liten frukt som inte är mogen än. Kartar är ofta hårda, gröna och sura. Ordet används mest om äpplen, päron och plommon. Den som äter mycket kart kan få ont i magen.',
    'ja': '「kart」は、まだ{熟|じゅく}していない{小|ちい}さな{実|み}です。{硬|かた}くて{緑色|みどりいろ}で、すっぱいことが{多|おお}いです。{主|おも}にリンゴ、ナシ、プラムについて{使|つか}います。{青|あお}い{実|み}をたくさん{食|た}べると、おなかが{痛|いた}くなることがあります。'})

reading = ('Buskarna i den nya trädgården', [
 'I april flyttar Yuki och Johan till ett gammalt hus med trädgård. Vid trappan står flera prydnadsbuskar. Den första som blommar är en forsythia med starkt gula blommor.',
 'Grannen Gunnar kommer över och hälsar. Han berättar om buskarna. – Den stora busken vid staketet är en syren. I juni blommar den, och då luktar det gott i hela trädgården.',
 'Vid husets hörn växer en gammal ros. – Akta dig, den är taggig, säger Gunnar. På hösten får den röda nypon, och dem kan man koka soppa på. Längre bort står en hagtorn med vassa taggar.',
 'I juli sitter det små gröna kartar på det gamla äppelträdet. Johans syster kommer på besök med sina barn, och de vill genast smaka. – Vänta till september, säger Johan. Nu är de bara sura och hårda.',
 'Yuki tycker mest om rosen. När den blommar klipper hon några rosor och sätter dem i en vas, men hon har alltid handskar på sig, för en tagg i fingret gör ont.',
 ], [
  ch('q1', 'detail', 'Vilken buske blommar först i trädgården?', ['Forsythian', 'Syrenen', 'Rosen', 'Hagtornen'],
     'Den första som blommar är en forsythia med starkt gula blommor.', '{最初|さいしょ}に{咲|さ}くのは、{鮮|あざ}やかな{黄色|きいろ}い{花|はな}のレンギョウです。'),
  ch('q2', 'detail', 'När blommar syrenen, enligt Gunnar?', ['I juni', 'I april', 'I augusti', 'På hösten'],
     'I juni blommar den, och då luktar det gott i hela trädgården.', 'グンナルによると、ライラックは6{月|がつ}に{咲|さ}きます。'),
  ch('q3', 'usage', 'Varför säger Gunnar att Yuki ska akta sig för rosen?', ['Den är taggig', 'Den är giftig', 'Den är mycket gammal', 'Den har getingar'],
     '– Akta dig, den är taggig, säger Gunnar.', 'バラにはとげがあるので、{気|き}をつけるように{言|い}います。'),
  tf('q4', 'inference', 'Barnen får äta av äpplena i juli.', False,
     '– Vänta till september, säger Johan.', 'ヨハンは、リンゴはまだ{青|あお}い{実|み}ですっぱいので、9{月|がつ}まで{待|ま}つように{言|い}います。'),
  tf('q5', 'detail', 'Yuki har handskar när hon klipper rosor.', True,
     'När den blommar klipper hon några rosor och sätter dem i en vas, men hon har alltid handskar på sig, för en tagg i fingret gör ont.', 'とげが{指|ゆび}に{刺|さ}さると{痛|いた}いので、ユキはいつも{手袋|てぶくろ}をはめています。'),
 ])
conv = ('Ni pratar om buskar och blommor i trädgårdar och parker.',
 ['Vilka buskar eller blommor tycker du om? Varför?', 'Vilka blommor visar att våren har kommit i Japan och i Sverige?', 'Har du plockat nypon eller bär någon gång?', 'Vad gör man för att inte skada sig på taggiga växter?'])
v2(10, 'prydnadsbuskar-i-tradgarden', 'Prydnadsbuskar i trädgården', '{庭|にわ}の{観賞用|かんしょうよう}の{低木|ていぼく}',
   'Lär dig berätta om vanliga buskar i en svensk trädgård, när de blommar och vad man ska tänka på när man rör vid dem.',
   'スウェーデンの{庭|にわ}によくある{低木|ていぼく}について、いつ{花|はな}が{咲|さ}くか、{触|さわ}るときに{何|なに}に{気|き}をつけるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'trädgård', 'växter'])
