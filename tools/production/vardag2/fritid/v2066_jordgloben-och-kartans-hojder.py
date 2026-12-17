import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.svacka.1', explanation={'sv': 'En svacka är en liten sänka i marken, där det är lägre än runt omkring. Där kan det samlas vatten eller kall luft. Ordet används också om en tid när något går sämre, till exempel en svacka i ekonomin.',
    'ja': '「svacka」は、{周|まわ}りより{低|ひく}くなっている{地面|じめん}の{小|ちい}さなくぼみです。そこには{水|みず}や{冷|つめ}たい{空気|くうき}がたまることがあります。{景気|けいき}の{落|お}ち{込|こ}みのように、{物事|ものごと}がうまくいかない{時期|じき}についても{使|つか}います。'})
fix('s.stigning.1', explanation={'sv': 'En stigning är en sträcka där vägen går uppåt. Man talar om en lång, kort, svag eller kraftig stigning. Ordet är vanligt när man beskriver vägar för cykel och stigar för den som vandrar. Det kan också betyda att något ökar, till exempel en stigning i priserna.',
    'ja': '「stigning」は、{道|みち}が{上|のぼ}りになっている{区間|くかん}です。{長|なが}い、{短|みじか}い、ゆるやかな、きつい「stigning」などと{言|い}います。{自転車|じてんしゃ}の{道|みち}やハイキングの{小道|こみち}を{説明|せつめい}するときによく{使|つか}います。{物価|ぶっか}の{上昇|じょうしょう}のように、{何|なに}かが{増|ふ}えることも{意味|いみ}します。'})
fix('s.höjdprofil.1', examples=[
    {'sv': 'Höjdprofilen visar att den sista delen av stigen är tung.', 'ja': '{高低図|こうていず}を{見|み}ると、{小道|こみち}の{最後|さいご}の{部分|ぶぶん}がきついことがわかります。'},
    {'sv': 'I appen kan man se höjdprofilen för hela loppet.', 'ja': 'アプリでは、レース{全体|ぜんたい}の{高低図|こうていず}を{見|み}ることができます。'}])

reading = ('Från jordglob till fjällkarta', [
 'Hiroshi har köpt en jordglob till sin dotter Maja. – Titta, säger han. Den tunna linjen runt mitten är ekvatorn. Längst upp är nordpolen och längst ner sydpolen. Globen lutar lite, precis som jordaxeln.',
 'Maja ser att det finns fler linjer. Några går från nordpolen till sydpolen. – De heter meridianer, förklarar Hiroshi. Den viktigaste går genom London. Maja hittar Japan långt österut. – Det är långt bort, säger hon. – Ja. Och en vind från öster kallas östlig, och en vind från väster kallas västlig, säger Hiroshi. I Sverige kommer det oftast västliga vindar från havet.',
 'Sedan tar Hiroshi fram en fjällkarta. De ska vandra i sommar. – De bruna linjerna är höjdkurvor, säger han. Ekvidistansen är tjugo meter, så mellan två linjer går marken tjugo meter upp eller ner.',
 '– Där linjerna ligger tätt blir det en brant stigning, säger Hiroshi. Och här, där linjerna bildar en liten ring utan topp i mitten, finns en svacka. Där kan det vara blött.',
 'I mobilen visar han höjdprofilen för hela turen. Den börjar lågt vid sjön, går upp mot toppen och ner igen. – Det ser ut som en jättestor ryggsäck från sidan, skrattar Maja.',
 ], [
  ch('q1', 'detail', 'Var går den viktigaste meridianen, enligt Hiroshi?', ['Genom London', 'Genom Tokyo', 'Genom Stockholm', 'Längs ekvatorn'],
     'Den viktigaste går genom London.', 'いちばん{大切|たいせつ}な{子午線|しごせん}はロンドンを{通|とお}っています。'),
  ch('q2', 'usage', 'Vad betyder det att ekvidistansen är tjugo meter?', ['Det är tjugo meters höjdskillnad mellan två höjdkurvor', 'Turen är tjugo kilometer lång', 'Toppen är tjugo meter hög', 'Kartan visar tjugo sjöar'],
     'Ekvidistansen är tjugo meter, så mellan två linjer går marken tjugo meter upp eller ner.', '{等高線間隔|とうこうせんかんかく}が20メートルということは、{等高線|とうこうせん}と{等高線|とうこうせん}の{間|あいだ}で{高|たか}さが20メートル{変|か}わるということです。'),
  ch('q3', 'detail', 'Vad betyder det när höjdkurvorna ligger tätt?', ['Att det blir en brant stigning', 'Att det finns en sjö', 'Att marken är platt', 'Att det finns en väg'],
     '– Där linjerna ligger tätt blir det en brant stigning, säger Hiroshi.', '{等高線|とうこうせん}の{間隔|かんかく}がせまいところは、{急|きゅう}な{上|のぼ}り{坂|ざか}になります。'),
  tf('q4', 'detail', 'I Sverige kommer det oftast östliga vindar.', False,
     'I Sverige kommer det oftast västliga vindar från havet.', 'スウェーデンでは、{海|うみ}から{吹|ふ}く{西風|にしかぜ}がいちばん{多|おお}いです。'),
  tf('q5', 'inference', 'Turen börjar på en låg plats.', True,
     'Den börjar lågt vid sjön, går upp mot toppen och ner igen.', 'ハイキングは{湖|みずうみ}のそばの{低|ひく}いところから{始|はじ}まります。'),
 ])
conv = ('Ni pratar om kartor, jordglober och att planera en vandring.',
 ['Hade du en jordglob när du var barn?', 'Vilken plats på jorden skulle du vilja hitta och resa till?', 'Tittar du på höjdprofilen innan du cyklar eller vandrar?', 'Tycker du om branta stigningar eller platta vägar?'])
v2(66, 'jordgloben-och-kartans-hojder', 'Jordgloben och kartans höjder', '{地球儀|ちきゅうぎ}と{地図|ちず}の{高|たか}さ',
   'Lär dig visa var platser ligger på en jordglob och läsa höjder på en karta när du planerar en vandring.',
   '{地球儀|ちきゅうぎ}で{場所|ばしょ}の{位置|いち}を{示|しめ}し、ハイキングの{計画|けいかく}を{立|た}てるときに{地図|ちず}から{高|たか}さを{読|よ}み{取|と}れるようになります。',
   'B2', reading, conv, tags=['fritid', 'kartor', 'friluftsliv'])
