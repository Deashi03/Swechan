import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.gottgöra.1', examples=[{'sv': 'Hur kan jag gottgöra dig?', 'ja': 'どうすれば{埋|う}め{合|あ}わせができますか。'},
    {'sv': 'Han gottgjorde sin syster genom att betala för att laga cykeln.', 'ja': '{彼|かれ}は{自転車|じてんしゃ}の{修理|しゅうり}{代|だい}を{払|はら}って、{姉|あね}に{償|つぐな}いました。'}])
fix('s.ställa-till-rätta.1', explanation={'sv': 'Att ställa till rätta betyder att man ordnar upp ett problem eller ett fel som man har orsakat. Det kan vara ett fel i en räkning, något dumt man har sagt eller något man har gjort mot en vän. Uttrycket är lite formellt. Man säger ofta att man vill ställa till rätta det som har hänt.',
 'ja': '「ställa till rätta」は、{自分|じぶん}が{引|ひ}き{起|お}こした{問題|もんだい}や{間違|まちが}いを{片付|かたづ}けることです。{請求書|せいきゅうしょ}の{間違|まちが}い、{自分|じぶん}が{言|い}ってしまったばかなこと、{友達|ともだち}にしてしまったことなどが{対象|たいしょう}になります。{少|すこ}しかたい{表現|ひょうげん}です。「vill ställa till rätta det som har hänt（{起|お}こったことを{正|ただ}したい）」とよく{言|い}います。'})
reading = ('Bilen och ursäkten', [
 'Erik lånade sin syster Majas bil och körde in i ett staket. Först ville han inte erkänna: han skyllde ifrån sig. Han sa att staketet var svårt att se och att det var mörkt. Men det var bara en bortförklaring.',
 'Maja blev arg. – Det värsta är inte bilen, sa hon. Det värsta är att du inte vill stå för det du har gjort. Erik svarade något dumt, och sedan pratade de inte med varandra på en vecka.',
 'Till slut bestämde sig Erik för att svälja stoltheten. Han ringde Maja och erkände allt. – Det var mitt fel, sa han. Han tog på sig skulden och ville ta tillbaka det han hade sagt. – Det ska inte hända igen.',
 'Erik ville också gottgöra Maja. Han betalade för att laga bilen. På så sätt kunde han ställa till rätta det som hade gått fel. Erik bad om förlåtelse, och den här gången menade han det.',
 'Maja tyckte inte att det var oförlåtligt. Hon är en förlåtande person och inte långsint. – Jag förlåter dig, sa hon. Jag vill inte bära agg mot min egen bror.'],
 [ch('q1', 'detail', 'Vad hände med Majas bil?', ['Erik körde in i ett staket.', 'Någon tog den.', 'Den gick sönder av sig själv.', 'Erik tappade nyckeln.'],
     'Erik lånade sin syster Majas bil och körde in i ett staket.', 'エリックがマヤの{車|くるま}をフェンスにぶつけました。'),
  ch('q2', 'inference', 'Varför blev Maja mest arg?', ['Erik ville inte stå för det han hade gjort.', 'Bilen var dyr.', 'Erik kom för sent.', 'Hon behövde bilen.'],
     'Det värsta är att du inte vill stå för det du har gjort.', 'エリックが{自分|じぶん}のしたことの{責任|せきにん}をとろうとしなかったからです。'),
  ch('q3', 'usage', 'Vad betyder det att Erik ville ta tillbaka det han hade sagt?', ['Han sa att hans ord inte var rätt.', 'Han lämnade tillbaka bilen.', 'Han ville ha tillbaka pengar.', 'Han sa samma sak igen.'],
     'Han tog på sig skulden och ville ta tillbaka det han hade sagt.', 'ここでの「ta tillbaka」は、{自分|じぶん}の{発言|はつげん}を{取|と}り{消|け}すという{意味|いみ}です。'),
  tf('q4', 'detail', 'Erik betalade för att laga bilen.', True,
     'Han betalade för att laga bilen.', 'エリックは{車|くるま}の{修理代|しゅうりだい}を{払|はら}いました。'),
  tf('q5', 'inference', 'Maja och Erik är fortfarande osams i slutet.', False,
     'Maja tyckte inte att det var oförlåtligt.', 'マヤはそれを{許|ゆる}せないこととは{思|おも}わず、エリックを{許|ゆる}しました。')])
conv = ('Ni pratar om hur man ber om förlåtelse på ett bra sätt.',
 ['Vad är skillnaden mellan en förklaring och en bortförklaring?', 'Är det svårt för dig att svälja stoltheten?',
  'Finns det saker som är oförlåtliga?', 'Hur ber man om förlåtelse i ditt land?'])
v3(128, 'be-om-forlatelse', 'Be om förlåtelse', '{許|ゆる}しを{求|もと}める',
   'Lär dig ta ansvar för ett fel, be om förlåtelse på ett trovärdigt sätt och försöka göra det bra igen.',
   '{自分|じぶん}の{間違|まちが}いの{責任|せきにん}をとり、{信頼|しんらい}できる{形|かたち}で{謝|あやま}って、{埋|う}め{合|あ}わせをしようとする{言|い}い{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['vardag', 'konflikt', 'kommunikation'])
