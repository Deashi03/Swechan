import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sicksackmönster.1', examples=[{'sv': 'Ormen har ett mörkt sicksackmönster på ryggen.', 'ja': 'そのヘビの{背中|せなか}には{黒|くろ}っぽいジグザグ{模様|もよう}があります。'}])
fix('s.snok.1', defSv='En ofarlig svart eller grå orm med två gula fläckar bakom huvudet. Den lever ofta nära vatten.',
    defJa='{頭|あたま}の{後|うし}ろに{二|ふた}つの{黄色|きいろ}い{斑点|はんてん}がある、{黒|くろ}か{灰色|はいいろ}の{無害|むがい}なヘビ。よく{水辺|みずべ}にすむ。')
fix('s.sandödla.1', defSv='En kraftig ödla som lever på platser med mycket sand i södra Sverige. Hanen blir grön på sidorna på våren.',
    defJa='スウェーデン{南部|なんぶ}の{砂|すな}の{多|おお}い{場所|ばしょ}にすむ、がっしりしたトカゲ。オスは{春|はる}に{体|からだ}の{横|よこ}が{緑色|みどりいろ}になる。')

reading = ('Ormen på stigen', [
 'En varm morgon i maj går Omar och hans dotter Sara på en stig i skogen. Plötsligt stannar Sara. På en sten mitt på stigen ligger en orm. Den ligger alldeles stilla i solen.',
 '– Titta på ryggen, säger Omar lugnt. Den har ett mörkt sicksackmönster. Det är en huggorm. Huggormen är den enda giftormen i Sverige. Den har två små tänder med gift som den biter med. De går försiktigt runt stenen och håller avstånd.',
 '– Är ett ormbett farligt? frågar Sara. – Det gör mycket ont, och man ska alltid kontakta vården. Men huggormen vill inte bita. Den biter bara när den blir rädd. De andra svenska ormarna, som snoken, är ofarliga. Snoken känner man igen på de gula fläckarna bakom huvudet. Hasselsnoken är också ofarlig, men den är mycket ovanlig.',
 'Lite senare ser de en skogsödla på en sten. Den springer snabbt i väg. Vid ett gammalt staket hittar Sara något som ser ut som en liten blank orm. – Det är en kopparödla, säger Omar. Den har inga ben, men den är en ödla och inte en orm. Han berättar att det bara finns tre sorters ormar och tre sorters ödlor i Sverige. Den sista är sandödlan, som lever där det finns mycket sand i söder.',
 'På stigen hem hittar Sara ett tunt, grått skinn. – En orm har bytt skinn här, säger Omar. Ormar gör det flera gånger om året när de växer. Sara berättar att hennes kompis katt en gång tog en ödla. Ödlan tappade svansen och sprang i väg. – Svansen växer ut igen, säger Omar, men den blir lite kortare.',
 ], [
  ch('q1', 'detail', 'Hur känner Omar igen huggormen?', ['På sicksackmönstret på ryggen', 'På de gula fläckarna bakom huvudet', 'På att den är grön', 'På att den inte har några ben'],
     'Den har ett mörkt sicksackmönster.', '{背中|せなか}に{黒|くろ}っぽいジグザグ{模様|もよう}があるので、ヨーロッパクサリヘビだとわかります。'),
  ch('q2', 'detail', 'När biter huggormen?', ['När den blir rädd', 'När den är hungrig', 'Varje morgon', 'När det regnar'],
     'Den biter bara när den blir rädd.', 'ヨーロッパクサリヘビは、こわがったときだけかみます。'),
  ch('q3', 'usage', 'Varför säger Omar att kopparödlan inte är en orm?', ['Den är en ödla fast den saknar ben', 'Den har fyra ben', 'Den har gift', 'Den lever i vatten'],
     'Den har inga ben, men den är en ödla och inte en orm.', 'アシナシトカゲには{足|あし}がありませんが、ヘビではなくトカゲです。'),
  tf('q4', 'detail', 'Det finns bara en giftorm i Sverige.', True,
     'Huggormen är den enda giftormen i Sverige.', 'スウェーデンの{毒|どく}ヘビはヨーロッパクサリヘビだけです。'),
  tf('q5', 'inference', 'Ödlans svans växer inte ut igen.', False,
     '– Svansen växer ut igen, säger Omar, men den blir lite kortare.', 'トカゲのしっぽはまた{生|は}えてきますが、{少|すこ}し{短|みじか}くなります。'),
 ])
conv = ('Ni pratar om ormar, ödlor och andra djur som man kan möta i naturen.',
 ['Har du sett en orm eller en ödla i naturen? Var?', 'Finns det giftormar där du kommer ifrån?', 'Vad gör du om du ser en orm på stigen?', 'Vilka djur är du rädd för, och vilka tycker du om?'])
v2(59, 'ormar-och-odlor-i-sverige', 'Ormar och ödlor i Sverige', 'スウェーデンのヘビとトカゲ',
   'Lär dig känna igen och beskriva de svenska ormarna och ödlorna, och veta vad man gör om man möter en huggorm.',
   'スウェーデンのヘビやトカゲを{見分|みわ}けて{説明|せつめい}し、ヨーロッパクサリヘビに{会|あ}ったらどうすればいいかがわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'djur'])
