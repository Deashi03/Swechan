import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Så går en aktieaffär till', [
 'Finansmarknaden är ett namn för all handel med pengar, lån, aktier och andra värdepapper. En del av den är aktiemarknaden, alltså all handel med aktier. Den största delen av handeln med svenska aktier sker på börsen i Stockholm. Förr stod människor i ett stort rum och ropade, men i dag sker all handel med datorer.',
 'Ett företag vars aktier köps och säljs på en börs är börsnoterat. Då kan vem som helst bli delägare. Men företaget måste också följa särskilda regler och berätta öppet om sin ekonomi. De flesta svenska företag är inte börsnoterade, utan ägs av några få personer.',
 'Den som vill köpa aktier kan inte själv handla direkt på börsen. Man måste gå via en mäklare, oftast en bank eller ett företag på nätet. Mäklaren tar en avgift för varje köp och varje försäljning. Avgiften kallas courtage. Den som köper och säljer ofta betalar alltså mycket i courtage.',
 'För varje aktie finns det två priser. Köpkursen är det högsta pris som en köpare vill betala just nu. Säljkursen är det lägsta pris som en säljare vill ha. Säljkursen är alltid lite högre än köpkursen. När en köpare och en säljare möts på samma pris blir det en affär.',
 'Många sparare vill inte bara ha svenska aktier. Med en bra geografisk fördelning äger man företag i många delar av världen och är inte beroende av hur det går för ett enda land. Men priserna ändras hela tiden. Om aktierna har gått upp mycket blir de en större del av portföljen än man tänkt. Därför brukar man ombalansera, till exempel en gång om året: man säljer lite av det som har gått upp och köper det som har gått ner.'],
 [ch('q1', 'detail', 'Vad kallas avgiften till mäklaren?', ['Courtage', 'Köpkurs', 'Säljkurs', 'Ränta'],
     'Avgiften kallas courtage.', 'その{手数料|てすうりょう}は「courtage（{売買手数料|ばいばいてすうりょう}）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'De flesta svenska företag är börsnoterade.', False,
     'De flesta svenska företag är inte börsnoterade, utan ägs av några få personer.', 'スウェーデンの{会社|かいしゃ}の{多|おお}くは{上場|じょうじょう}しておらず、{少数|しょうすう}の{人|ひと}が{所有|しょゆう}しています。'),
  ch('q3', 'usage', 'En köpare vill betala högst 50 kronor för en aktie. Vad kallas det priset?', ['Köpkurs', 'Säljkurs', 'Courtage', 'Avkastning'],
     'Köpkursen är det högsta pris som en köpare vill betala just nu.', '{買|か}い{手|て}が{今|いま}{払|はら}ってもよいと{思|おも}ういちばん{高|たか}い{値段|ねだん}が、{買|か}い{値|ね}（köpkurs）です。'),
  tf('q4', 'inference', 'Den som köper och säljer aktier varje dag får betala mycket i avgifter.', True,
     'Den som köper och säljer ofta betalar alltså mycket i courtage.', 'よく{売|う}り{買|か}いする{人|ひと}は、たくさんの{売買手数料|ばいばいてすうりょう}を{払|はら}うことになります。'),
  ch('q5', 'inference', 'Varför vill många ha en geografisk fördelning?', ['För att inte vara beroende av ett enda land', 'För att slippa betala courtage', 'För att få en högre köpkurs', 'För att bara äga svenska aktier'],
     'Med en bra geografisk fördelning äger man företag i många delar av världen och är inte beroende av hur det går för ett enda land.', '{地理的|ちりてき}によく{分散|ぶんさん}すれば、{一|ひと}つの{国|くに}の{状況|じょうきょう}だけに{左右|さゆう}されません。')])
conv = ('Ni pratar om aktier och börsen.',
 ['Känner du någon som äger aktier? Hur köpte hen dem?', 'Vilka börsnoterade företag i Japan eller Sverige känner du till?',
  'Är det bättre att köpa och sälja ofta, eller att behålla aktierna länge? Varför?', 'Vad skulle du göra om börsen föll kraftigt?'])
fd(163, 'att-handla-aktier-pa-borsen', 'Att handla aktier på börsen', '{証券取引所|しょうけんとりひきじょ}での{株|かぶ}の{売買|ばいばい}',
   'Lär dig förstå hur en aktieaffär går till, från mäklaren till priset, och hur man kan hålla ordning på sin portfölj.',
   '{証券会社|しょうけんがいしゃ}から{値段|ねだん}の{決|き}まり{方|かた}まで、{株|かぶ}の{取引|とりひき}の{流|なが}れを{理解|りかい}し、{自分|じぶん}のポートフォリオをどう{整|ととの}えるかがわかるようになります。',
   'B2', reading, conv, tags=['ekonomi', 'sparande'])
