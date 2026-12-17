import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.krypgrund.1', explanation={
 'sv': 'Namnet kommer av att utrymmet är så lågt att man måste krypa där. I en krypgrund finns ofta rör och ledningar, och luften måste bytas, annars kan det bli fukt och skador på huset. Skillnaden mot en källare är att man inte kan stå eller bo i en krypgrund, och mot en platta att det finns luft under golvet.',
 'ja': '{名前|なまえ}は、{空間|くうかん}が{低|ひく}くて{這|は}わなければ{入|はい}れないことから{来|き}ています。{床下|ゆかした}には{管|くだ}や{配線|はいせん}があることが{多|おお}く、{換気|かんき}しないと{湿気|しっけ}がたまって{家|いえ}が{傷|いた}むことがあります。「källare（{地下室|ちかしつ}）」とは{違|ちが}い、{立|た}ったり{住|す}んだりはできません。また「platta（スラブ）」とは{違|ちが}い、{床|ゆか}の{下|した}に{空気|くうき}があります。'})
fix('s.fundament.1', defSv='Ett tungt block av betong eller sten som något stort står fast på, till exempel en pelare eller ett torn.',
 defJa='コンクリートや{石|いし}でできた{重|おも}いかたまりで、{柱|はしら}や{塔|とう}など{大|おお}きなものをしっかり{支|ささ}える。',
 examples=[{'sv': 'Varje pelare under bron står på ett stort fundament av betong.', 'ja': '{橋|はし}の{下|した}の{柱|はしら}はどれも、コンクリートの{大|おお}きな{土台|どだい}の{上|うえ}に{立|た}っています。'},
  {'sv': 'Flaggstången hade lossnat från sitt fundament efter stormen.', 'ja': '{嵐|あらし}の{後|あと}、{旗竿|はたざお}が{土台|どだい}から{外|はず}れていました。'}],
 explanation={
 'sv': 'Man gjuter ett fundament när en enda tung sak ska stå stadigt, till exempel en gatlampa, en flaggstång, en bro eller en stor maskin. Grunden är däremot hela den del som ett hus står på. I vardagen säger man alltså grund om hus och fundament om stolpar och maskiner. Ordet kan också användas bildligt: demokratins fundament.',
 'ja': '{街灯|がいとう}、{旗竿|はたざお}、{橋|はし}、{大|おお}きな{機械|きかい}など、ひとつの{重|おも}いものをしっかり{立|た}たせたいときに「fundament」を{打|う}ちます。{一方|いっぽう}「grund」は、{家|いえ}{全体|ぜんたい}がその{上|うえ}に{建|た}つ{部分|ぶぶん}です。つまり、ふつう{家|いえ}には「grund」を、{柱|はしら}や{機械|きかい}には「fundament」を{使|つか}います。「demokratins fundament（{民主主義|みんしゅしゅぎ}の{基盤|きばん}）」のように{比喩的|ひゆてき}にも{使|つか}います。'})
fix('s.schakta.1', explanation={
 'sv': 'Schakta är ett fackord från byggen. I vardagen säger man oftare gräva, men på en byggarbetsplats schaktar man med grävmaskin innan man gjuter grunden. Ordet används också när kommunen gräver upp en gata för att lägga nya rör eller kablar.',
 'ja': '「schakta」は{建設|けんせつ}{現場|げんば}の{専門語|せんもんご}です。ふだんは「gräva（{掘|ほ}る）」と{言|い}いますが、{現場|げんば}では{基礎|きそ}を{打|う}つ{前|まえ}にショベルカーで「schakta」します。{市|し}が{新|あたら}しい{管|くだ}やケーブルを{埋|う}めるために{道路|どうろ}を{掘|ほ}り{返|かえ}すときにも{使|つか}います。'})
fix('s.dränering.1', explanation={
 'sv': 'Dräneringen ligger under jord, så man ser den inte. Den består av ett rör med små hål som ligger i grus, och vattnet rinner bort till en brunn. På det sättet håller dräneringen grunden torr. Man talar också om dränering av en åker, när vattnet ska bort från marken.',
 'ja': '{排水|はいすい}{設備|せつび}は{地下|ちか}にあるので、{目|め}には{見|み}えません。{砂利|じゃり}の{中|なか}に{小|ちい}さな{穴|あな}のあいた{管|くだ}があり、{水|みず}は{升|ます}へ{流|なが}れていきます。こうして{基礎|きそ}を{乾|かわ}いた{状態|じょうたい}に{保|たも}ちます。{畑|はたけ}から{水|みず}を{抜|ぬ}くときにも「dränering」と{言|い}います。'})
