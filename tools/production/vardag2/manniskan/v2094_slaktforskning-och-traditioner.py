import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bakåt-i-släkten.1', defSv='Längre tillbaka i tiden, bland dem i släkten som levde före en.',
    explanation={'sv': 'Bakåt i släkten betyder längre tillbaka i tiden, bland dem i släkten som levde före en, till exempel farföräldrarnas föräldrar. Man säger till exempel att man har letat tre generationer bakåt i släkten.',
                 'ja': '「bakåt i släkten」は、{祖父母|そふぼ}の{親|おや}など、{自分|じぶん}より{前|まえ}に{生|い}きていた{一族|いちぞく}の{人|ひと}たちをたどって{時間|じかん}をさかのぼることです。たとえば「3{世代|せだい}{前|まえ}まで{家系|かけい}をさかのぼって{調|しら}べた」のように{使|つか}います。'})
fix('s.kyrkbok.1', explanation={'sv': 'Kyrkböcker är gamla böcker där prästen skrev upp alla som föddes, gifte sig, flyttade och dog i församlingen. I Sverige började man med det på 1600-talet, och därför kan svenskar ofta hitta personer i sin släkt flera hundra år bakåt. I dag finns många kyrkböcker digitalt på nätet.',
    'ja': '「kyrkbok」は、{教区|きょうく}で{生|う}まれた{人|ひと}・{結婚|けっこん}した{人|ひと}・{引|ひ}っ{越|こ}した{人|ひと}・{亡|な}くなった{人|ひと}を{牧師|ぼくし}が{書|か}き{記|しる}した{古|ふる}い{記録|きろく}です。スウェーデンでは1600{年代|ねんだい}に{始|はじ}まったので、{何百年|なんびゃくねん}も{前|まえ}の{一族|いちぞく}の{人|ひと}を{見|み}つけられることがよくあります。{今|いま}では{多|おお}くがデジタル{化|か}されてインターネットで{見|み}られます。'})
fix('s.släktforskare.1', explanation={'sv': 'En släktforskare är en person som letar efter information om sin släkt, oftast på fritiden. Många släktforskare har slutat arbeta och har tid att läsa gamla dokument, men intresset växer också bland unga. Det finns föreningar där släktforskare hjälper varandra.',
    'ja': '「släktforskare」は、たいてい{趣味|しゅみ}として、{自分|じぶん}の{一族|いちぞく}について{調|しら}べる{人|ひと}です。{仕事|しごと}を{辞|や}めて{古|ふる}い{書類|しょるい}を{読|よ}む{時間|じかん}のある{人|ひと}が{多|おお}いですが、{若|わか}い{人|ひと}の{間|あいだ}でも{関心|かんしん}が{高|たか}まっています。{調査|ちょうさ}をする{人|ひと}たちが{助|たす}け{合|あ}う{会|かい}もあります。'})

reading = ('Morfars stora intresse', [
 'Elins morfar Lars är släktforskare. Varje vecka sitter han vid datorn och läser gamla kyrkböcker. Han har kommit tio generationer bakåt i släkten, ända till 1600-talet.',
 'I somras åkte han till ett arkiv i Dalarna. Där hittade han brev från en bonde som var Elins farfars farfar. – Vi har våra rötter i en liten by vid Siljan, säger han stolt.',
 'Elin har en annan historia också. Hennes farmor och farfar adopterade hennes pappa Nils från Sydkorea när han var ett år. Han har sina rötter i Korea, och förra året reste han dit för första gången.',
 'I familjen finns en släktklenod: en gammal klocka från byn i Dalarna. Den har gått i arv i över hundra år, från förälder till barn. En dag ska Elin få den.',
 'Familjen försöker också hålla liv i gamla traditioner. Varje jul gör morfar samma bröd som hans mormor gjorde. Men i år ville Elin bryta en tradition och laga koreansk mat på julafton. Alla tyckte att det var gott, och nu har de två traditioner.',
 ], [
  ch('q1', 'detail', 'Vad läser morfar Lars vid datorn?', ['Gamla kyrkböcker', 'Nyheter', 'Recept', 'Mejl från Korea'],
     'Varje vecka sitter han vid datorn och läser gamla kyrkböcker.', 'ラーシュはパソコンで{古|ふる}い{教会記録簿|きょうかいきろくぼ}を{読|よ}んでいます。'),
  ch('q2', 'detail', 'Var hittade Lars breven?', ['I ett arkiv i Dalarna', 'På vinden hemma', 'I en kyrka i Korea', 'På ett bibliotek i Stockholm'],
     'I somras åkte han till ett arkiv i Dalarna.', 'ラーシュはダーラナ{地方|ちほう}の{記録保管所|きろくほかんじょ}に{行|い}きました。'),
  tf('q3', 'detail', 'Elins pappa föddes i Sydkorea.', True,
     'Hennes farmor och farfar adopterade hennes pappa Nils från Sydkorea när han var ett år.', 'エリンのお{父|とう}さんは1{歳|さい}のときに{韓国|かんこく}から{養子|ようし}として{迎|むか}えられました。'),
  ch('q4', 'usage', 'Vad betyder det att klockan har ”gått i arv”?', ['Den har getts vidare i familjen.', 'Den har sålts många gånger.', 'Den har gått sönder.', 'Den har köpts i en affär.'],
     'Den har gått i arv i över hundra år, från förälder till barn.', 'その{時計|とけい}は100{年以上|ねんいじょう}、{親|おや}から{子|こ}へ{受|う}け{継|つ}がれてきました。'),
  tf('q5', 'inference', 'Familjen slutade göra morfars bröd när Elin lagade koreansk mat.', False,
     'Alla tyckte att det var gott, och nu har de två traditioner.', '{家族|かぞく}は{両方|りょうほう}の{伝統|でんとう}を{続|つづ}けています。'),
 ])
conv = ('Ni pratar om släkten, var man kommer ifrån och om familjens traditioner.',
 ['Hur långt bakåt i släkten vet du något om din familj?', 'Finns det en släktklenod i din familj?', 'Vilka traditioner försöker din familj hålla liv i?', 'Har din familj någon gång brutit en tradition? Vad hände?'])
v2(94, 'slaktforskning-och-traditioner', 'Släktforskning och traditioner', '{家系調査|かけいちょうさ}と{伝統|でんとう}',
   'Lär dig berätta var din släkt kommer ifrån, vilka saker och traditioner som går vidare i familjen och hur man letar efter personer som levde i släkten förr.',
   '{自分|じぶん}の{一族|いちぞく}がどこから{来|き}たか、{家族|かぞく}で{受|う}け{継|つ}がれている{物|もの}や{伝統|でんとう}、{祖先|そせん}の{調|しら}べ{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'släkt'])
