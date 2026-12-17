import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.solcellsanläggning.1', explanation={
 'sv': 'En solcellsanläggning är hela systemet: solpanelerna på taket, kablarna och de apparater som gör att elen kan användas i huset och säljas till andra. Ordet solpanel betyder en enda panel, medan solcellsanläggning betyder allt tillsammans. Man talar ofta om hur stor en solcellsanläggning är och hur mycket el den gör på ett år.',
 'ja': '「solcellsanläggning」はシステム{全体|ぜんたい}のことです。{屋根|やね}の{上|うえ}のソーラーパネル、ケーブル、そして{電気|でんき}を{家|いえ}で{使|つか}ったりほかに{売|う}ったりできるようにする{機器|きき}が{含|ふく}まれます。「solpanel」はパネル{一枚|いちまい}ですが、「solcellsanläggning」はすべてをまとめたものです。システムの{大|おお}きさや、{一年|いちねん}にどれだけ{発電|はつでん}するかがよく{話題|わだい}になります。'})
fix('s.mikroproducent.1', explanation={
 'sv': 'En mikroproducent både köper och säljer el. På natten och på vintern köper man el som vanligt. När solen skiner och panelerna gör mer el än huset behöver, skickas det som blir över ut till andra, och man får betalt för det. För att sälja elen behöver man ett avtal med ett elbolag som vill köpa den.',
 'ja': '{小規模発電者|しょうきぼはつでんしゃ}は{電気|でんき}を{買|か}いもし、{売|う}りもします。{夜|よる}や{冬|ふゆ}はふつうどおり{電気|でんき}を{買|か}います。{日|ひ}が{照|て}ってパネルが{家|いえ}で{必要|ひつよう}な{量|りょう}より{多|おお}く{発電|はつでん}すると、{余|あま}った{電気|でんき}がほかへ{送|おく}られ、その{代金|だいきん}を{受|う}け{取|と}ります。{電気|でんき}を{売|う}るには、{買|か}い{取|と}ってくれる{電力会社|でんりょくがいしゃ}との{契約|けいやく}が{必要|ひつよう}です。'})
reading = ('El och värme från solen', [
 'Solenergi är energi från solens strålning. Man kan använda den på två sätt: för att göra el och för att värma vatten. En solcell är en liten platta som gör el direkt av solljus. Många solceller tillsammans bildar en solpanel, och på taket på en villa kan det sitta tjugo eller trettio solpaneler.',
 'Hur mycket el panelerna ger beror på hur mycket sol de får. Ett tak som ligger mot söder och inte har skugga från träd passar bäst. När det är molnigt ger panelerna mindre el, och i Sverige blir det nästan ingenting mitt i vintern. På sommaren, när solen står högt och dagarna är långa, ger de mest.',
 'En solcellsanläggning består av mer än panelerna. Kablar leder elen till en växelriktare, en apparat som gör om elen så att den kan användas i huset. En elektriker måste installera solcellsanläggningen. På en vanlig villa tar det ofta bara en eller ett par dagar.',
 'På sommaren gör panelerna ofta mer el än huset behöver. Då kan man sälja det som blir över till ett elbolag. Den som gör det kallas mikroproducent. På natten och på vintern köper mikroproducenten el som vanligt. Om solcellerna lönar sig beror på vad solcellsanläggningen kostar och på elpriset. Återbetalningstiden, alltså den tid det tar innan solcellerna har sparat lika mycket pengar som den kostade, är ofta många år. Den blir kortare när elpriset är högt.',
 'En solfångare liknar en solpanel men gör ingen el. I stället värmer solen vatten i rör, och det varma vattnet används i huset, till exempel i duschen. Solceller ger alltså el, medan en solfångare ger varmt vatten. Man kan ha båda på samma tak.'],
 [ch('q1', 'detail', 'Vad är en solpanel?', ['Många solceller tillsammans', 'En apparat som gör om elen', 'En panel som värmer vatten', 'En kabel på taket'],
     'Många solceller tillsammans bildar en solpanel, och på taket på en villa kan det sitta tjugo eller trettio solpaneler.', 'たくさんの{太陽電池|たいようでんち}が{集|あつ}まってソーラーパネルになります。'),
  tf('q2', 'detail', 'I Sverige ger panelerna mest el mitt i vintern.', False,
     'När det är molnigt ger panelerna mindre el, och i Sverige blir det nästan ingenting mitt i vintern.', 'スウェーデンでは{真冬|まふゆ}にはほとんど{発電|はつでん}しません。いちばん{多|おお}いのは{夏|なつ}です。'),
  ch('q3', 'usage', 'Vad gör en växelriktare?', ['Den gör om elen så att den kan användas i huset', 'Den värmer vatten till duschen', 'Den räknar ut återbetalningstiden', 'Den tar bort skugga från taket'],
     'Kablar leder elen till en växelriktare, en apparat som gör om elen så att den kan användas i huset.', 'インバーターは、{家|いえ}で{使|つか}えるように{電気|でんき}を{変換|へんかん}する{装置|そうち}です。'),
  tf('q4', 'inference', 'När elpriset är högt lönar sig solceller snabbare.', True,
     'Den blir kortare när elpriset är högt.', '{電気料金|でんきりょうきん}が{高|たか}いと{投資回収期間|とうしかいしゅうきかん}が{短|みじか}くなるので、{早|はや}く{元|もと}が{取|と}れます。'),
  ch('q5', 'inference', 'Vad passar för en familj som bara vill ha varmt vatten från solen?', ['En solfångare', 'En växelriktare', 'Fler solceller', 'Ett avtal med ett elbolag'],
     'Solceller ger alltså el, medan en solfångare ger varmt vatten.', '{太陽電池|たいようでんち}は{電気|でんき}を、{太陽熱温水器|たいようねつおんすいき}はお{湯|ゆ}を{作|つく}ります。お{湯|ゆ}だけが{欲|ほ}しいなら{太陽熱温水器|たいようねつおんすいき}です。')])
conv = ('Ni pratar om solceller och om att göra sin egen el.',
 ['Har du eller någon du känner solceller på taket?', 'Skulle du vilja bli mikroproducent? Varför?',
  'Hur lång återbetalningstid tycker du är rimlig?', 'Är solceller vanliga i ditt hemland?'])
fd(49, 'solceller', 'Solceller', '{太陽電池|たいようでんち}',
   'Lär dig förklara hur solceller på ett hus gör el av solljus, vad som påverkar hur mycket el de ger och hur man räknar på om det lönar sig.',
   '{家|いえ}の{太陽電池|たいようでんち}が{太陽|たいよう}の{光|ひかり}からどのように{電気|でんき}を{作|つく}るか、{発電量|はつでんりょう}に{影響|えいきょう}するもの、そして{元|もと}が{取|と}れるかどうかの{計算|けいさん}のしかたを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['energi', 'solenergi'])