fix('s.lera.1', defSv='En sorts jord med mycket små korn, som blir mjuk när den är blöt och hård när den är torr.',
 defJa='ぬれるとやわらかくなり、{乾|かわ}くと{固|かた}くなる、とても{粒|つぶ}の{細|こま}かい{土|つち}。')
reading = ('Det som huset står på', [
 'Alla hus står på en grund, den del av huset som ligger längst ner, i eller på marken. Grunden ska bära huset och skydda det mot vatten och kyla. Vilken sorts grund man väljer beror mycket på marken.',
 'I Sverige är det vanligt att man bygger nya hus på en platta, alltså en platt skiva av betong direkt på marken. Många äldre villor har i stället krypgrund. Då finns det ett lågt, tomt utrymme mellan marken och golvet. Ett hus kan också ha källare, där man kan stå och förvara saker. Den nedersta delen av väggen, där man ser grunden ovanför marken, kallas sockel.',
 'När ett nytt hus ska byggas börjar man med att schakta bort jorden med en grävmaskin. Sedan bygger man en form av trä, lägger i järn och gjuter betongen. Runt grunden lägger man dränering, rör och grus som leder bort vattnet, så att grunden håller sig torr.',
 'Marken är inte överallt likadan. Om huset står på lera kan det sjunka lite med åren, eftersom leran pressas ihop. Då kan sockeln spricka. På andra ställen ligger berggrunden nära ytan, och då kan huset stå direkt på det hårda berget. Ligger berget djupt kan man slå ner långa stolpar av betong genom leran, ända ner till berget.',
 'Grund använder man om hus. När en enda tung sak, till exempel en pelare under en bro eller en flaggstång, ska stå stadigt, gjuter man i stället ett fundament.'],
 [ch('q1', 'detail', 'Vad är en platta?', ['En platt skiva av betong direkt på marken', 'Ett lågt utrymme under golvet', 'Den nedersta delen av väggen', 'Rör och grus runt grunden'],
     'I Sverige är det vanligt att man bygger nya hus på en platta, alltså en platt skiva av betong direkt på marken.', '「platta」は{地面|じめん}の{上|うえ}にじかに{置|お}かれた、コンクリートの{平|たい}らな{板|いた}です。'),
  tf('q2', 'detail', 'Man kan bo i en krypgrund.', False,
     'Då finns det ett lågt, tomt utrymme mellan marken och golvet.', '{床下|ゆかした}{空間|くうかん}は{低|ひく}くて{空|から}の{空間|くうかん}なので、{住|す}むことはできません。'),
  ch('q3', 'usage', 'Vad gör dräneringen?', ['Leder bort vattnet från grunden', 'Bär hela huset', 'Gör betongen hård', 'Värmer upp källaren'],
     'Runt grunden lägger man dränering, rör och grus som leder bort vattnet, så att grunden håller sig torr.', '{排水|はいすい}{設備|せつび}は{水|みず}を{流|なが}して、{基礎|きそ}を{乾|かわ}いた{状態|じょうたい}に{保|たも}ちます。'),
  tf('q4', 'inference', 'Sockeln kan spricka på ett hus som står på lera.', True,
     'Då kan sockeln spricka.', '{粘土|ねんど}の{上|うえ}の{家|いえ}は{少|すこ}し{沈|しず}むことがあり、{基礎|きそ}にひびが{入|はい}ることがあります。'),
  ch('q5', 'inference', 'Vad gjuter man om en flaggstång ska stå stadigt?', ['Ett fundament', 'En krypgrund', 'En sockel', 'En dränering'],
     'När en enda tung sak, till exempel en pelare under en bro eller en flaggstång, ska stå stadigt, gjuter man i stället ett fundament.', '{一|ひと}つの{重|おも}いものを{支|ささ}えるときは「fundament（{土台|どだい}）」を{打|う}ちます。')])
conv = ('Ni pratar om hus och byggen.',
 ['Vilken sorts grund har huset där du bor, tror du?', 'Hur bygger man hus i Japan för att de ska klara jordbävningar?',
  'Har du sett ett hus byggas från början? Vad hände först?', 'Skulle du vilja bygga ett eget hus? Varför eller varför inte?'])
fo(260, 'husgrund-och-fundament', 'Grund och fundament', '{基礎|きそ}と{土台|どだい}',
   'Lär dig beskriva olika sorters husgrunder, hur man bygger en grund och varför marken under huset spelar roll.',
   'いろいろな{家|いえ}の{基礎|きそ}の{種類|しゅるい}、{基礎|きそ}の{作|つく}り{方|かた}、そして{家|いえ}の{下|した}の{地面|じめん}がなぜ{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'bygg'])
