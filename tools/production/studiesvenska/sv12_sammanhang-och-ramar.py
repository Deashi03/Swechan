import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import set_sense
TAGS[:]=['studiesvenska','sammanhang']
# Betydelser som lärs ut först här eller som flyttas fram till Studiesvenska (kvalitetskontraktet K5–K7)
set_sense('s.kontext.1', ja='{文脈|ぶんみゃく}、{背景|はいけい}', level='B2', synonyms=[{'senseId':'s.sammanhang.2','relation':'near'}])
set_sense('s.sammanhang.1',
  examples=[{'sv':'Jag förstår inte sammanhanget mellan de två texterna.','ja':'{二|ふた}つの{文章|ぶんしょう}のつながりがわかりません。'},
            {'sv':'Läraren förklarade sammanhanget mellan orsak och följd.','ja':'{先生|せんせい}は{原因|げんいん}と{結果|けっか}のつながりを{説明|せつめい}しました。'}],
  explanation={'sv':'Sammanhanget är hur olika saker hänger ihop, så att man ser helheten. När man förstår sammanhanget vet man varför saker är som de är.',
               'ja':'「sammanhang」は、いろいろなことがどうつながっているかということで、それによって{全体|ぜんたい}が{見|み}えます。つながりがわかると、なぜ{物事|ものごと}がそうなっているのかがわかります。'})
set_sense('s.ram.3', defSv='Det som visar hur mycket man får eller kan göra, ofta i plural: ramar.', defJa='{何|なに}をどれだけしてよいか、できるかを{示|しめ}すもの。よく{複数形|ふくすうけい}で{使|つか}う。',
  examples=[{'sv':'Vi har inte mycket pengar, så vi måste hålla oss inom ramarna.','ja':'あまりお{金|かね}がないので、{枠内|わくない}に{収|おさ}めなければなりません。'},
            {'sv':'Inom ramen för kursen ska alla skriva en kort text.','ja':'この{授業|じゅぎょう}の{一環|いっかん}として、{全員|ぜんいん}が{短|みじか}い{文章|ぶんしょう}を{書|か}きます。'}],
  explanation={'sv':'Ramarna för något är det som bestämmer hur mycket man får göra: hur lång tid, hur mycket pengar eller vilka regler som gäller. Inom ramarna är man fri att välja. Ramarna är alltså hela det område som man får röra sig i.',
               'ja':'「ramar」は、{時間|じかん}やお{金|かね}、{規則|きそく}など、どれだけのことをしてよいかを{決|き}めるものです。その{枠|わく}の{中|なか}なら、{自由|じゆう}に{選|えら}べます。つまり「ramar」は、{動|うご}いてよい{範囲|はんい}{全体|ぜんたい}を{表|あらわ}します。'})
set_sense('s.dimension.2', collocations=['en ny dimension','en social dimension','flera dimensioner'],
  examples=[{'sv':'Frågan har en dimension som vi inte har tänkt på.','ja':'その{問題|もんだい}には、{私|わたし}たちが{考|かんが}えていなかった{側面|そくめん}があります。'},
            {'sv':'Hennes forskning gav frågan en ny dimension.','ja':'{彼女|かのじょ}の{研究|けんきゅう}は、その{問題|もんだい}に{新|あたら}しい{側面|そくめん}を{加|くわ}えました。'}],
  explanation={'sv':'En dimension är en sida av en fråga som man kan tänka på, till exempel frågan om vad som är rätt och fel, eller frågan om vad det kostar. När någon ger en fråga en ny dimension ser man den på ett nytt och djupare sätt. Ordet är vanligt i texter på universitetet och liknar aspekt, men dimension låter större och viktigare.',
               'ja':'「dimension」は、{何|なに}が{正|ただ}しく{何|なに}が{間違|まちが}っているか、いくらかかるか、といった{問|と}いのように、{問題|もんだい}の{考|かんが}えるべき{一|ひと}つの{面|めん}です。{誰|だれ}かが{問題|もんだい}に{新|あたら}しい「dimension」を{加|くわ}えると、それを{新|あたら}しく、より{深|ふか}く{見|み}ることができます。{大学|だいがく}の{文章|ぶんしょう}でよく{使|つか}われ、「aspekt（{側面|そくめん}）」に{似|に}ていますが、「dimension」のほうが{大|おお}きく{重要|じゅうよう}な{感|かん}じがします。'})
