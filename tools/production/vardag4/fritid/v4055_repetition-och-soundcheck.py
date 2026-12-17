import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.rigga.1', explanation={
    'sv': 'Den som riggar bär in, ställer upp och kopplar ihop sladdar, högtalare och lampor. Ordet kommer från båtar, där man riggar när man gör båten klar att segla. Efter spelningen riggar man ner allt igen.',
    'ja': '「rigga」する{人|ひと}は、ケーブルやスピーカー、ライトを{運|はこ}び{込|こ}み、{並|なら}べてつなぎます。もとは{船|ふね}の{言葉|ことば}で、{帆船|はんせん}を{航海|こうかい}できるように{準備|じゅんび}することを{言|い}います。ライブの{後|あと}は「rigga ner（{撤収|てっしゅう}する）」します。'})
fix('s.orkesterdike.1', explanation={
    'sv': 'Orkesterdiket är som en lång grop framför scenen. Det ligger lägre än scenen, så att publiken ser dem som sjunger och dansar men inte musikerna. Ofta ser man bara dirigentens huvud.',
    'ja': 'オーケストラピットは、ステージの{前|まえ}にある{長|なが}い{溝|みぞ}のような{場所|ばしょ}です。ステージより{低|ひく}いので、{観客|かんきゃく}には{歌|うた}ったり{踊|おど}ったりする{人|ひと}が{見|み}えて、{演奏者|えんそうしゃ}は{見|み}えません。{指揮者|しきしゃ}の{頭|あたま}だけが{見|み}えることがよくあります。'})
reading = ('Första spelningen', [
 'Kenji spelar gitarr i ett band med tre vänner från en kurs. Bandet har en replokal i källaren under en skola. Där repeterar de varje tisdag kväll. På lördag ska de spela på ett kafé i stan, och det blir deras första spelning.',
 'På den sista repetitionen vill de spela igenom alla låtar. Först stämmer Kenji och Johan sina gitarrer. Sedan spelar de i samma ordning som på låtlistan. Sist står en gammal hitlåt, som alla i publiken säkert kan. Maja, som sjunger, tycker att det går bra, men Oskar vill öva mer på den sista låten.',
 'På lördag kommer de till kaféet klockan tre. De riggar allt: förstärkare, mikrofoner och långa sladdar över golvet. Sara, som är ljudtekniker, hjälper dem. Sedan är det soundcheck. Sara ber alla att spela lite, en i taget, och hon ändrar ljudnivån för varje instrument.',
 '– Jag hör inte min röst, säger Maja. Sara höjer hennes medhörning. Plötsligt låter det högt och gällt i högtalarna. – Rundgång! ropar Sara och sänker volymen snabbt. Maja stod för nära högtalaren med mikrofonen.',
 'Klockan sju är allt klart. Johan spelar annars fiol på operan, där han sitter i orkesterdiket. – Här ser publiken mig i alla fall, skrattar han. Kenji tittar på låtlistan. I Japan spelade han aldrig i ett band, men nu känner han sig redo.'],
 [ch('q1', 'detail', 'Var repeterar bandet?', ['I en replokal under en skola', 'På kaféet i Göteborg', 'Hemma hos Kenji', 'I en kyrka'],
     'Bandet har en replokal i källaren under en skola.', '{学校|がっこう}の{地下|ちか}にある{練習室|れんしゅうしつ}で{練習|れんしゅう}します。'),
  ch('q2', 'usage', 'Vad gör bandet när de spelar igenom låtarna?', ['De spelar alla låtar utan att stanna', 'De spelar bara den sista låten', 'De lyssnar på låtarna', 'De skriver nya låtar'],
     'På den sista repetitionen vill de spela igenom alla låtar.', 'すべての{曲|きょく}を{止|と}まらずに{演奏|えんそう}します。'),
  ch('q3', 'inference', 'Varför blir det rundgång?', ['Maja står för nära högtalaren med mikrofonen', 'Sladden går sönder', 'Oskar spelar för fort', 'Kenji har inte stämt gitarren'],
     'Maja stod för nära högtalaren med mikrofonen.', 'マヤがマイクを{持|も}ってスピーカーに{近|ちか}づきすぎたからです。'),
  tf('q4', 'detail', 'Sara höjer Majas medhörning för att Maja inte hör sin röst.', True,
     '– Jag hör inte min röst, säger Maja. Sara höjer hennes medhörning.', 'マヤが{自分|じぶん}の{声|こえ}が{聞|き}こえないと{言|い}ったので、サラはモニターを{上|あ}げました。'),
  tf('q5', 'inference', 'Kenji har spelat i många band i Japan.', False,
     'I Japan spelade han aldrig i ett band, men nu känner han sig redo.', '{日本|にほん}ではバンドで{演奏|えんそう}したことがありませんでした。')])
conv = ('Ni pratar om att öva och förbereda en spelning.',
 ['Har du spelat eller sjungit i ett band eller en kör? Var repeterade ni?', 'Vad tycker du är svårast före en spelning?', 'Varför är det viktigt att göra soundcheck?', 'Vilken hitlåt skulle du vilja spela eller sjunga?'])
v4(55, 'repetition-och-soundcheck', 'Repetition och soundcheck', 'リハーサルとサウンドチェック',
   'Lär dig prata om att förbereda en spelning: repetera, ställa upp utrustningen och göra soundcheck, så att ljudet blir bra för både publik och musiker.',
   'ライブの{準備|じゅんび}について{話|はな}せるようになります。リハーサル、{機材|きざい}のセッティング、{観客|かんきゃく}にも{演奏者|えんそうしゃ}にもよい{音|おと}にするためのサウンドチェックについて{学|まな}びます。',
   'B1', reading, conv, tags=['vardag', 'fritid', 'musik'])
