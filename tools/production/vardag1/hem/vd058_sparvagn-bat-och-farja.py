import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.brygga.3', defSv='Konstgjorda tänder som tandläkaren sätter fast vid tänderna bredvid, där en tand saknas.',
    defJa='{歯|は}がないところを{埋|う}めるために、{歯医者|はいしゃ}がとなりの{歯|は}に{固定|こてい}する{人工|じんこう}の{歯|は}。')
fix('s.vagn.1', defSv='En av de delar som ett tåg har, där man sitter när man reser.',
    defJa='{電車|でんしゃ}の{一|ひと}つ{一|ひと}つの{部分|ぶぶん}で、{乗|の}る{人|ひと}が{座|すわ}るところ。')
fix('s.avgångstavla.1', defSv='En skylt som visar när nästa buss, tåg eller båt går.',
    defJa='{次|つぎ}のバスや{電車|でんしゃ}や{船|ふね}がいつ{出|で}るかを{示|しめ}す{表示板|ひょうじばん}。')
fix('s.avgång.1', defSv='När en buss eller ett tåg går från en plats, eller den tid då det sker.')
reading = ('Till jobbet med båt', [
 'Kenji bor i Göteborg. Varje morgon åker han spårvagn till jobbet. Han sitter alltid i den första vagnen, för där finns det plats.',
 'På sommaren tar han hellre pendelbåten. Den går från en kaj nära hans hus. På avgångstavlan ser han att nästa avgång är om fem minuter.',
 'Båten lägger till vid kajen, och Kenji går på. Under resan dricker han kaffe och tittar på vattnet och de andra båtarna.',
 'På lördag ska Kenji och hans vän Karin åka till en ö i skärgården. De kör bil till hamnen och tar bilfärjan över. Färjan går varje timme, så de behöver inte vänta länge.',
 'På ön har Karins familj ett litet hus med en egen brygga. – Här badar vi varje morgon, säger Karin. Kenji hoppar i från bryggan. Vattnet är kallt, men han skrattar. – Det här är bättre än spårvagnen, säger han.'],
 [ch('q1', 'detail', 'Var sitter Kenji i spårvagnen?', ['I den första vagnen', 'I den sista vagnen', 'Nära dörren', 'Han står alltid.'],
     'Han sitter alltid i den första vagnen, för där finns det plats.', '{先頭|せんとう}の{車両|しゃりょう}には{席|せき}があるので、いつもそこに{座|すわ}ります。'),
  ch('q2', 'usage', 'Hur vet Kenji när nästa båt går?', ['Han tittar på avgångstavlan.', 'Han ringer till Karin.', 'Han frågar på bryggan.', 'Han läser i en tidning.'],
     'På avgångstavlan ser han att nästa avgång är om fem minuter.', '{発車|はっしゃ}{案内|あんない}{板|ばん}を{見|み}て、{次|つぎ}の{便|びん}が5{分後|ふんご}だとわかります。'),
  tf('q3', 'detail', 'Pendelbåten går från en brygga på ön.', False,
     'Den går från en kaj nära hans hus.', '{水上|すいじょう}バスは、ケンジの{家|いえ}の{近|ちか}くの{岸壁|がんぺき}から{出|で}ます。'),
  ch('q4', 'detail', 'Hur kommer Kenji och Karin till ön?', ['Med bilfärjan', 'Med pendelbåten', 'Med spårvagnen', 'Med flyg'],
     'De kör bil till hamnen och tar bilfärjan över.', '{車|くるま}で{港|みなと}まで{行|い}き、カーフェリーで{渡|わた}ります。'),
  tf('q5', 'inference', 'Kenji tycker om att bada från bryggan, fast vattnet är kallt.', True,
     'Vattnet är kallt, men han skrattar.', '{水|みず}は{冷|つめ}たいですが、ケンジは{笑|わら}っていて、{路面電車|ろめんでんしゃ}より{好|す}きだと{言|い}います。')])
conv = ('Ni pratar om att resa med spårvagn, båt och färja i Sverige och i Japan.',
 ['Hur åker du till jobbet eller skolan?', 'Har du åkt färja? Vart?',
  'Finns det spårvagnar i din stad i Japan?', 'Vill du hellre åka båt eller tåg? Varför?'])
vd(58, 'sparvagn-bat-och-farja', 'Med spårvagn, båt och färja', '{路面電車|ろめんでんしゃ}、{船|ふね}、フェリーで',
   'Lär dig prata om att resa med spårvagn och båt, läsa när nästa avgång är och berätta om en tur till en ö.',
   '{路面電車|ろめんでんしゃ}や{船|ふね}での{移動|いどう}について{話|はな}し、{次|つぎ}の{便|びん}がいつかを{読|よ}み{取|と}り、{島|しま}への{小旅行|しょうりょこう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['resor', 'kollektivtrafik'])