set_sense('s.roll.1', explanation={'sv':'Ens roll är den uppgift man har i en grupp, till exempel den som skriver eller den som håller tiden. Man säger att något spelar en viktig roll när det betyder mycket.',
  'ja':'「roll」は、グループの{中|なか}で{持|も}つ{役目|やくめ}です。たとえば{書|か}く{係|かかり}や{時間|じかん}を{見|み}る{係|かかり}などです。{何|なに}かが{大|おお}きな{意味|いみ}を{持|も}つとき、「spelar en viktig roll（{重要|じゅうよう}な{役割|やくわり}を{果|は}たす）」と{言|い}います。'})
# roll.2 visas i introduktionen: definitionen skrivs om med ord som eleven känner
set_sense('s.roll.2', defSv='Den person som någon spelar i en film eller på teater.')
set_sense('s.position.2', explanation={
  'sv':'Ens position är den plats man har i en grupp, ett företag eller samhället, till exempel en hög position som chef. Med en stark position har man mycket att säga till om.',
  'ja':'「position」は、グループや{会社|かいしゃ}、{社会|しゃかい}の{中|なか}で{人|ひと}が{占|し}める{位置|いち}です。たとえば{上司|じょうし}のような{高|たか}い{地位|ちい}があります。{強|つよ}い{立場|たちば}にいると、{大|おお}きな{発言力|はつげんりょく}があります。'})
set_sense('s.utrymme.2', collocations=['ge utrymme för','det finns utrymme för','stort utrymme'],
  examples=[{'sv':'Det finns inget utrymme för fel i det här jobbet.','ja':'この{仕事|しごと}には{間違|まちが}いの{余地|よち}がありません。'},
            {'sv':'Läraren ger eleverna stort utrymme att välja ämne.','ja':'{先生|せんせい}は{生徒|せいと}たちに、テーマを{選|えら}ぶ{大|おお}きな{自由|じゆう}を{与|あた}えています。'}],
  explanation={'sv':'Utrymme i den här betydelsen är inte en plats utan en möjlighet: om det finns utrymme för egna idéer får man tänka och välja själv. Man säger att något ger utrymme för något, eller att det inte finns utrymme för fel. Frihet är ett större ord, men utrymme säger hur mycket frihet man har i en viss situation.',
               'ja':'この{意味|いみ}の「utrymme」は{場所|ばしょ}ではなく、{可能性|かのうせい}のことです：{自分|じぶん}のアイデアの「utrymme」があれば、{自分|じぶん}で{考|かんが}えたり{選|えら}んだりできます。「ge utrymme för 〜（〜の{余地|よち}を{与|あた}える）」や「det finns inget utrymme för fel（{間違|まちが}いの{余地|よち}はない）」のように{言|い}います。「frihet（{自由|じゆう}）」はもっと{大|おお}きな{言葉|ことば}ですが、「utrymme」はある{場面|ばめん}でどれだけの{自由|じゆう}があるかを{表|あらわ}します。'})
set_sense('s.betrakta.2', collocations=['betrakta någon som','betraktas som'],
  examples=[{'sv':'Hon betraktar honom som en vän.','ja':'{彼女|かのじょ}は{彼|かれ}を{友達|ともだち}だと{思|おも}っています。'},
            {'sv':'Boken betraktas som mycket viktig.','ja':'その{本|ほん}はとても{重要|じゅうよう}だとみなされています。'}],
  explanation={'sv':'Att betrakta någon eller något som något betyder att man tycker att det är så: Många betraktar lagom som typiskt svenskt. Ordet är formellt och följs nästan alltid av som. Passiv form är vanlig: Boken betraktas som viktig. I vardagen säger man oftare tycka: Jag tycker att boken är viktig.',
               'ja':'「betrakta 〜 som 〜」は、あるものを〜だと{考|かんが}える、みなすという{意味|いみ}です：「{多|おお}くの{人|ひと}は lagom を{典型的|てんけいてき}にスウェーデン{的|てき}なものとみなしている」。{改|あらた}まった{言葉|ことば}で、ほとんどいつも「som」が{続|つづ}きます。{受|う}け{身|み}の{形|かたち}もよく{使|つか}います：「Boken betraktas som viktig（その{本|ほん}は{重要|じゅうよう}だとみなされている）」。ふだんの{会話|かいわ}では「tycka」をよく{使|つか}います：「Jag tycker att boken är viktig（その{本|ほん}は{大切|たいせつ}だと{思|おも}う）」。'})
