import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dsl import *
from addsense import add_sense, set_label, set_sense
TAGS[:]=['universitet','argumentation']

# samtidigt.2 (text word) and hänsyn.2 are first taught here: full cards.
set_sense('s.samtidigt.2',
  examples=[{'sv':'Det är dyrt att bo i stan. Samtidigt är det nära till allt.','ja':'{街|まち}に{住|す}むのは{高|たか}くつきます。その{一方|いっぽう}で、どこにでも{近|ちか}いです。'},
            {'sv':'Han vill gärna åka, men samtidigt är han lite rädd.','ja':'{彼|かれ}はぜひ{行|い}きたいのですが、{同時|どうじ}に{少|すこ}し{怖|こわ}くも{思|おも}っています。'}],
  explanation={'sv':'Här säger samtidigt inget om tid. Ordet visar att det finns en annan sida av samma sak: Boken är lång. Samtidigt är den lätt att läsa. Till skillnad från men säger samtidigt att båda sakerna är sanna på en gång, och ingen av dem tar bort den andra.',
               'ja':'ここでの「samtidigt」は{時間|じかん}の{意味|いみ}ではありません。{同|おな}じことの{別|べつ}の{面|めん}を{示|しめ}します：「Boken är lång. Samtidigt är den lätt att läsa（その{本|ほん}は{長|なが}い。その{一方|いっぽう}で、{読|よ}みやすい）」。「men（しかし）」と{違|ちが}って、「samtidigt」は{両方|りょうほう}が{同時|どうじ}に{正|ただ}しく、どちらももう{一方|いっぽう}を{打|う}ち{消|け}さないことを{表|あらわ}します。'},
  collocations=['men samtidigt','samtidigt är det …'],
  usageNote={'sv':'Står ofta först i en ny mening eller efter men: … men samtidigt är det viktigt att …','ja':'よく{新|あたら}しい{文|ぶん}の{最初|さいしょ}や「men」の{後|あと}に{置|お}かれます：「… men samtidigt är det viktigt att …」。'})
set_sense('s.hänsyn.2',
  examples=[{'sv':'Vi måste ta hänsyn till vädret när vi planerar resan.','ja':'{旅行|りょこう}の{計画|けいかく}を{立|た}てるときは、{天気|てんき}を{考慮|こうりょ}しなければなりません。'},
            {'sv':'Planen tar ingen hänsyn till hur gamla personerna är.','ja':'その{計画|けいかく}は、{人々|ひとびと}の{年齢|ねんれい}をまったく{考慮|こうりょ}していません。'}],
  explanation={'sv':'Den som tar hänsyn till något tänker på det och låter det påverka det man bestämmer eller säger. Man tar hänsyn till vädret, till vad saker kostar eller till att alla inte behöver samma saker. Här betyder hänsyn inte att vara snäll mot andra, som i visa hänsyn.',
               'ja':'あることを「ta hänsyn till」する{人|ひと}は、それについて{考|かんが}え、{決|き}めることや{言|い}うことに{反映|はんえい}させます。{天気|てんき}や{物|もの}の{値段|ねだん}、みんなが{同|おな}じものを{必要|ひつよう}としているわけではないことなどを{考慮|こうりょ}します。ここでの「hänsyn」は、「visa hänsyn（{思|おも}いやりを{示|しめ}す）」のように{他人|たにん}に{親切|しんせつ}にすることではありません。'},
  collocations=['ta hänsyn till något','med hänsyn till','utan hänsyn till'])

# Strict vocabulary: other senses of the headwords in core words only.
set_sense('s.visserligen.1',usageNote={'sv':'Visserligen liknar hålla med: med båda säger man att något stämmer. Efter visserligen kommer ofta ett men.',
  'ja':'「visserligen」は「hålla med（{同意|どうい}する）」に{似|に}ていて、どちらも{何|なに}かが{正|ただ}しいと{言|い}います。「visserligen」のあとには、よく「men（でも）」が{来|き}ます。'},
  synonyms=[{'senseId':'s.medge.1','relation':'near'}])
