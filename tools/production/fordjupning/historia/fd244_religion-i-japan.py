import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.elixir.1', defSv='En dryck som man förr trodde kunde göra sjuka friska eller ge liv för alltid.')
reading = ('Många religioner i samma liv', [
 'Om man frågar japaner om de är religiösa, svarar många nej. Ändå är religion en stor del av livet i Japan. Man går till en helgedom för shintoismens gudar när ett barn har fötts, och de flesta begravningar följer buddhismen. Att man på det här sättet följer flera religioner på samma gång kallas synkretism.',
 'Synkretismen syns tydligt vid nyår. På nyårsnatten slår munkarna tempelklockan 108 gånger, en gång för varje begär som människan har enligt buddhismen. Under de första dagarna av januari gör sedan miljontals människor ett nyårsbesök, oftast i en helgedom för shintoismens gudar. Många köper också bilder av de sju lyckogudarna. De kommer från Japan, Kina och Indien och reser tillsammans i ett skepp.',
 'I många hem finns det två husaltare: ett skåp från buddhismen för de döda i familjen och en liten hylla för shintoismens gudar. Familjen ställer fram ris, frukt eller te och ber en kort stund. Vid zentemplen finns ofta en stenträdgård med sand och stenar, där man kan sitta tyst och tänka.',
 'Även tankar från Kina har kommit till Japan. Taoismen lär att man ska vara följsam som vatten, som är mjukt men ändå kan göra hål i sten. I Kina försökte man inom taoismen länge göra ett elixir som skulle ge liv för alltid. I dag är det mer vanligt att man gör tai chi i parken på morgonen.',
 'Till och med kristendomen har fått en plats. Många japanska par gifter sig i ett kapell på ett hotell, fast de inte är kristna. För många är religion alltså mer något man gör än något man tror på.',
 ], [
  ch('q1', 'detail', 'Hur många gånger slår munkarna tempelklockan på nyårsnatten?', ['108 gånger', '7 gånger', '12 gånger', '1 000 gånger'],
     'På nyårsnatten slår munkarna tempelklockan 108 gånger, en gång för varje begär som människan har enligt buddhismen.', '{大晦日|おおみそか}の{夜|よる}、{僧|そう}は{鐘|かね}を108{回|かい}つきます。{仏教|ぶっきょう}でいう{人間|にんげん}の{煩悩|ぼんのう}の{数|かず}です。'),
  ch('q2', 'usage', 'Vad kallas det när man följer flera religioner på samma gång?', ['Synkretism', 'Nyårsbesök', 'Elixir', 'Tai chi'],
     'Att man på det här sättet följer flera religioner på samma gång kallas synkretism.', 'このように{同時|どうじ}にいくつもの{宗教|しゅうきょう}に{従|したが}うことを「synkretism」と{言|い}います。'),
  tf('q3', 'detail', 'I många japanska hem finns det två husaltare.', True,
     'I många hem finns det två husaltare: ett skåp från buddhismen för de döda i familjen och en liten hylla för shintoismens gudar.', '{多|おお}くの{家|いえ}には、{仏教|ぶっきょう}の{仏壇|ぶつだん}と{神道|しんとう}の{神棚|かみだな}の{二|ふた}つがあります。'),
  tf('q4', 'inference', 'De flesta par som gifter sig i ett kapell i Japan är kristna.', False,
     'Många japanska par gifter sig i ett kapell på ett hotell, fast de inte är kristna.', '{多|おお}くのカップルは、キリスト{教徒|きょうと}ではないのに、ホテルの{礼拝堂|れいはいどう}で{結婚式|けっこんしき}を{挙|あ}げます。'),
  ch('q5', 'inference', 'Vad menar texten med att religion är mer något man gör än något man tror på?', ['Man följer seder fast man inte säger att man är religiös', 'Man tror på en gud men går aldrig till ett tempel', 'Man måste vara munk för att be', 'Man gör bara tai chi'],
     'Om man frågar japaner om de är religiösa, svarar många nej. Ändå är religion en stor del av livet i Japan.', '{多|おお}くの{日本人|にほんじん}は{自分|じぶん}を{宗教的|しゅうきょうてき}ではないと{言|い}いますが、{宗教|しゅうきょう}の{習慣|しゅうかん}は{生活|せいかつ}の{大|おお}きな{部分|ぶぶん}を{占|し}めています。'),
 ])
conv = ('Ni jämför hur religion syns i vardagen i Japan och i Sverige.',
 ['Brukar du göra ett nyårsbesök? Vad gör du då?', 'Finns det ett husaltare hemma hos dig eller hos någon i din familj?', 'Vilka seder i Sverige kommer från kristendomen, fast många inte är kristna?', 'Varför tror du att många japaner säger att de inte är religiösa?'])
fd(244, 'religion-i-japan', 'Religion i Japan', '{日本|にほん}の{宗教|しゅうきょう}',
   'Lär dig berätta hur shintoism, buddhism och tankar från Kina blandas i det japanska vardagslivet, till exempel vid nyår och i hemmet. Du kan också förklara på svenska varför många japaner säger att de inte är religiösa.',
   '{神道|しんとう}、{仏教|ぶっきょう}、{中国|ちゅうごく}から{来|き}た{考|かんが}え{方|かた}が、お{正月|しょうがつ}や{家庭|かてい}などの{日本|にほん}の{日常生活|にちじょうせいかつ}でどのように{混|ま}ざり{合|あ}っているかを{説明|せつめい}できるようになります。また、{多|おお}くの{日本人|にほんじん}が{自分|じぶん}を{宗教的|しゅうきょうてき}ではないと{言|い}う{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'Japan'])