from vocfix import fix
# Strikt ordförråd: modulens ord och deras andra betydelser skrivs om med grundord
fix('s.kontext.1', defSv='Det sammanhang som något finns i, till exempel de ord som står runt ett ord, eller den plats där man hittade en gammal sak.',
  defJa='{物|もの}や{言葉|ことば}がある{状況|じょうきょう}や{関係|かんけい}。たとえば、ある{語|ご}のまわりの{言葉|ことば}や、{古|ふる}いものが{見|み}つかった{場所|ばしょ}。',
  ex={1:('Ordet är svårt att förstå utan sin kontext.','その{言葉|ことば}は{文脈|ぶんみゃく}がなければ{理解|りかい}しにくいです。')},
  expl=('Kontext betyder sammanhang. När man hittar en gammal sak i jorden är kontexten allt runt den: jorden, de andra sakerna och huset eller platsen där den låg. En kniv i ett hem betyder något annat än en kniv i en kyrka. Ordet används också om texter: ett ords betydelse beror på kontexten.',
        '「kontext」は「{文脈|ぶんみゃく}、{状況|じょうきょう}」という{意味|いみ}です。{土|つち}の{中|なか}から{古|ふる}いものが{見|み}つかったとき、まわりの{土|つち}、ほかのもの、それがあった{家|いえ}や{場所|ばしょ}など、そのまわりのすべてが「kontext」です。{家|いえ}の{中|なか}のナイフと{教会|きょうかい}の{中|なか}のナイフでは、{意味|いみ}が{違|ちが}います。{文章|ぶんしょう}についても{使|つか}い、{言葉|ことば}の{意味|いみ}は{文脈|ぶんみゃく}によって{変|か}わります。'))
fix('s.ram.2', defSv='En list av trä eller metall som sitter runt en bild, till exempel en målning.', defJa='{絵|え}などのまわりにつける、{木|き}や{金属|きんぞく}の{枠|わく}。')
fix('s.utrymme.1', defSv='Plats där man kan ha något, till exempel i en bil, i ett rum eller i en dator eller en mobil.',
  ex={2:('Det finns mycket utrymme i bilen.','{車|くるま}の{中|なか}には{十分|じゅうぶん}なスペースがあります。')})
fix('s.förekomma.1', ex={1:('Den här fågeln förekommer i hela landet.','この{鳥|とり}は{国中|くにじゅう}で{見|み}られます。')})
fix('s.förekomma.2', expl=('Förekomma betyder att något finns eller syns någonstans. I statistik säger man att ett värde förekommer tre gånger, alltså att det finns tre gånger bland siffrorna. Ordet är lite formellt; i vardagen säger man oftare att något finns eller kommer.',
  '「förekomma」は、{何|なに}かがある{場所|ばしょ}にある、または{見|み}られることです。{統計|とうけい}では「ある{値|あたい}が3{回|かい}förekommer」と{言|い}い、{数字|すうじ}の{中|なか}にその{値|あたい}が3つあるという{意味|いみ}です。{少|すこ}しかたい{言葉|ことば}で、ふだんは「finns」などとよく{言|い}います。'))
fix('s.dimension.1', defSv='Ett av de sätt som man kan mäta något på, till exempel hur långt, hur brett eller hur högt det är.',
  defJa='{長|なが}さ・{幅|はば}・{高|たか}さのように、{何|なに}かを{測|はか}ることのできる{方向|ほうこう}。')
fix('s.betrakta.1', ex={1:('Hon satt i parken och betraktade människorna.','{彼女|かのじょ}は{公園|こうえん}に{座|すわ}って、{人々|ひとびと}を{眺|なが}めていました。'),
  2:('Han stod länge och betraktade huset.','{彼|かれ}は{長|なが}い{間|あいだ}{立|た}ったまま、その{家|いえ}を{眺|なが}めていました。')})
fix('s.position.3', defSv='Ett bestämt sätt att ställa fötterna och hålla armarna när man dansar.',
  defJa='バレエなどのダンスで{決|き}められている、{足|あし}の{置|お}き{方|かた}と{腕|うで}の{形|かたち}。')
