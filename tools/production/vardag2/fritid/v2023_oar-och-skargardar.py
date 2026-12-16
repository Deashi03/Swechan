import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.omväxlande.1', examples=[{'sv': 'Stigen går genom ett omväxlande landskap med skog, sjöar och fjäll.', 'ja': 'その{小道|こみち}は、{森|もり}や{湖|みずうみ}、{山|やま}のある{変化|へんか}に{富|と}んだ{風景|ふうけい}の{中|なか}を{通|とお}っています。'}])
fix('s.atoll.1', explanation={'sv': 'En atoll har vuxit fram under mycket lång tid runt ett gammalt berg som långsamt har sjunkit ner i havet. På en atoll ligger marken bara några meter över havet. Därför är många atoller i dag i fara när havet stiger.',
    'ja': '{環礁|かんしょう}は、ゆっくり{海|うみ}に{沈|しず}んだ{古|ふる}い{山|やま}の{周|まわ}りに、とても{長|なが}い{時間|じかん}をかけてできたものです。{環礁|かんしょう}の{土地|とち}は{海面|かいめん}から{数|すう}メートルしか{高|たか}くありません。そのため、{海面|かいめん}が{上|あ}がると、{今|いま}{多|おお}くの{環礁|かんしょう}が{危険|きけん}にさらされます。'})
fix('s.isolerad.2', explanation={'sv': 'Isolerad kan också betyda att en plats inte har någon väg kvar till andra, så att inga människor och inga varor kan komma dit. Om alla vägar och broar är stängda blir en by eller en stad isolerad. Man säger ofta att platsen är helt isolerad.',
    'ja': '「isolerad」は、ある{場所|ばしょ}にほかの{場所|ばしょ}への{道|みち}がなくなり、{人|ひと}も{物|もの}も{来|こ}られなくなるという{意味|いみ}もあります。{道路|どうろ}や{橋|はし}がすべて{通行止|つうこうど}めになると、{村|むら}や{町|まち}は{孤立|こりつ}します。「helt isolerad（{完全|かんぜん}に{孤立|こりつ}した）」とよく{言|い}います。'})

reading = ('Livet på en ö', [
 'Sofia bor på en liten ö i skärgården utanför Stockholm. Skärgården där består av ungefär 30 000 öar, holmar och skär. Bara några av dem har vägar och affärer.',
 'Hon är en av de femtio personer som bor där hela året. Varje morgon tar hennes barn skärgårdsbåten från bryggan till skolan på fastlandet. När isen ligger på vintern är ön nästan isolerad, men en större färja kan ibland ta sig fram genom isen.',
 'Ön ligger i ytterskärgården, långt ut mot havet. Den är karg, med släta berg, lite gräs och några låga träd. Runt omkring finns många små obebodda skär där bara fåglar bor.',
 'När det blåser mycket ligger Sofias båt i lä bakom en holme. – Vinden är det svåraste här, säger hon. – Men livet är omväxlande: på sommaren kommer turister och på vintern är det helt tyst. Och när solen lyser på alla öarna vill jag inte bo någon annanstans.',
 'Sverige har mer än 200 000 öar, och Japan har över 14 000. Den största svenska ön är Gotland. Långt borta, söder om Indien, finns Maldiverna, en ögrupp av låga atoller.',
 ], [
  ch('q1', 'detail', 'Hur många öar, holmar och skär finns det ungefär i skärgården utanför Stockholm?', ['Ungefär 30 000', 'Ungefär 50', 'Ungefär 200 000', 'Ungefär 14 000'],
     'Skärgården där består av ungefär 30 000 öar, holmar och skär.', 'ストックホルム{沖|おき}の{群島|ぐんとう}には、{島|しま}や{小島|こじま}、{岩礁|がんしょう}が{約|やく}3{万|まん}あります。'),
  ch('q2', 'detail', 'Hur kommer Sofias barn till skolan?', ['Med skärgårdsbåten', 'Med bil över en bro', 'De går över isen varje dag', 'Med flyg'],
     'Varje morgon tar hennes barn skärgårdsbåten från bryggan till skolan på fastlandet.', '{毎朝|まいあさ}、{子|こ}どもたちは{桟橋|さんばし}から{連絡船|れんらくせん}に{乗|の}って{本土|ほんど}の{学校|がっこう}に{行|い}きます。'),
  ch('q3', 'usage', 'Vad betyder det att Sofias båt ligger i lä bakom en holme?', ['Att den har skydd mot vinden', 'Att den ligger långt ute på havet', 'Att den är trasig', 'Att den väntar på färjan'],
     'När det blåser mycket ligger Sofias båt i lä bakom en holme.', '「i lä」は{風|かぜ}が{当|あ}たらない{場所|ばしょ}にあるという{意味|いみ}です。'),
  tf('q4', 'detail', 'På Sofias ö växer det mycket skog.', False,
     'Den är karg, med släta berg, lite gräs och några låga träd.', 'その{島|しま}はやせていて、{岩|いわ}と{少|すこ}しの{草|くさ}、{低|ひく}い{木|き}が{何本|なんぼん}かあるだけです。'),
  tf('q5', 'inference', 'Sofia trivs på ön trots vinden.', True,
     'Och när solen lyser på alla öarna vill jag inte bo någon annanstans.', '{風|かぜ}はたいへんですが、ソフィアはほかの{場所|ばしょ}に{住|す}みたくないと{言|い}っています。'),
 ])
conv = ('Ni pratar om öar och om att bo långt från staden.',
 ['Har du bott eller varit på en liten ö? Hur var det?', 'Vilka öar i Japan eller Sverige skulle du vilja besöka?', 'Vad är bra och dåligt med att bo isolerat?', 'Hur skulle du ta dig till jobbet om du bodde i skärgården?'])
v2(23, 'oar-och-skargardar', 'Öar och skärgårdar', '{島|しま}と{群島|ぐんとう}',
   'Lär dig beskriva öar och skärgårdar, och berätta hur det är att bo på en ö långt ute mot havet.',
   '{島|しま}や{群島|ぐんとう}の{様子|ようす}を{説明|せつめい}し、{海|うみ}に{近|ちか}い{遠|とお}くの{島|しま}で{暮|く}らすのがどんな{感|かん}じかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['fritid', 'natur', 'skärgård'],
   factSources=[('Sverige har mer än 200 000 öar.', 'SCB: Öar i Sverige (scb.se)', 'aldrig'),
                ('Japan har över 14 000 öar.', 'Kokudo Chiriin (GSI): räkning av Japans öar 2023 (gsi.go.jp)', 'aldrig')])
