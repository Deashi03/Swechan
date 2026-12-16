import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mikroplast.1', examples=[
 {'sv': 'Forskarna hittade mikroplast i fiskarnas magar.', 'ja': '{研究者|けんきゅうしゃ}たちは、{魚|さかな}の{胃|い}の{中|なか}にマイクロプラスチックを{見|み}つけました。'},
 {'sv': 'När man tvättar kläder av plast sprids mikroplast till avloppet.', 'ja': 'プラスチックでできた{服|ふく}を{洗|あら}うと、マイクロプラスチックが{下水|げすい}に{流|なが}れ{出|で}ます。'}],
 explanation={'sv': 'Mikroplast är plastbitar som är mindre än fem millimeter. En del mikroplast bildas när större plastskräp går sönder i naturen. En del kommer från däck och från kläder som är gjorda av plast. Mikroplast finns i dag i hav, sjöar, jord och till och med i luften.',
 'ja': '「mikroplast」は、5ミリより{小|ちい}さいプラスチックのかけらです。{大|おお}きなプラスチックごみが{自然|しぜん}の{中|なか}で{砕|くだ}けてできるものもあれば、タイヤやプラスチックでできた{服|ふく}から{出|で}るものもあります。{今|いま}では{海|うみ}、{湖|みずうみ}、{土|つち}、そして{空気中|くうきちゅう}にまであります。'})
reading = ('Plast i naturen och i laboratoriet', [
 'Plast är ett material av mycket långa molekyler. Det finns två huvudgrupper. En termoplast blir mjuk när man värmer den och hård igen när den blir kall. Därför kan den smältas och formas många gånger, och den går ofta att återvinna. En härdplast har däremot fått sin form en gång för alla. Den blir inte mjuk när man värmer den, och därför används den till exempel i handtag till kastruller.',
 'Silikon är ett material som liknar plast, men det är mjukt och tål både värme och vatten. Därför gör man till exempel bakformar av det.',
 'Plast är praktiskt, men det är ett problem i naturen. Den mesta plasten är inte nedbrytbar: bakterier och svampar kan inte bryta ner den. I stället går den sönder i mindre och mindre bitar. Bitar som är mindre än fem millimeter kallas mikroplast, och de finns i dag i hav, sjöar och jord. Bioplast görs av växter, till exempel majs eller sockerrör, i stället för av olja. Men all bioplast är inte nedbrytbar, så man måste läsa noga vad det står på förpackningen.',
 'Hur kan man undersöka plast? I ett laboratorium kan man göra ett enkelt försök. Man lägger små bitar av olika plaster i en bägare med vatten och ser vilka som flyter. Sedan värmer man vatten i ett provrör och lägger ner en bit plast. Ett varmt provrör håller man med en provrörshållare, aldrig med fingrarna, och när man är klar ställer man det i ett provrörsställ.',
 'Vissa termoplaster blir mjuka redan i hett vatten, men en härdplast förändras inte. På så sätt kan man ta reda på vilken grupp en plast hör till.'],
 [ch('q1', 'detail', 'Vad händer med en termoplast när man värmer den?', ['Den blir mjuk', 'Den blir hårdare', 'Den blir till jord', 'Den förändras inte alls'],
     'En termoplast blir mjuk när man värmer den och hård igen när den blir kall.', '{熱可塑性|ねつかそせい}プラスチックは、{温|あたた}めるとやわらかくなり、{冷|つめ}たくなるとまた{固|かた}くなります。'),
  tf('q2', 'inference', 'All bioplast är nedbrytbar.', False,
     'Men all bioplast är inte nedbrytbar, så man måste läsa noga vad det står på förpackningen.', 'バイオプラスチックがすべて{分解|ぶんかい}できるわけではないので、{包装|ほうそう}の{表示|ひょうじ}をよく{読|よ}む{必要|ひつよう}があります。'),
  ch('q3', 'usage', 'Vad använder man en provrörshållare till?', ['Att hålla ett varmt provrör', 'Att blanda vätskor', 'Att ställa provrören i', 'Att mäta hur varmt vattnet är'],
     'Ett varmt provrör håller man med en provrörshållare, aldrig med fingrarna, och när man är klar ställer man det i ett provrörsställ.', '{熱|あつ}い{試験管|しけんかん}は{指|ゆび}ではなく{試験管|しけんかん}ばさみで{持|も}ち、{終|お}わったら{試験管立|しけんかんた}てに{立|た}てます。'),
  ch('q4', 'detail', 'Vad kallas plastbitar som är mindre än fem millimeter?', ['Mikroplast', 'Bioplast', 'Silikon', 'Härdplast'],
     'Bitar som är mindre än fem millimeter kallas mikroplast, och de finns i dag i hav, sjöar och jord.', '5ミリより{小|ちい}さいかけらはマイクロプラスチックと{呼|よ}ばれ、{今|いま}では{海|うみ}や{湖|みずうみ}、{土|つち}の{中|なか}にあります。'),
  tf('q5', 'inference', 'Ett handtag på en kastrull görs gärna av härdplast.', True,
     'Den blir inte mjuk när man värmer den, och därför används den till exempel i handtag till kastruller.', '{熱硬化性|ねつこうかせい}プラスチックは{温|あたた}めてもやわらかくならないので、{鍋|なべ}の{取|と}っ{手|て}などに{使|つか}われます。')])
conv = ('Ni pratar om plast i vardagen och om försök i skolan.',
 ['Vilka saker av plast använder du varje dag?', 'Vad gör du för att använda mindre plast?',
  'Gjorde du försök i ett laboratorium i skolan? Vad minns du?', 'Tror du att bioplast kan lösa problemet med plast i naturen? Varför?'])
fd(316, 'plaster-och-laboratoriet', 'Plaster och laboratoriet', 'プラスチックと{実験室|じっけんしつ}',
   'Lär dig förklara skillnaden mellan olika sorters plast, varför plast är ett problem i naturen och hur man undersöker plast med enkla redskap i ett laboratorium.',
   'いろいろな{種類|しゅるい}のプラスチックの{違|ちが}い、なぜプラスチックが{自然|しぜん}の{中|なか}で{問題|もんだい}になるのか、そして{実験室|じっけんしつ}の{簡単|かんたん}な{道具|どうぐ}でプラスチックをどう{調|しら}べるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'material', 'laboratorium'])