words=['s.sammanhang.1','s.kontext.1','s.ram.3','s.utrymme.2','s.förekomma.2','s.dimension.2','s.betrakta.2','s.funktion.1','s.position.2','s.roll.1']
reading=('Ett litet ord i ett stort sammanhang',
 ['Kenji och Sara ska skriva en lång text tillsammans om ordet lagom. Karin har gett dem tydliga ramar: texten får vara högst sex sidor lång, och de ska använda minst tre böcker eller artiklar. Inom de ramarna har de stort utrymme att välja själva.',
  'De börjar med att leta i tidningar och böcker. Ordet förekommer ofta, men det betyder inte alltid samma sak. – Vi måste läsa varje exempel i sin kontext, säger Sara. Det är sammanhanget som visar vad ordet betyder.',
  'Kenji ser också en annan dimension. Många betraktar lagom som något typiskt svenskt. Ordet har alltså en funktion i samhället: det säger något om hur man bör vara mot andra. Kenji läser också tal av politiker. Personer med en hög position i samhället säger ofta att Sverige är ett lagom land.',
  'Till sist bestämmer de vem som gör vad. Sara tar rollen att läsa och rätta hela texten. Kenji skriver en del om hur man säger samma sak på japanska.',
  '– Ni har hittat ett bra ämne, säger Karin när hon läser deras plan. Ett litet ord kan säga mycket om ett land.'],
 [ch('q1','detail','Vilka ramar har Karin gett Kenji och Sara?',['Högst sex sidor och minst tre böcker eller artiklar','Minst sex sidor och högst tre böcker eller artiklar','En vecka och två böcker','Inga ramar alls'],'Karin har gett dem tydliga ramar: texten får vara högst sex sidor lång, och de ska använda minst tre böcker eller artiklar.','カリンは、{最大|さいだい}6ページ、{最低|さいてい}3つの{資料|しりょう}という{枠|わく}を{決|き}めています。'),
  ch('q2','cause','Varför måste de läsa varje exempel i sin kontext?',['Ordet betyder inte alltid samma sak','Ordet är nytt i svenskan','Karin har sagt det','Det finns få exempel'],'Ordet förekommer ofta, men det betyder inte alltid samma sak.','その{言葉|ことば}はよく{出|で}てきますが、いつも{同|おな}じ{意味|いみ}とは{限|かぎ}らないからです。'),
  ch('q3','usage','Vad betyder det att många betraktar lagom som något typiskt svenskt?',['De tycker att ordet är typiskt svenskt','De tittar länge på ordet','De vet inte vad ordet betyder','De vill inte använda ordet'],'Betrakta som betyder här att man tycker att något är på ett visst sätt.','ここでの「betrakta 〜 som」は「〜とみなす」という{意味|いみ}です。'),
  tf('q4','detail','Sara ska skriva delen om japanska.',False,'Sara tar rollen att läsa och rätta hela texten. Kenji skriver en del om hur man säger samma sak på japanska.','{日本語|にほんご}の{部分|ぶぶん}を{書|か}くのはケンジです。サラは{全体|ぜんたい}を{読|よ}んで{直|なお}す{役割|やくわり}です。'),
  tf('q5','inference','Kenji och Sara får själva bestämma mycket om texten.',True,'Inom de ramarna har de stort utrymme att välja själva.','{決|き}められた{枠|わく}の{中|なか}で、{二人|ふたり}は{自由|じゆう}に{選|えら}ぶことができます。')])
conv=('Ni pratar om ord och deras sammanhang.',
 ['Finns det ett ord på japanska som man bara förstår i sitt sammanhang?','Vilken roll brukar du ta när du arbetar i en grupp?','Vill du ha tydliga ramar eller stort utrymme när du skriver en uppgift?','Vad betraktas som typiskt japanskt i Sverige?'])
module('sammanhang-och-ramar','SWC-KUL-07-02-05','{文脈|ぶんみゃく}と{枠組|わくぐ}み',
 'Du lär dig att tala om vilket sammanhang något finns i, vilka ramar som gäller och vilken roll eller funktion något har, så att du kan analysera ett ord, en text eller ett fenomen i en uppsats.',
 '{物事|ものごと}がどんな{文脈|ぶんみゃく}の{中|なか}にあるか、どんな{枠|わく}があるか、どんな{役割|やくわり}や{機能|きのう}を{持|も}つかを{表|あらわ}す{言葉|ことば}を{学|まな}びます。レポートで{言葉|ことば}や{文章|ぶんしょう}、{現象|げんしょう}を{分析|ぶんせき}できるようになります。',
 'B1',[prev('m.forandring-och-utveckling')],words,reading,conv,[],4867+12)
