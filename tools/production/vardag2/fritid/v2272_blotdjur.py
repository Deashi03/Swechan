import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.blötdjur.1', defSv='Ett djur med en mjuk kropp utan ben inuti. Många blötdjur har ett hårt skal, till exempel musslor.',
    defJa='{体|からだ}の{中|なか}に{骨|ほね}がない、やわらかい{体|からだ}の{動物|どうぶつ}。{貝|かい}のように、{硬|かた}い{殻|から}をもつものが{多|おお}い。',
    examples=[{'sv': 'Alla musslor är blötdjur.', 'ja': '{二枚貝|にまいがい}はすべて{軟体動物|なんたいどうぶつ}です。'}])
fix('s.flodpärlmussla.1', defSv='En stor mussla som lever i rena och kalla floder. Den kan bli mycket gammal och kan ibland ha en pärla.',
    defJa='きれいで{冷|つめ}たい{川|かわ}にすむ{大|おお}きな{貝|かい}。とても{長生|ながい}きし、ときどき{真珠|しんじゅ}をもっていることがある。',
    examples=[{'sv': 'Det finns inte många flodpärlmusslor kvar i Sverige.', 'ja': 'スウェーデンにはカワシンジュガイがもうあまり{残|のこ}っていません。'}])

reading = ('Mjuka djur', [
 'Blötdjur är ryggradslösa djur med en mjuk kropp. Det finns tiotusentals sorters blötdjur. Många av dem, till exempel musslor och snäckor, har ett hårt skal som skyddar den mjuka kroppen.',
 'Längs Sveriges kuster är blåmusslan mycket vanlig. Den sitter fast på stenar och suger in vatten för att ta maten ur det. En enda blåmussla kan rena flera liter vatten i timmen. På västkusten finns också ostron. Kammusslan kan simma genom att öppna och stänga sitt skal snabbt.',
 'I rena och kalla floder i Sverige lever flodpärlmusslan. Den kan bli mer än hundra år gammal. Förr letade man efter pärlor i musslorna, men i dag finns det inte många kvar, och det är förbjudet att plocka dem.',
 'Bläckfiskar är också blötdjur, fast de inte har något hårt skal. Vissa bläckfiskar har åtta armar med sugkoppar, som de håller fast i stenar och mat med. Kalmaren har tio armar, och två av dem är långa tentakler. När en bläckfisk blir rädd kan den spruta ut bläck och simma iväg.',
 'Bläckfiskar kan lära sig saker och lösa enkla problem. De kan också ändra färg för att gömma sig. Bläckfiskar med åtta armar har dessutom tre hjärtan och blått blod.',
 ], [
  ch('q1', 'detail', 'Vad har många blötdjur för att skydda sin mjuka kropp?', ['Ett hårt skal', 'Långa tentakler', 'Bläck', 'Vassa tänder'],
     'Många av dem, till exempel musslor och snäckor, har ett hårt skal som skyddar den mjuka kroppen.', '{多|おお}くの{軟体動物|なんたいどうぶつ}には、{体|からだ}を{守|まも}る{硬|かた}い{殻|から}があります。'),
  ch('q2', 'detail', 'Hur får blåmusslan sin mat?', ['Den tar maten ur vattnet', 'Den jagar små fiskar', 'Den äter växter på land', 'Den sprutar bläck'],
     'Den sitter fast på stenar och suger in vatten för att ta maten ur det.', 'ムール{貝|がい}は{水|みず}を{吸|す}いこんで、その{中|なか}から{食|た}べ{物|もの}をとります。'),
  tf('q3', 'inference', 'Det fanns fler flodpärlmusslor i Sverige förr än i dag.', True,
     'Förr letade man efter pärlor i musslorna, men i dag finns det inte många kvar, och det är förbjudet att plocka dem.', '{今|いま}はもうあまり{残|のこ}っておらず、{採|と}ることは{禁止|きんし}されています。'),
  ch('q4', 'detail', 'Hur många armar har en kalmar?', ['Tio', 'Åtta', 'Sex', 'Tolv'],
     'Kalmaren har tio armar, och två av dem är långa tentakler.', 'ヤリイカの{仲間|なかま}の{腕|うで}は{十本|じっぽん}です。'),
  ch('q5', 'usage', 'Vad använder en bläckfisk sina sugkoppar till?', ['Att hålla fast i saker', 'Att spruta bläck', 'Att simma snabbt', 'Att ändra färg'],
     'Vissa bläckfiskar har åtta armar med sugkoppar, som de håller fast i stenar och mat med.', 'タコは{吸盤|きゅうばん}で{岩|いわ}や{食|た}べ{物|もの}にくっつきます。'),
 ])
conv = ('Ni pratar om musslor, snäckor och bläckfiskar, både som djur och som mat.',
 ['Äter du musslor, ostron eller bläckfisk? Vad tycker du om dem?', 'Har du plockat snäckor eller musslor på en strand?', 'Vad tycker du är mest spännande med bläckfiskar?', 'Vilka blötdjur äter man i ditt land?'])
v2(272, 'blotdjur', 'Blötdjur', '{軟体動物|なんたいどうぶつ}',
   'Lär dig berätta om musslor, snäckor och bläckfiskar: hur de lever, äter och skyddar sig, och varför vissa måste skyddas.',
   '{貝|かい}や{巻貝|まきがい}、タコやイカについて、どのように{生|い}き、{食|た}べ、{身|み}を{守|まも}るのか、またなぜ{保護|ほご}が{必要|ひつよう}なものがあるのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['natur', 'djur', 'fiskar'])
