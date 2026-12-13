import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.nostalgisk.1', explanation={
    'sv': 'Nostalgisk är man när man tänker med glädje och lite längtan på hur det var förr. Gamla bilder och låtar kan göra en nostalgisk.',
    'ja': '「nostalgisk」は、{昔|むかし}のことを、うれしさと{少|すこ}しの{恋|こい}しさをもって{思|おも}い{出|だ}しているときの{気持|きも}ちです。{古|ふる}い{写真|しゃしん}や{歌|うた}で「nostalgisk」になることがあります。'})
fix('s.nostalgi.1', explanation={
    'sv': 'Nostalgi är en blandning av glädje och saknad när man tänker på hur det var förr, till exempel i barndomen eller ungdomen. Musik, gamla bilder och mat från barndomen kan väcka nostalgi. Känslan är oftast mjuk och lite söt, inte lika tung som sorg.',
    'ja': '「nostalgi」は、{子|こ}どもの{頃|ころ}や{若|わか}い{頃|ころ}など、{昔|むかし}のことを{思|おも}うときの、うれしさと{寂|さび}しさがまざった{気持|きも}ちです。{音楽|おんがく}・{古|ふる}い{写真|しゃしん}・{子|こ}どもの{頃|ころ}の{食|た}べ{物|もの}などが{懐|なつ}かしさを{呼|よ}び{起|お}こします。たいていはやわらかく{少|すこ}し{甘|あま}い{気持|きも}ちで、{悲|かな}しみほど{重|おも}くはありません。'})
reading = ('Fyrtio år senare', [
 'En dag i våras fick Lars ett mejl från en gammal klasskamrat, Eva. ”Vi har återträff i juni, fyrtio år efter studenten. Kommer du?” Lars svarade ja direkt.',
 'Kvällen innan tog han fram sitt gamla fotoalbum. Där fanns bilder från hans ungdom: långt hår, stora jeans och en röd cykel som han älskade. Han blev nostalgisk när han tittade på dem.',
 'På återträffen kände han inte igen alla. Men när han fick återse Eva och de andra kändes det som om de aldrig hade varit borta. De pratade om lärarna och om allt roligt de hade gjort tillsammans.',
 '– Förr i tiden ringde man hem till varandra och pratade med föräldrarna först, sa Per. – Ja, det var den gamla goda tiden, skrattade Eva. Men allt var inte bättre förr.',
 'Sent på kvällen spelade någon en låt som alla hade dansat till på skolans fester. Lars blev sentimental och ville nästan gråta. På vägen hem kände han en stark nostalgi, men också glädje över att de hade setts igen.'],
 [ch('q1', 'detail', 'Vem skickade mejlet om återträffen?', ['Eva', 'Per', 'Lars mamma', 'En lärare'],
     'En dag i våras fick Lars ett mejl från en gammal klasskamrat, Eva.', '{同窓会|どうそうかい}のメールは、{昔|むかし}のクラスメートのエヴァから{来|き}ました。'),
  tf('q2', 'detail', 'Lars tittade i sitt fotoalbum kvällen före återträffen.', True,
     'Kvällen innan tog han fram sitt gamla fotoalbum.', 'ラーシュは{同窓会|どうそうかい}の{前|まえ}の{晩|ばん}に{古|ふる}いアルバムを{出|だ}しました。'),
  ch('q3', 'usage', 'Vad menar Eva med ”den gamla goda tiden”?', ['En tid förr som man minns som bättre', 'En tid som kommer', 'En dag på jobbet', 'En gammal klocka'],
     '– Ja, det var den gamla goda tiden, skrattade Eva.', '「den gamla goda tiden」は、{今|いま}よりよかったと{思|おも}い{出|だ}す{昔|むかし}のことです。'),
  tf('q4', 'inference', 'Eva tycker att allt var bättre förr.', False,
     'Men allt var inte bättre förr.', 'エヴァは、{昔|むかし}が{何|なに}もかもよかったわけではないと{言|い}っています。'),
  ch('q5', 'inference', 'Varför ville Lars nästan gråta?', ['En gammal låt gav honom starka känslor', 'Han var trött', 'Han hade ont', 'Han var arg på Per'],
     'Lars blev sentimental och ville nästan gråta.', '{昔|むかし}の{曲|きょく}を{聞|き}いて、ラーシュは{感傷的|かんしょうてき}になりました。')])
conv = ('Ni pratar om minnen och om tiden förr.',
 ['Har du varit på en återträff? Hur var det?', 'Vilken musik gör dig nostalgisk?',
  'Vad var bättre förr i tiden, tycker du? Vad är bättre i dag?', 'Blir du sentimental ibland? När?'])
vd(197, 'aterse-gamla-klasskamrater', 'Återse gamla klasskamrater', '{昔|むかし}のクラスメートとの{再会|さいかい}',
   'Lär dig berätta om minnen från förr och prata om känslan av att längta tillbaka.',
   '{昔|むかし}の{思|おも}い{出|で}を{語|かた}り、{過去|かこ}を{懐|なつ}かしむ{気持|きも}ちについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['känslor', 'minnen', 'vänskap'])
