import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.fotvalv.1', explanation={'sv': 'Fotvalvet är den del under foten som går uppåt mellan hälen och tårna. Det tar emot kroppens vikt när man går och springer. Om fotvalvet är för lågt kan man få ont i fötterna, och då kan man köpa något särskilt att lägga i skorna. Ordet hör man mest hos skoaffärer och läkare.', 'ja': '「fotvalv」は、かかとと{足|あし}の{指|ゆび}の{間|あいだ}で{上|うえ}に{持|も}ち{上|あ}がっている{足|あし}の{裏|うら}の{部分|ぶぶん}です。{歩|ある}いたり{走|はし}ったりするときに{体|からだ}の{重|おも}さを{受|う}け{止|と}めます。{低|ひく}すぎると{足|あし}が{痛|いた}くなることがあり、そのときは{靴|くつ}に{入|い}れる{専用|せんよう}のものを{買|か}えます。おもに{靴屋|くつや}や{医者|いしゃ}で{聞|き}く{言葉|ことば}です。'})
fix('s.plattfot.1', explanation={'sv': 'Den som har plattfot har nästan inget fotvalv, så hela undersidan av foten ligger mot marken. Många har lite plattfot utan att märka det. Men vissa får ont i fötter, knän eller rygg när de går länge. Då kan något särskilt i skorna hjälpa. Man säger att någon har plattfot, oftast i singular.', 'ja': '「plattfot」の{人|ひと}は{土|つち}ふまずがほとんどなく、{足|あし}の{裏|うら}{全体|ぜんたい}が{地面|じめん}につきます。{気|き}づかないまま{軽|かる}い{扁平足|へんぺいそく}の{人|ひと}も{多|おお}いです。でも、{長|なが}く{歩|ある}くと{足|あし}・ひざ・{背中|せなか}が{痛|いた}くなる{人|ひと}もいます。そのときは{靴|くつ}に{入|い}れる{専用|せんよう}のものが{役|やく}に{立|た}ちます。ふつう{単数形|たんすうけい}で「har plattfot」と{言|い}います。'})
reading = ('Två löpare', [
 'Per och Kenji har börjat springa tillsammans. De har olika kroppsbyggnad. Per är långväxt och mager, med långa ben. Kenji är kortväxt och stark, och han springer med korta, snabba steg.',
 'Efter två veckor har Per ont. Det gör ont i hälen och på smalbenet. Han går till en läkare på vårdcentralen.',
 '– Du har lite plattfot, säger hon. Ditt fotvalv är lågt, så hela foten slår i marken när du springer. Hon känner på hans fotled och vrist. – Det är inget allvarligt, men du måste ta det lugnt en tid.',
 '– Köp skor som är gjorda för löpning, säger hon. Och börja långsamt. Kenji har kanske lättare att springa långt, men det betyder inte att du gör fel.',
 'Per blir lite ledsen, för han ville springa ett lopp i maj. Kenji tröstar honom: – Vi går långa promenader i stället. Det är också träning. Och i maj springer vi tillsammans, långsamt.'],
 [ch('q1', 'detail', 'Hur ser Per ut?', ['Han är lång och smal', 'Han är kort och stark', 'Han är kort och smal', 'Han är lång och tjock'],
     'Per är långväxt och mager, med långa ben.', 'ペールは{背|せ}が{高|たか}くてやせていて、{脚|あし}が{長|なが}いです。'),
  tf('q2', 'detail', 'Per har ont i hälen.', True,
     'Det gör ont i hälen och på smalbenet.', 'ペールはかかととすねが{痛|いた}いです。'),
  ch('q3', 'usage', 'Vad betyder det att Per har plattfot?', ['Hans fotvalv är lågt', 'Han har stora fötter', 'Han har brutit foten', 'Han har ont i knät'],
     'Ditt fotvalv är lågt, så hela foten slår i marken när du springer.', '「plattfot（{扁平足|へんぺいそく}）」は、{土|つち}ふまずが{低|ひく}く、{足|あし}の{裏|うら}{全体|ぜんたい}が{地面|じめん}につく{足|あし}のことです。'),
  tf('q4', 'inference', 'Läkaren tycker att Per måste sluta springa för alltid.', False,
     '– Det är inget allvarligt, men du måste ta det lugnt en tid.', '{医者|いしゃ}は「{深刻|しんこく}ではないが、しばらく{無理|むり}をしないように」と{言|い}っているだけです。'),
  ch('q5', 'inference', 'Hur hjälper Kenji Per?', ['Han föreslår promenader i stället', 'Han köper nya skor åt honom', 'Han springer ensam i stället', 'Han ringer till läkaren'],
     '– Vi går långa promenader i stället.', 'ケンジは、{代|か}わりに{長|なが}い{散歩|さんぽ}をしようと{提案|ていあん}して、ペールを{励|はげ}まします。')])
conv = ('Ni pratar om kroppen och om att börja träna.',
 ['Hur skulle du beskriva din kroppsbyggnad?', 'Har du haft ont i fötterna eller benen efter träning?', 'Vad är viktigt när man köper skor för att springa?',
  'Tränar du hellre ensam eller med en vän?'])
v3(97, 'ben-och-fotter', 'Ben och fötter', '{脚|あし}と{足|あし}',
   'Lär dig namnen på delar av benet och foten, beskriva hur någon är byggd och berätta var det gör ont efter träning.',
   '{脚|あし}や{足|あし}の{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、{人|ひと}の{体格|たいかく}を{説明|せつめい}し、{運動|うんどう}のあとどこが{痛|いた}いかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kroppen', 'träning'])
