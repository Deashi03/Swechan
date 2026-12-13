import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.boendekostnad.1', explanation={
    'sv': 'Boendekostnad är allt som man betalar varje månad för att bo, till exempel hyra, el, vatten och internet. Man brukar räkna ut boendekostnaden innan man köper en bostad.',
    'ja': '「boendekostnad」は、{家賃|やちん}、{電気|でんき}、{水道|すいどう}、インターネットなど、{住|す}むために{毎月|まいつき}{払|はら}うお{金|かね}{全部|ぜんぶ}です。{住宅|じゅうたく}を{買|か}う{前|まえ}によく{計算|けいさん}します。'})
fix('s.avgift.1', usageNote={
    'sv': 'Pris säger man om vad en vara kostar i affären. En avgift är pengar som man betalar för att någon gör något åt en eller för att få vara med, till exempel månadsavgiften.',
    'ja': '「pris」は{店|みせ}の{品物|しなもの}の{値段|ねだん}です。「avgift」は、{何|なに}かをしてもらうためや{会員|かいいん}になるために{払|はら}うお{金|かね}で、たとえば{月々|つきづき}の{管理費|かんりひ}がそうです。'},
    synonyms=[{'senseId': 's.kostnad.1', 'relation': 'near'}])
fix('s.elavtal.1', defSv='Ett avtal med ett elbolag om vad el ska kosta.')
reading = ('Vad kostar det att bo?', [
 'Eriks syster Lisa och hennes sambo Jonas vill veta hur stor deras boendekostnad är. De sätter sig vid bordet med alla räkningar.',
 'Hyran är det som kostar mest. Uppvärmning och varmvatten ingår i hyran, men inte el och bredband.',
 'Elräkningen kommer varje månad från elbolaget. På vintern är den högre, för då använder de mer el, och elpriset är ofta högre.',
 'Jonas har ett elavtal med ett pris som ändras varje månad. – Kanske ska vi byta till fast pris, säger Lisa. Hon går ner i källaren och tittar på mätaren.',
 'De hyr också en plats för bilen på gården. Avgiften för den är fyra hundra kronor i månaden.',
 'Just då ringer telefonen. Det är en säljare från ett annat elbolag som vill att de ska byta. – Vi vill tänka på det först, säger Jonas. Skicka gärna ett mejl.'],
 [ch('q1', 'detail', 'Vad kostar mest för Lisa och Jonas?', ['Hyran', 'Elen', 'Bredbandet', 'Platsen för bilen'],
     'Hyran är det som kostar mest.', '{家賃|やちん}がいちばん{高|たか}いです。'),
  tf('q2', 'detail', 'Bredband ingår i hyran.', False,
     'Uppvärmning och varmvatten ingår i hyran, men inte el och bredband.', '{暖房|だんぼう}とお{湯|ゆ}は{家賃|やちん}に{含|ふく}まれていますが、{電気|でんき}とブロードバンドは{含|ふく}まれていません。'),
  ch('q3', 'detail', 'Varför är elräkningen högre på vintern?', ['De använder mer el, och priset är ofta högre.', 'De har bytt elbolag.', 'Hyran har gått upp.', 'De har köpt en bil.'],
     'På vintern är den högre, för då använder de mer el, och elpriset är ofta högre.', '{冬|ふゆ}は{電気|でんき}をたくさん{使|つか}い、{電気料金|でんきりょうきん}も{高|たか}いことが{多|おお}いからです。'),
  ch('q4', 'usage', 'Vad vill säljaren som ringer?', ['Att de ska byta elbolag', 'Att de ska betala hyran', 'Att de ska hyra en plats för bilen', 'Att de ska titta på mätaren'],
     'Det är en säljare från ett annat elbolag som vill att de ska byta.', '{別|べつ}の{電力会社|でんりょくがいしゃ}の{販売員|はんばいいん}が、{会社|かいしゃ}を{変|か}えてほしいと{思|おも}っています。'),
  tf('q5', 'inference', 'Lisa tycker att elavtalet kanske ska ändras.', True,
     'Kanske ska vi byta till fast pris, säger Lisa.', '{固定料金|こていりょうきん}に{変|か}えたほうがいいかもしれないと{言|い}っています。')])
conv = ('Ni pratar om vad det kostar att bo: hyra, el, uppvärmning, bredband och andra avgifter, i Sverige och i Japan.',
 ['Vad är din största boendekostnad?', 'Vad ingår i hyran där du bor?',
  'Är elen dyr i Japan på vintern eller på sommaren?', 'Vad säger du när en säljare ringer?'])
vd(50, 'avgifter-och-boendekostnader', 'Avgifter och boendekostnader', '{料金|りょうきん}と{住居費|じゅうきょひ}',
   'Lär dig prata om vad det kostar att bo, läsa en elräkning och jämföra elavtal.',
   '{住|す}むのにかかるお{金|かね}について{話|はな}し、{電気代|でんきだい}の{請求書|せいきゅうしょ}を{読|よ}んで、{電気|でんき}の{契約|けいやく}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['hemmet', 'ekonomi'])
