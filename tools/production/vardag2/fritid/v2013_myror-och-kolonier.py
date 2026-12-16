import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.honungsdagg.1', examples=[{'sv': 'Myrorna hämtar honungsdagg från bladlöss.', 'ja': 'アリはアブラムシから{甘露|かんろ}をもらいます。'}])
fix('s.svärma.2', defSv='I uttrycket svärma för: tycka mycket om någon eller något, ofta som när man är kär.',
    defJa='「svärma för」の{形|かたち}で：{恋|こい}をしているときのように、{人|ひと}や{物|もの}をとても{好|す}きになる。')

reading = ('Livet i myrstacken', [
 'Klassen är på utflykt i skogen. Vid stigen ligger en stor myrstack av barr och små pinnar. – Här bor skogsmyror, säger läraren Karin. I en sådan stack kan det finnas flera hundra tusen myror. Skogsmyrornas kropp är rödbrun och svart.',
 'Myror lever i kolonier. Längst in i stacken finns en eller flera drottningar som lägger ägg. Nästan alla andra myror i stacken är arbetare. De samarbetar hela tiden, och det finns en tydlig arbetsfördelning: några hämtar mat, några tar hand om äggen och några försvarar stacken.',
 'Omar ser en lång rad av myror på marken. – De följer ett doftspår, säger Karin. När en myra hittar mat lämnar den ett spår av lukt på vägen hem, så att de andra kan hitta dit. Myrorna bär hem små insekter, och de hämtar också honungsdagg från bladlöss. Bladlöss suger saft ur växterna, och myrorna skyddar dem.',
 'Omar håller handen nära stacken. Snart luktar det surt. – Myrorna sprutar en sur vätska när de försvarar sig, förklarar Karin. Det kan göra lite ont, men det är inte farligt. I gamla träd bor hästmyror. De är mörka och större än skogsmyrorna.',
 'En varm dag på sommaren svärmar myrorna. Då kommer bevingade myror ut ur stacken. De nya drottningarna flyger iväg för att para sig och starta nya kolonier. – Termiterna i varma länder lever också i stora kolonier, säger Karin, men de är inte nära släkt med myrorna.',
 ], [
  ch('q1', 'detail', 'Vad är myrstacken byggd av?', ['Barr och små pinnar', 'Stenar och sand', 'Löv och gräs', 'Trä från gamla hus'],
     'Vid stigen ligger en stor myrstack av barr och små pinnar.', 'アリ{塚|づか}は{針葉|しんよう}と{小|ちい}さな{枝|えだ}でできています。'),
  ch('q2', 'usage', 'Vad betyder det att det finns en arbetsfördelning i stacken?', ['Myrorna har olika uppgifter', 'Alla myror gör samma sak', 'Myrorna arbetar bara på natten', 'Drottningen gör allt arbete'],
     'De samarbetar hela tiden, och det finns en tydlig arbetsfördelning: några hämtar mat, några tar hand om äggen och några försvarar stacken.', '{食|た}べ{物|もの}を{運|はこ}ぶアリ、{卵|たまご}の{世話|せわ}をするアリ、{巣|す}を{守|まも}るアリと、{役割|やくわり}が{分|わ}かれています。'),
  ch('q3', 'detail', 'Varför går myrorna i en lång rad?', ['De följer ett doftspår', 'De letar efter drottningen', 'De är rädda för fåglar', 'De ska svärma'],
     '– De följer ett doftspår, säger Karin.', 'アリはにおいの{跡|あと}をたどっています。'),
  tf('q4', 'inference', 'Myrorna och bladlöss hjälper varandra.', True,
     'Bladlöss suger saft ur växterna, och myrorna skyddar dem.', 'アリはアブラムシから{甘露|かんろ}をもらい、そのかわりにアブラムシを{守|まも}ります。'),
  tf('q5', 'detail', 'Hästmyrorna är mindre än skogsmyrorna.', False,
     'De är mörka och större än skogsmyrorna.', 'オオアリは{黒|くろ}っぽく、ヤマアリより{大|おお}きいです。'),
 ])
conv = ('Ni pratar om myror och andra insekter som lever tillsammans.',
 ['Har du sett en stor myrstack? Var var det?', 'Vilka insekter är vanliga i Japan och i Sverige?', 'Vad tycker du är mest intressant med myror?', 'Har du haft problem med myror eller andra insekter hemma?'])
v2(13, 'myror-och-kolonier', 'Myror och kolonier', 'アリとコロニー',
   'Lär dig berätta hur myror lever och samarbetar i en koloni, och förstå en enkel naturguide på en skogsutflykt.',
   'アリがコロニーの{中|なか}でどのように{暮|く}らし、{協力|きょうりょく}し{合|あ}うかを{話|はな}し、{森|もり}の{遠足|えんそく}での{簡単|かんたん}な{自然|しぜん}の{説明|せつめい}がわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'insekter'])
