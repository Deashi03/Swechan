import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.foundation.1', defSv='En kräm i samma färg som huden, som man har över hela ansiktet när man sminkar sig.',
    defJa='{肌|はだ}と{同|おな}じ{色|いろ}のクリームで、{化粧|けしょう}をするときに{顔全体|かおぜんたい}につけるもの。',
    explanation={'sv': 'Foundation är en kräm i samma färg som huden. Man har den över hela ansiktet när man sminkar sig, så att huden ser jämn ut. Det är viktigt att färgen passar ens hudton.',
                 'ja': '「foundation」は{肌|はだ}と{同|おな}じ{色|いろ}のクリームです。{化粧|けしょう}をするとき、{肌|はだ}をきれいに{見|み}せるために{顔|かお}{全体|ぜんたい}に{塗|ぬ}ります。{自分|じぶん}の{肌|はだ}の{色|いろ}に{合|あ}うことが{大切|たいせつ}です。'})
reading = ('Lisa vill köpa', [
 'Eriks syster Lisa och hennes sambo Emil funderar på att köpa en bostadsrätt. Bostadsmarknaden är svår och bostadspriserna är höga, men de har sparat ihop en kontantinsats.',
 'De hittar en trea i ett gammalt hus. Huset var hyresrätter förut, men efter en ombildning är det nu en bostadsrättsförening.',
 'Mäklaren säger att månadsavgiften är fem tusen kronor. Lisa läser årsredovisningen. Bostadsrättsföreningen har en god ekonomi.',
 'I underhållsplanen står det att det blir stambyte om tre år. ”Då kommer det nog en avgiftshöjning”, säger Emil.',
 'Emil frågar om man kan riva väggen mellan köket och vardagsrummet. ”Ja, men ni måste ansöka om tillstånd först”, säger mäklaren. Andrahandsuthyrning är också möjlig, om bostadsrättsföreningen godkänner den.',
 'På väg ut läser de anslagstavlan vid porten. Där står det att det finns en kemtvätt i huset bredvid, och att någon har hittat en liten flaska foundation i tvättstugan. – Det verkar vara ett trevligt hus, säger Lisa och skrattar.'],
 [ch('q1', 'detail', 'Vad var huset förut?', ['Ett hus med hyresrätter', 'En skola', 'En affär', 'Ett hus med bostadsrätter'],
     'Huset var hyresrätter förut, men efter en ombildning är det nu en bostadsrättsförening.', 'この{建物|たてもの}は{以前|いぜん}は{賃貸住宅|ちんたいじゅうたく}でしたが、{分譲|ぶんじょう}に{転換|てんかん}されて{今|いま}は{住宅組合|じゅうたくくみあい}になっています。'),
  ch('q2', 'usage', 'Vem betalar man månadsavgiften till?', ['Till bostadsrättsföreningen', 'Till mäklaren', 'Till kemtvätten', 'Till den som sålde lägenheten'],
     'Mäklaren säger att månadsavgiften är fem tusen kronor.', '「månadsavgift」は、{住宅組合|じゅうたくくみあい}に{毎月払|まいつきはら}うお{金|かね}です。この{物件|ぶっけん}では{月|つき}5000クローナです。'),
  tf('q3', 'detail', 'Bostadsrättsföreningen har dålig ekonomi.', False,
     'Bostadsrättsföreningen har en god ekonomi.', 'リサが{年次報告書|ねんじほうこくしょ}を{読|よ}むと、{組合|くみあい}の{財政|ざいせい}は{健全|けんぜん}だとわかります。'),
  ch('q4', 'inference', 'Varför tror Emil att avgiften kommer att gå upp?', ['För att det blir stambyte om tre år', 'För att bostadspriserna är höga', 'För att lägenheten är stor', 'För att huset är nytt'],
     'I underhållsplanen står det att det blir stambyte om tre år.', '{長期修繕計画|ちょうきしゅうぜんけいかく}によると3{年後|ねんご}に{配管|はいかん}の{交換工事|こうかんこうじ}があり、そのお{金|かね}のために{管理費|かんりひ}が{上|あ}がると{考|かんが}えています。'),
  ch('q5', 'detail', 'Vad måste de göra innan de river väggen?', ['Ansöka om tillstånd', 'Betala en kontantinsats', 'Sälja lägenheten', 'Ringa elbolaget'],
     '”Ja, men ni måste ansöka om tillstånd först”, säger mäklaren.', '{壁|かべ}を{壊|こわ}す{前|まえ}に、まず{許可|きょか}を{申請|しんせい}しなければなりません。')])
conv = ('Ni pratar om att köpa och äga en bostad: bostadsrätt, månadsavgift, kontantinsats och bostadsmarknaden i Sverige och Japan.',
 ['Vill du hellre hyra eller köpa en bostad? Varför?', 'Vad ska man kontrollera innan man köper en lägenhet?', 'Hur är bostadsmarknaden där du kommer ifrån?', 'Finns det något som liknar bostadsrätt i Japan?'])
v4(123, 'bostadsratt-och-forening', 'Bostadsrätt och förening', '{分譲|ぶんじょう}マンション{利用権|りようけん}と{住宅組合|じゅうたくくみあい}',
   'Lär dig hur det fungerar att äga en bostadsrätt, vad föreningen bestämmer och vad du ska titta på innan du köper.',
   '{分譲|ぶんじょう}マンションの{利用権|りようけん}を{持|も}つとはどういうことか、{組合|くみあい}が{何|なに}を{決|き}めるか、{買|か}う{前|まえ}に{何|なに}を{確|たし}かめるべきかを{学|まな}びます。',
   'B1', reading, conv, tags=['hemmet', 'ekonomi'], factSources=[{'text': 'Bostadsrättsföreningen äger huset, och medlemmarna har rätt att använda var sin lägenhet.', 'source': 'Bostadsrättslagen (1991:614), 1 kap. 1 §', 'checked': '2026-11-26', 'recheck': 'årligen'}, {'text': 'Andrahandsuthyrning och större ändringar i lägenheten, till exempel att riva en bärande vägg, kräver styrelsens tillstånd.', 'source': 'Bostadsrättslagen (1991:614), 7 kap. 7 och 10 §§', 'checked': '2026-11-26', 'recheck': 'årligen'}])