set_sense('s.hänsyn.1',examples=[{'sv':'Visa hänsyn mot dina grannar.','ja':'ご{近所|きんじょ}に{配慮|はいりょ}してください。'},
  {'sv':'Av hänsyn till grannarna spelar vi inte musik på natten.','ja':'ご{近所|きんじょ}に{配慮|はいりょ}して、{夜|よる}は{音楽|おんがく}をかけません。'}])
set_sense('s.nyansera.1',examples=[{'sv':'Kan du nyansera det du påstår lite?','ja':'あなたの{主張|しゅちょう}をもう{少|すこ}し{細|こま}かく{区別|くべつ}して{言|い}えますか。'},
  {'sv':'Artikeln nyanserar bilden av problemet.','ja':'その{記事|きじ}は、その{問題|もんだい}をより{多面的|ためんてき}に{描|えが}いています。'}],
  explanation={'sv':'Att nyansera är att visa skillnader och små saker i stället för att säga att allt är bra eller dåligt. Man nyanserar en bild, en uppfattning eller en diskussion. Adjektivet nyanserad betyder att något har flera sidor: Hon gav en nyanserad bild av problemet.',
    'ja':'「nyansera」は、すべてがよい、または{悪|わる}いと{言|い}う{代|か}わりに、{違|ちが}いや{細|こま}かい{点|てん}を{示|しめ}すことです。{見方|みかた}、{考|かんが}え、{議論|ぎろん}などを「nyansera」します。{形容詞|けいようし}の「nyanserad」は、いくつもの{面|めん}を{持|も}つという{意味|いみ}です：「Hon gav en nyanserad bild av problemet.（{彼女|かのじょ}はその{問題|もんだい}を{多面的|ためんてき}に{説明|せつめい}した）」。'})

