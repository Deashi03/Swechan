import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.antikhandlare.1', explanation={
    'sv': 'En antikhandlare har en butik eller säljer på nätet. Hon eller han säljer saker som är gamla och har ett värde, ofta mer än hundra år gamla. En antikhandlare som man kan lita på ska kunna berätta varifrån en sak kommer och vem som har ägt den.',
    'ja': '「antikhandlare」は、{店|みせ}やネットで{骨董品|こっとうひん}を{売|う}る{人|ひと}です。{扱|あつか}うのは、{古|ふる}くて{価値|かち}のある{品|しな}で、{百年|ひゃくねん}{以上|いじょう}{前|まえ}のものが{多|おお}いです。{信頼|しんらい}できる{骨董商|こっとうしょう}なら、{品|しな}がどこから{来|き}て{誰|だれ}が{持|も}っていたかを{説明|せつめい}できるはずです。'})
fix('s.utropspris.1', explanation={
    'sv': 'Utropspriset är det första priset på en auktion. Sedan säger köparna hur mycket de vill betala, och priset går uppåt tills ingen vill betala mer. Det sista priset kallas slutpris. Utropspriset bestäms alltså av den som säljer, men slutpriset av köparna.',
    'ja': '「utropspris」は、オークションの{最初|さいしょ}の{値段|ねだん}です。そのあと{買|か}い{手|て}がいくら{払|はら}いたいかを{言|い}い、だれもそれ{以上|いじょう}{払|はら}おうとしなくなるまで{値段|ねだん}が{上|あ}がります。{最後|さいご}の{値段|ねだん}は「slutpris」と{言|い}います。つまり「utropspris」は{売|う}る{側|がわ}が{決|き}め、「slutpris」は{買|か}い{手|て}が{決|き}めます。'})
reading = ('Mormors golvur', [
 'Karin har ärvt ett gammalt golvur efter sin mormor. Det är arvegods och har stått i familjen i över hundra år. Men klockan går inte längre, och Karin har inte plats för den i sin lilla lägenhet.',
 'Hon tar med sig Kenji till en antikhandlare i stan. Butiken är full av gamla saker. En kristallkrona hänger i taket, och i en låda ligger flera fickur av silver. Antikhandlaren tittar länge på klockan. – Den går att restaurera, säger han. Då blir den som förr igen.',
 'Karin har också med sig sex skedar. Antikhandlaren vänder på dem och letar efter silverstämpeln. – De är gjorda i Stockholm för ungefär tvåhundra år sedan, säger han.',
 'Han föreslår att Karin ska sälja golvuret på en auktion nästa månad. Utropspriset blir 3 000 kronor. – Om flera vill ha det kan priset gå mycket högre, säger han.',
 'Skedarna vill Karin hellre byta. Hon har sett ett litet bord i butiken som passar i hennes kök. Antikhandlaren säger ja, men eftersom bordet är värt lite mer måste hon betala mellanskillnaden. – Det var en bra affär, säger Kenji.'],
 [ch('q1', 'detail', 'Varför vill Karin inte ha kvar golvuret?', ['Hon har inte plats för det', 'Det är för nytt', 'Det slår för högt', 'Hon tycker att det är fult'],
     'Men klockan går inte längre, och Karin har inte plats för den i sin lilla lägenhet.', 'カリンの{小|ちい}さなアパートには、その{時計|とけい}を{置|お}く{場所|ばしょ}がないからです。'),
  ch('q2', 'usage', 'Vad betyder det att klockan går att restaurera?', ['Man kan laga den så att den blir som förr', 'Man kan sälja den snabbt', 'Man måste slänga den', 'Den går fortare än andra klockor'],
     'Den går att restaurera, säger han.', '「restaurera」は、{古|ふる}いものを{直|なお}して{昔|むかし}の{姿|すがた}に{戻|もど}すことです。'),
  ch('q3', 'detail', 'Hur vet antikhandlaren var skedarna är gjorda?', ['Han tittar på silverstämpeln', 'Karin berättar det', 'Det står på lådan', 'Han väger dem'],
     'Antikhandlaren vänder på dem och letar efter silverstämpeln.', '{骨董商|こっとうしょう}はスプーンを{裏返|うらがえ}して、{刻印|こくいん}を{探|さが}します。'),
  tf('q4', 'inference', 'Golvuret kan säljas för mer än 3 000 kronor.', True,
     'Om flera vill ha det kan priset gå mycket högre, säger han.', '3000クローナは{開始価格|かいしかかく}なので、{欲|ほ}しい{人|ひと}が{何人|なんにん}もいれば、もっと{高|たか}く{売|う}れるかもしれません。'),
  tf('q5', 'detail', 'Bordet är värt mindre än skedarna.', False,
     'Antikhandlaren säger ja, men eftersom bordet är värt lite mer måste hon betala mellanskillnaden.', 'テーブルのほうが{少|すこ}し{価値|かち}が{高|たか}いので、カリンは{差額|さがく}を{払|はら}わなければなりません。')])
conv = ('Ni pratar om gamla saker, arv och om att köpa, sälja och byta.',
 ['Har du något arvegods hemma? Vad är det, och varifrån kommer det?', 'Skulle du hellre sälja en gammal sak eller behålla den?',
  'Har du köpt något på en auktion eller på en loppis?', 'Finns det antikaffärer eller loppisar i Japan? Hur ser de ut?'])
v3(226, 'gamla-saker-byten-och-auktioner', 'Gamla saker, byten och auktioner', '{古|ふる}い{品|しな}、{交換|こうかん}、オークション',
   'Lär dig prata om gamla saker som har ett värde: hur man får veta hur gamla de är, hur en auktion går till och hur man gör när man byter en sak mot en annan.',
   '{価値|かち}のある{古|ふる}い{品|しな}について、どれくらい{古|ふる}いかの{調|しら}べ{方|かた}、オークションの{流|なが}れ、{物|もの}を{別|べつ}の{物|もの}と{交換|こうかん}するときのやり{方|かた}を{話|はな}せるようになります。',
   'B2', reading, conv, tags=['fritid', 'antikviteter', 'handel'])
