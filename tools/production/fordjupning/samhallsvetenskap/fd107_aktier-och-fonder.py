import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kreditvärdighet.1', explanation={
    'sv': 'Kreditvärdighet visar hur stor chans det är att den som lånar betalar tillbaka. Det gäller både personer, företag och stater. Den som har hög kreditvärdighet får låna till lägre ränta. Den som har låg kreditvärdighet måste betala mer, eller får inte låna alls.',
    'ja': '「kreditvärdighet」は、{借|か}り{手|て}がお{金|かね}を{返|かえ}す{可能性|かのうせい}がどれくらいあるかを{示|しめ}します。{個人|こじん}にも、{会社|かいしゃ}にも、{国|くに}にも{使|つか}います。{信用力|しんようりょく}が{高|たか}いと{低|ひく}い{金利|きんり}で{借|か}りられ、{低|ひく}いと{高|たか}い{金利|きんり}を{払|はら}うか、まったく{借|か}りられないこともあります。'})
reading = ('Att spara i aktier, fonder och räntepapper', [
 'Den som vill spara kan välja mellan olika sorters placeringar. Räntepapper, till exempel obligationer, är räntebärande: man lånar ut pengar och får ränta. Hur hög räntan blir beror bland annat på kreditvärdigheten hos den som lånar. En stat med hög kreditvärdighet kan låna billigt, medan ett osäkert företag måste betala mer.',
 'När man jämför räntor måste man tänka på inflationen. Den nominella räntan är den ränta som står i avtalet. Om den är tre procent och inflationen är två procent, är realräntan bara ungefär en procent. Det är realräntan som visar hur mycket mer man faktiskt kan köpa för pengarna.',
 'En aktie är en liten del av ett företag. Den som köper aktier blir aktieägare och äger alltså en del av företaget. Om det går bra kan företaget ge en utdelning, alltså betala ut en del av överskottet till aktieägarna. Aktiekursen ändras hela tiden, beroende på hur många som vill köpa och sälja.',
 'Aktier kan ge mer pengar än räntepapper, men risken är större. Om det går dåligt för företaget kan aktien förlora mycket i värde. Därför sparar många i fonder i stället. I en fond läggs pengarna från många sparare ihop, och fonden köper aktier eller räntepapper i många olika företag. Om ett företag går dåligt påverkar det därför inte hela fonden så mycket.'],
 [ch('q1', 'detail', 'Vad är realräntan om den nominella räntan är tre procent och inflationen två procent?', ['Ungefär en procent', 'Fem procent', 'Tre procent', 'Två procent'],
     'Om den är tre procent och inflationen är två procent, är realräntan bara ungefär en procent.', '{名目金利|めいもくきんり}3パーセントからインフレ2パーセントを{引|ひ}くと、{実質金利|じっしつきんり}はおよそ1パーセントです。'),
  ch('q2', 'usage', 'Vilket ord passar? Pengar som ett företag betalar ut till sina aktieägare kallas …', ['utdelning', 'aktiekurs', 'realränta', 'kreditvärdighet'],
     'Om det går bra kan företaget ge en utdelning, alltså betala ut en del av överskottet till aktieägarna.', '{会社|かいしゃ}が{株主|かぶぬし}に{払|はら}うお{金|かね}を「utdelning（{配当|はいとう}）」と{言|い}います。'),
  tf('q3', 'inference', 'En stat med hög kreditvärdighet måste betala hög ränta när den lånar.', False,
     'En stat med hög kreditvärdighet kan låna billigt, medan ett osäkert företag måste betala mer.', '{信用力|しんようりょく}の{高|たか}い{国|くに}は、{低|ひく}い{金利|きんり}でお{金|かね}を{借|か}りられます。'),
  tf('q4', 'detail', 'Den som köper aktier äger en del av företaget.', True,
     'Den som köper aktier blir aktieägare och äger alltså en del av företaget.', '{株|かぶ}を{買|か}った{人|ひと}は{株主|かぶぬし}になり、{会社|かいしゃ}の{一部|いちぶ}を{持|も}つことになります。'),
  ch('q5', 'inference', 'Varför är risken ofta mindre i en fond än i en enda aktie?', ['Fonden äger delar av många olika företag', 'Fonden betalar alltid hög ränta', 'Fonder har ingen aktiekurs', 'Staten betalar tillbaka allt i en fond'],
     'I en fond läggs pengarna från många sparare ihop, och fonden köper aktier eller räntepapper i många olika företag.', '{投資信託|とうししんたく}は{多|おお}くの{会社|かいしゃ}の{株|かぶ}や{債券|さいけん}を{持|も}っているので、リスクが{分散|ぶんさん}されます。')])
conv = ('Ni pratar om att spara och om risker med olika placeringar.',
 ['Skulle du hellre spara i aktier, fonder eller på ett sparkonto? Varför?', 'Varför tror du att aktiekurser kan ändras så snabbt?',
  'Hur vanligt är det att spara i fonder i Japan?', 'Vad tycker du är en rimlig risk när man sparar pengar?'])
fd(107, 'aktier-och-fonder', 'Aktier och fonder', '{株|かぶ}と{投資信託|とうししんたく}',
   'Lär dig förklara hur aktier, fonder och räntepapper fungerar, hur inflationen påverkar räntan och varför risken skiljer sig mellan olika placeringar.',
   '{株|かぶ}、{投資信託|とうししんたく}、{債券|さいけん}のしくみ、インフレが{金利|きんり}にどう{影響|えいきょう}するか、そしてなぜ{運用先|うんようさき}によってリスクが{違|ちが}うのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'bank'])