E=[
x('emellertid','adverb','B2',
  s('しかしながら、ところが','Används för att säga att det som kommer nu går emot det man just har sagt.','{今|いま}{言|い}ったことと{反対|はんたい}の{内容|ないよう}が{続|つづ}くことを{示|しめ}す。',
    'Planen var bra. Den blev emellertid för dyr.','{計画|けいかく}はよいものでした。しかしながら、{高|たか}くつきすぎました。',
    ex2=('Emellertid finns det också andra förklaringar.','しかしながら、ほかの{説明|せつめい}もあります。'),
    reg='formal',coll=['det är emellertid …','emellertid finns det …'],
    expl=('Emellertid betyder ungefär men. Ordet står dock inte först i meningen som men, utan oftast efter verbet: Texten är kort. Den är emellertid svår. Det låter mycket formellt och används nästan bara i skriven text. Dock betyder samma sak och är lite vanligare.',
          '「emellertid」は「men（しかし）」とだいたい{同|おな}じ{意味|いみ}です。ただし「men」のように{文|ぶん}の{最初|さいしょ}に{来|く}るのではなく、たいてい{動詞|どうし}の{後|あと}に{置|お}かれます：「Texten är kort. Den är emellertid svår（{文章|ぶんしょう}は{短|みじか}い。しかしながら{難|むずか}しい）」。とてもかたい{言葉|ことば}で、ほとんど{書|か}き{言葉|ことば}でしか{使|つか}いません。「dock」も{同|おな}じ{意味|いみ}で、こちらのほうが{少|すこ}しよく{使|つか}われます。')),
  inv='SO'),
x('dock','adverb','B1',
  s('しかし、ただし','Visar att något går emot det man just har sagt, ungefär som men.','{今|いま}{言|い}ったことと{反対|はんたい}のことを{示|しめ}す。「men」に{近|ちか}い。',
    'Det var dock inte så lätt.','しかし、それはそれほど{簡単|かんたん}ではありませんでした。',
    ex2=('Artikeln är intressant. Den är dock ganska kort.','その{記事|きじ}は{興味深|きょうみぶか}いです。ただし、かなり{短|みじか}いです。'),
    coll=['det är dock …','… är dock inte …'],
    expl=('Dock betyder att det som kommer nu går emot det man just har sagt: Det regnade. Vi gick dock ut. Ordet står inte först i meningen som men, utan oftast efter verbet. Dock är lite formellt och vanligt i skriven text.',
          '「dock」は、{今|いま}{言|い}ったことと{反対|はんたい}のことが{続|つづ}くことを{示|しめ}します：「Det regnade. Vi gick dock ut（{雨|あめ}が{降|ふ}っていた。しかし{私|わたし}たちは{出|で}かけた）」。「men」のように{文|ぶん}の{最初|さいしょ}ではなく、たいてい{動詞|どうし}の{後|あと}に{置|お}かれます。{少|すこ}しかたい{言葉|ことば}で、{書|か}き{言葉|ことば}によく{出|で}てきます。'),
    note=('Emellertid betyder samma sak men är ännu mer formellt.','「emellertid」も{同|おな}じ{意味|いみ}ですが、さらにかたい{言葉|ことば}です。')),
  inv=('SO',1)),
v('förhålla sig','4 förhåller_sig förhöll_sig förhållit_sig förhåll_dig','B2',
  s('（〜に{対|たい}して）{態度|たいど}をとる、{向|む}き{合|あ}う','Ha ett visst sätt att se på något och visa det i hur man tänker eller gör.','あることに{対|たい}してある{態度|たいど}を{持|も}ち、それを{考|かんが}え{方|かた}や{行動|こうどう}に{表|あらわ}す。',
    'Man måste förhålla sig kritisk till det man läser på nätet.','ネットで{読|よ}むことには{批判的|ひはんてき}に{向|む}き{合|あ}わなければなりません。',
    frame='Hon|till texten',coll=['förhålla sig till något','förhålla sig kritisk till något','förhålla sig öppen'],
    ex2=('Hur förhåller du dig till de nya reglerna?','{新|あたら}しい{規則|きそく}について、あなたはどう{考|かんが}えていますか。'),
    expl=('Hur man förhåller sig till något är hur man ser på det och hur man tar emot det: om man tror på det, frågar sig om det stämmer eller bara låter det vara. När man studerar säger man ofta att man ska förhålla sig kritisk till sina källor. Man kan också förhålla sig till en regel, alltså ta den med i det man gör.',
          'あることに「förhålla sig」するとは、それをどう{見|み}て、どう{受|う}け{止|と}めるかということです。{信|しん}じるのか、{疑問|ぎもん}を{持|も}つのか、そのままにしておくのか、などです。{勉強|べんきょう}では「{情報源|じょうほうげん}に{批判的|ひはんてき}に{向|む}き{合|あ}うべきだ」とよく{言|い}います。{規則|きそく}を{考|かんが}えに{入|い}れて{行動|こうどう}することにも{使|つか}えます。'),
    order=1),
  s('（ある{態度|たいど}を）{保|たも}つ','Vara eller hålla sig på ett visst sätt, till exempel lugn.','{落|お}ち{着|つ}いているなど、ある{状態|じょうたい}を{保|たも}つ。',
    'Försök att förhålla dig lugn.','{落|お}ち{着|つ}いているようにしてください。',lab='vara på ett visst sätt',lv='C1',order=2),
  inv='SO'),
]
order=['s.kritisk.1','förhålla sig','s.ifrågasätta.1','s.visserligen.1','s.delvis.1','s.samtidigt.2','s.hänsyn.2','s.nyansera.1','dock','emellertid']
passive=set()
words=[(k if k.startswith('s.') else 's.'+k.replace(' ','-')+'.1')+('*' if k in passive else '') for k in order]
reading=('Papper eller dator?',[
 'I dag diskuterar gruppen en artikel. Författaren hävdar att studenter lär sig mer när de läser på papper än när de läser på en dator. Ali håller med direkt. – Jag minns alltid mer när jag läser en vanlig bok, säger han.',
 'Karin vill att gruppen ska förhålla sig kritisk till artikeln. – Tro inte på allt som står i en text, säger hon. Ifrågasätt det! Vem har gjort försöket, och hur?',
 'Sara läser noga och hittar ett problem. Försöket gjordes med bara trettio studenter. – Artikeln är visserligen intressant, säger hon. Men trettio personer är inte många.',
 'Kenji tycker att Ali delvis har rätt. – Jag läser också bättre på papper, säger han. Samtidigt använder jag datorn när jag söker efter ord. Det är svårt att säga att det ena alltid är bättre. – Bra, säger Karin. Nu nyanserar du bilden. Man måste också ta hänsyn till vad man läser och varför.',
 'Till sist skriver gruppen några meningar tillsammans: ”Det finns visst stöd för att papper hjälper oss att minnas. Försöken är dock ofta små. Det är emellertid inte säkert att samma sak gäller alla sorters texter.”'],
 [ch('q1','detail','Vad hävdar författaren av artikeln?',['Att studenter lär sig mer när de läser på papper','Att datorer är bättre än böcker','Att studenter läser för lite','Att man inte ska läsa på kvällen'],'Författaren hävdar att studenter lär sig mer när de läser på papper än när de läser på en dator.','{紙|かみ}で{読|よ}むほうがパソコンで{読|よ}むより{多|おお}くを{学|まな}べると{主張|しゅちょう}しています。'),
  ch('q2','usage','Vad vill Karin att gruppen ska göra?',['Fråga sig om det som står i artikeln stämmer','Läsa artikeln en gång till hemma','Skriva en egen artikel','Hålla med författaren'],'Tro inte på allt som står i en text, säger hon. Ifrågasätt det!','{書|か}いてあることが{本当|ほんとう}か、{疑問|ぎもん}を{持|も}つように{言|い}っています。'),
  ch('q3','cause','Varför tycker Sara att försöket har ett problem?',['Det gjordes med bara trettio studenter','Det är för gammalt','Det gällde inte studenter','Ingen vet vem som har gjort det'],'Försöket gjordes med bara trettio studenter.','{実験|じっけん}の{対象|たいしょう}が30{人|にん}の{学生|がくせい}だけだからです。'),
  tf('q4','inference','Kenji tycker att papper alltid är bättre än dator.',False,'Det är svårt att säga att det ena alltid är bättre.','ケンジは、どちらかがいつもよいとは{言|い}えないと{考|かんが}えています。'),
  tf('q5','detail','Gruppen skriver att försöken ofta är små.',True,'Försöken är dock ofta små.','グループは、{実験|じっけん}が{小規模|しょうきぼ}なことが{多|おお}いと{書|か}いています。')])
conv=('Ni diskuterar hur man läser en text kritiskt.',
 ['Läser du hellre på papper eller på en dator? Varför?','Vad frågar du dig när du läser en ny artikel?','Ge ett exempel på något som är delvis sant.','Varför är det bra att nyansera i en diskussion?'])
module('ifragasatta-och-nyansera','SWC-KUL-07-03-03','{疑問|ぎもん}を{持|も}つ・{多面的|ためんてき}に{見|み}る',
 'Hur man läser och diskuterar kritiskt: att ställa frågor till en text, att visa att något bara stämmer till en del och att väga två sidor mot varandra med ord som markerar en motsats.',
 '{批判的|ひはんてき}に{読|よ}んだり{議論|ぎろん}したりする{方法|ほうほう}を{学|まな}びます。{文章|ぶんしょう}に{疑問|ぎもん}を{投|な}げかけること、あることが{一部|いちぶ}だけ{正|ただ}しいと{示|しめ}すこと、そして{対比|たいひ}を{表|あらわ}す{言葉|ことば}で{二|ふた}つの{面|めん}を{比|くら}べることがわかります。',
 'B2',[prev('m.belagg-och-kallor')],words,reading,conv,E,4867+17)
