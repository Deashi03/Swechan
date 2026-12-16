import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ateljé.1', explanation={
    'sv': 'En ateljé är ett rum där man arbetar med händerna, till exempel med att måla eller med att laga gamla föremål. En ateljé har ofta stora fönster och mycket ljus. På ett museum ligger ateljén där gamla föremål lagas oftast bakom utställningarna, där besökarna inte kommer in. Ordet kommer från franska.',
    'ja': '「ateljé」は、{絵|え}を{描|か}いたり{古|ふる}い{物|もの}を{修理|しゅうり}したりと、{手|て}で{作業|さぎょう}をする{部屋|へや}です。たいてい{大|おお}きな{窓|まど}があって、とても{明|あか}るいです。{博物館|はくぶつかん}では、{古|ふる}い{物|もの}を{修理|しゅうり}するアトリエはふつう{展示|てんじ}の{裏|うら}にあり、{来館者|らいかんしゃ}は{入|はい}れません。フランス{語|ご}から{来|き}た{言葉|ことば}です。'})
fix('s.terrakotta.1', explanation={
    'sv': 'Terrakotta är lera som har bränts i en ugn men som inte har fått någon blank yta. Den är ofta rödbrun och inte helt slät. I Japan finns gamla figurer av terrakotta vid gravarna. Lera är det mjuka materialet före bränningen; terrakotta är resultatet efteråt.',
    'ja': 'テラコッタは、かまで{焼|や}いた{粘土|ねんど}で、つやのある{表面|ひょうめん}がありません。たいてい{赤茶色|あかちゃいろ}で、{表面|ひょうめん}は{少|すこ}しざらざらしています。{日本|にほん}には{古墳|こふん}の{近|ちか}くに{古|ふる}い{素焼|すや}きの{人形|にんぎょう}（{埴輪|はにわ}）があります。「lera」は{焼|や}く{前|まえ}のやわらかい{材料|ざいりょう}で、テラコッタは{焼|や}いたあとのものです。'})

reading = ('Ett huvud i lera', [
 'Naoko går en kvällskurs i skulptur i en ateljé i Göteborg. Läraren Lars är skulptör och har gjort flera statyer i staden. Första kvällen får alla en stor bit lera.',
 'Först ska de knåda leran så att den blir mjuk och lätt att forma. Sedan böjer de ståltråd som ska sitta inuti figuren och hålla upp leran.',
 'Naoko vill skulptera en byst av sin man Kenji. Han sitter modell en kväll i veckan och får inte prata. Hon formar näsan och munnen med händerna och ett litet verktyg av trä.',
 'Lars varnar: om leran torkar för snabbt kan den spricka. Därför lägger Naoko plast över bysten efter varje kurskväll.',
 'Kursen slutar med en avgjutning i gips. Lars visar också en relief och några små figurer i terrakotta. – I Kina hittade man 1974 tusentals soldater i terrakotta i naturlig storlek, berättar han. Naoko tänker på de gamla figurerna av bränd lera i Japan. Nu står bysten av Kenji på en sockel i hallen.',
 ], [
  ch('q1', 'detail', 'Vad gör deltagarna först med leran?', ['De knådar den', 'De bränner den', 'De målar den', 'De häller den i en form'],
     'Först ska de knåda leran så att den blir mjuk och lätt att forma.', 'まず{粘土|ねんど}をこねて、やわらかくします。'),
  ch('q2', 'detail', 'Varför böjer de ståltråd?', ['Den ska hålla upp leran inuti figuren', 'Den ska skära leran i bitar', 'Den ska hänga figuren på väggen', 'Den ska göra leran blank'],
     'Sedan böjer de ståltråd som ska sitta inuti figuren och hålla upp leran.', '{針金|はりがね}は{像|ぞう}の{中|なか}で{粘土|ねんど}を{支|ささ}えます。'),
  ch('q3', 'usage', 'Vad betyder det att Kenji sitter modell?', ['Han sitter stilla så att Naoko kan skulptera honom', 'Han lär sig att skulptera', 'Han säljer skulpturer', 'Han bygger en modell av ett hus'],
     'Han sitter modell en kväll i veckan och får inte prata.', 'ケンジはナオコのために、じっと{座|すわ}ってモデルになります。'),
  tf('q4', 'detail', 'Naoko lägger plast över bysten så att leran inte torkar för snabbt.', True,
     'Därför lägger Naoko plast över bysten efter varje kurskväll.', '{粘土|ねんど}が{早|はや}く{乾|かわ}いてひびが{入|はい}らないようにするためです。'),
  tf('q5', 'inference', 'Soldaterna som man hittade i Kina var mindre än riktiga människor.', False,
     '– I Kina hittade man 1974 tusentals soldater i terrakotta i naturlig storlek, berättar han.', '{兵士|へいし}の{像|ぞう}は{実物大|じつぶつだい}でした。'),
 ])
conv = ('Ni pratar om att skulptera och om skulpturer som ni har sett.',
 ['Har du någon gång skulpterat eller modellerat i lera?', 'Vilken staty eller byst i din stad känner du till?', 'Skulle du vilja sitta modell för en skulptör? Varför eller varför inte?', 'Vad tycker du om gamla figurer av bränd lera, till exempel i Japan?'])
v2(262, 'skulptera-i-lera-pa-kurs', 'Skulptera i lera', '{粘土|ねんど}で{彫刻|ちょうこく}を{作|つく}る',
   'Lär dig berätta hur man formar en skulptur i lera på en kurs och beskriva olika sorters skulpturer.',
   'コースで{粘土|ねんど}の{彫刻|ちょうこく}をどうやって{作|つく}るかを{話|はな}し、いろいろな{種類|しゅるい}の{彫刻|ちょうこく}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['konst', 'skulptur', 'hantverk'])
