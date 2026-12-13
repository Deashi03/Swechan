import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from km import *
from smh import textwords
TAGS[:] = ['grammatik', 'samtal']

set_sense('s.gång-på-gång.1', examples=[{'sv': 'Han kommer för sent gång på gång.', 'ja': '{彼|かれ}は{何度|なんど}も{何度|なんど}も{遅刻|ちこく}します。'},
                                        {'sv': 'Jag har sagt det gång på gång.', 'ja': 'そのことは{何度|なんど}も{言|い}いました。'}])
set_sense('s.regelbundet.1', explanation={'sv': 'Regelbundet betyder att man gör något på samma sätt och med samma tid emellan, till exempel varje morgon. Många mediciner fungerar bäst om man tar dem regelbundet. Ofta säger bara att något händer många gånger, men regelbundet att tiden emellan är densamma.', 'ja': '「regelbundet」は、たとえば{毎朝|まいあさ}のように、{同|おな}じやり{方|かた}で{同|おな}じ{間隔|かんかく}をおいて{何|なに}かをすることを{表|あらわ}します。{多|おお}くの{薬|くすり}は{規則正|きそくただ}しく{飲|の}むといちばんよく{効|き}きます。「ofta」は{回数|かいすう}が{多|おお}いことだけを{言|い}いますが、「regelbundet」は{間隔|かんかく}が{同|おな}じであることを{表|あらわ}します。'}, examples=[{'sv': 'Ta medicinen regelbundet.', 'ja': '{薬|くすり}は{規則正|きそくただ}しく{飲|の}んでください。'},
                                       {'sv': 'Hon tränar regelbundet, tre gånger i veckan.', 'ja': '{彼女|かのじょ}は{週|しゅう}3{回|かい}、{定期的|ていきてき}に{運動|うんどう}しています。'}])
set_sense('s.dagligen.1', examples=[{'sv': 'Tåget går dagligen.', 'ja': 'その{電車|でんしゃ}は{毎日|まいにち}{運行|うんこう}しています。'},
                                    {'sv': 'Butiken är öppen dagligen.', 'ja': 'その{店|みせ}は{毎日|まいにち}{開|あ}いています。'}])
set_sense('s.en-gång-om-dagen.1', examples=[{'sv': 'Ta en tablett en gång om dagen.', 'ja': '1{日|にち}1{回|かい}、1{錠|じょう}{飲|の}んでください。'},
                                            {'sv': 'Jag går ut med hunden en gång om dagen.', 'ja': '1{日|にち}1{回|かい}、{犬|いぬ}を{散歩|さんぽ}に{連|つ}れていきます。'}],
          explanation={'sv': 'En gång om dagen säger exakt hur ofta: varje dag, en gång. På samma sätt säger man två gånger i veckan eller en gång i månaden. Om dagen och per dag betyder samma sak.',
                       'ja': '「en gång om dagen」は、{毎日|まいにち}{一回|いっかい}と、{頻度|ひんど}を{正確|せいかく}に{言|い}います。{同|おな}じように「två gånger i veckan（{週|しゅう}に2{回|かい}）」「en gång i månaden（{月|つき}に1{回|かい}）」とも{言|い}います。「om dagen」と「per dag」は{同|おな}じ{意味|いみ}です。'})

E = [
x('jämt', 'adverb', 'B1',
  s('いつも、しょっちゅう', 'I tal: alltid, hela tiden.', '{話|はな}し{言葉|ことば}で：いつも、しょっちゅう。',
    'Han klagar jämt.', '{彼|かれ}はいつも{文句|もんく}を{言|い}っています。', reg='informal', lab='vardagligt',
    expl=('Jämt betyder alltid i tal, och det låter ofta som att man är lite trött på det: Hon är jämt sen. Det står efter verbet. Alltid är neutralt och passar överallt, men jämt hörs mest bland vänner. Ordet har inget n: jämt betyder alltid, men jämnt betyder lika eller utan rest.',
          '{話|はな}し{言葉|ことば}の「jämt」は「いつも」という{意味|いみ}で、{少|すこ}しうんざりしている{感|かん}じがよくあります：「Hon är jämt sen.（{彼女|かのじょ}はいつも{遅|おく}れる）」。{動詞|どうし}のあとに{置|お}きます。「alltid」は{中立的|ちゅうりつてき}でどこでも{使|つか}えますが、「jämt」はおもに{友|とも}だちどうしで{使|つか}います。つづりに「n」はありません。「jämnt」は「{均等|きんとう}に、ちょうど」という{別|べつ}の{言葉|ことば}です。'),
    note=('Passar i tal och med vänner. I en text skriver man hellre alltid.', '{会話|かいわ}や{友|とも}だちどうしに{合|あ}います。{文章|ぶんしょう}では「alltid」と{書|か}くほうがいいでしょう。'),
    ex2=('Hon är jämt sen.', '{彼女|かのじょ}はいつも{遅|おく}れてきます。')),
  inv='SO'),
x('hela tiden', 'phrase', 'A2',
  s('ずっと', 'Utan att sluta, från början till slut.', '{止|と}まらずに。{初|はじ}めから{終|お}わりまで。',
    'Det regnade hela tiden.', 'ずっと{雨|あめ}が{降|ふ}っていました。', order=1,
    expl=('Hela tiden kan betyda att något pågår utan paus: Det regnade hela tiden. Det kan också betyda att något händer om och om igen: Han ringer hela tiden. Det är vanligt i tal och kan låta lite argt, som jämt. Alltid handlar mer om vanor, medan hela tiden ofta handlar om en viss tid.',
          '「hela tiden」は、{休|やす}みなく{続|つづ}くことを{表|あらわ}します：「Det regnade hela tiden.（ずっと{雨|あめ}が{降|ふ}っていた）」。また、{何度|なんど}もくり{返|かえ}されることも{表|あらわ}します：「Han ringer hela tiden.（{彼|かれ}はしょっちゅう{電話|でんわ}してくる）」。{会話|かいわ}でよく{使|つか}い、「jämt」のようにいらいらした{感|かん}じになることもあります。「alltid」は{習慣|しゅうかん}について{言|い}うことが{多|おお}いですが、「hela tiden」はある{期間|きかん}について{言|い}うことが{多|おお}いです。'),
    ex2=('Han ringer hela tiden.', '{彼|かれ}はしょっちゅう{電話|でんわ}してきます。')),
  s('しょっちゅう', 'Om och om igen; mycket ofta.', 'くり{返|かえ}し。とてもよく。',
    'Bussen är sen hela tiden.', 'バスはしょっちゅう{遅|おく}れます。', order=2, lab='mycket ofta'),
  inv='SO'),
x('ständigt', 'adverb', 'B2',
  s('{絶|た}えず', 'Hela tiden, utan paus.', 'いつも。{止|と}まることなく。',
    'Priserna går ständigt upp.', '{物価|ぶっか}は{絶|た}えず{上|あ}がっています。',
    coll=['ständigt växa', 'ständigt nya', 'ständigt på väg'],
    expl=('Ständigt betyder att något pågår eller kommer tillbaka hela tiden, utan paus: Staden växer ständigt. Det låter mer formellt än hela tiden och jämt och är vanligt i text och nyheter. Det används gärna om saker som förändras: ständigt nya regler.',
          '「ständigt」は、{止|と}まることなく{続|つづ}いたり、くり{返|かえ}されたりすることを{表|あらわ}します：「Staden växer ständigt.（{町|まち}は{絶|た}えず{大|おお}きくなっている）」。「hela tiden」や「jämt」よりかたく、{文章|ぶんしょう}やニュースでよく{使|つか}います。{変化|へんか}するものについてよく{使|つか}います：「ständigt nya regler（{次|つぎ}から{次|つぎ}へと{新|あたら}しい{規則|きそく}）」。'),
    note=('Lite formellt. I tal säger man oftare hela tiden.', '{少|すこ}しかたい{言葉|ことば}です。{会話|かいわ}ではよく「hela tiden」を{使|つか}います。'),
    ex2=('Staden växer ständigt.', '{町|まち}は{絶|た}えず{大|おお}きくなっています。')),
  inv='SO'),
x('emellanåt', 'adverb', 'B2',
  s('ときおり', 'Ibland, med en tid emellan.', 'ときどき。{間|あいだ}をおいて。',
    'Emellanåt tar hon med hunden till jobbet.', 'ときおり、{彼女|かのじょ}は{犬|いぬ}を{職場|しょくば}に{連|つ}れていきます。',
    coll=['emellanåt händer det', 'bara emellanåt'],
    expl=('Emellanåt betyder samma sak som ibland och då och då, men det låter mer skrivet eller lite gammaldags. Det passar i berättelser och texter: Emellanåt hörde man en bil. I tal säger man nästan alltid ibland.',
          '「emellanåt」は「ibland」や「då och då」と{同|おな}じ「ときどき」という{意味|いみ}ですが、{書|か}き{言葉|ことば}らしく、{少|すこ}し{古風|こふう}に{聞|き}こえます。{物語|ものがたり}や{文章|ぶんしょう}に{合|あ}います：「Emellanåt hörde man en bil.（ときおり{車|くるま}の{音|おと}が{聞|き}こえた）」。{会話|かいわ}ではほとんどいつも「ibland」を{使|つか}います。'),
    note=('Skrivet. I tal säger man ibland.', '{書|か}き{言葉|ことば}です。{会話|かいわ}では「ibland」と{言|い}います。'),
    ex2=('Emellanåt hörde man en bil.', 'ときおり、{車|くるま}の{音|おと}が{聞|き}こえました。')),
  inv='SO'),
x('titt som tätt', 'phrase', 'B2',
  s('しょっちゅう', 'Ofta, med kort tid emellan.', 'よく。あまり{間|あいだ}をおかずに。',
    'Han ringer titt som tätt.', '{彼|かれ}はしょっちゅう{電話|でんわ}してきます。',
    coll=['titt som tätt händer det'],
    expl=('Titt som tätt är ett fast uttryck som betyder ofta, med kort tid emellan: Grannen kommer hit titt som tätt. Det är lite skämtsamt och gammaldags men hörs fortfarande i tal. Det betyder ungefär samma sak som gång på gång, men det låter inte lika argt.',
          '「titt som tätt」は、あまり{間|あいだ}をおかずに{何度|なんど}も、という{意味|いみ}の{決|き}まった{表現|ひょうげん}です：「Grannen kommer hit titt som tätt.（{隣|となり}の{人|ひと}はしょっちゅうここに{来|く}る）」。{少|すこ}しおどけた、{古|ふる}い{感|かん}じの{言|い}い{方|かた}ですが、{今|いま}も{会話|かいわ}で{聞|き}きます。「gång på gång」とほぼ{同|おな}じ{意味|いみ}ですが、それほどいらいらした{感|かん}じはありません。'),
    note=('Fast uttryck; orden ändras aldrig.', '{決|き}まった{表現|ひょうげん}で、{形|かたち}は{変|か}わりません。'),
    ex2=('Grannen kommer hit titt som tätt.', '{隣|となり}の{人|ひと}はしょっちゅうここに{来|き}ます。')),
  inv='SO'),
x('nästan alltid', 'phrase', 'A2',
  s('ほとんどいつも', 'Inte varje gång, men mycket ofta.', '{毎回|まいかい}ではないが、とてもよく。',
    'Jag tar nästan alltid cykeln.', '{私|わたし}はほとんどいつも{自転車|じてんしゃ}を{使|つか}います。',
    expl=('Nästan alltid betyder de flesta gångerna, men inte alla: Jag tar nästan alltid cykeln. Det står efter verbet, på samma plats som alltid. Det är lite starkare än oftast och för det mesta. Motsatsen är nästan aldrig.',
          '「nästan alltid」は、すべてではないけれど、ほとんどの{場合|ばあい}、という{意味|いみ}です：「Jag tar nästan alltid cykeln.（ほとんどいつも{自転車|じてんしゃ}を{使|つか}う）」。「alltid」と{同|おな}じく、{動詞|どうし}のあとに{置|お}きます。「oftast」や「för det mesta」より{少|すこ}し{強|つよ}い{表現|ひょうげん}です。{反対|はんたい}は「nästan aldrig」です。'),
    ex2=('Hon är nästan alltid glad.', '{彼女|かのじょ}はほとんどいつも{機嫌|きげん}がいいです。')),
  inv='SO'),
]
words = ['s.jämt.1', 's.hela-tiden.1', 's.ständigt.1', 's.emellanåt.1', 's.titt-som-tätt.1', 's.gång-på-gång.1',
         's.regelbundet.1', 's.dagligen.1', 's.nästan-alltid.1', 's.en-gång-om-dagen.1']

reading = ('Grannens hund', [
 'Yuki bor i en lägenhet i Göteborg. Hon tycker nästan alltid om att bo där, men det finns ett problem: grannens hund. – Den låter jämt, säger Yuki till Kenji.',
 '– Hunden låter hela tiden när grannen inte är hemma, säger hon. Grannen jobbar dagligen från åtta till fem, så hunden är ensam länge.',
 'Yuki har pratat med grannen gång på gång. – Jag går ut med honom regelbundet, säger grannen. En gång om dagen, på lunchen. Men det räcker inte, tänker Yuki.',
 'Kenji har en idé. – Du kan ju gå ut med hunden när du är hemma. Då blir han kanske lugnare. Yuki tycker att det är en bra idé.',
 'Nu går Yuki ut med hunden titt som tätt, och emellanåt tar grannen med honom till jobbet. Hunden låter inte längre ständigt, och Yuki och hunden har blivit vänner.'],
 [ch('q1', 'detail', 'När låter hunden?', ['När grannen inte är hemma', 'När Yuki är hemma', 'På lunchen', 'På natten'],
     '– Hunden låter hela tiden när grannen inte är hemma, säger hon.', '{飼|か}い{主|ぬし}が{家|いえ}にいないときに{鳴|な}きます。'),
  ch('q2', 'usage', 'Vilket ord använder Yuki som betyder alltid, men är vardagligt?', ['jämt', 'dagligen', 'regelbundet', 'emellanåt'],
     '– Den låter jämt, säger Yuki till Kenji.', '「jämt」は「alltid」のくだけた{言|い}い{方|かた}です。'),
  ch('q3', 'detail', 'Hur ofta går grannen ut med hunden?', ['En gång om dagen', 'Två gånger om dagen', 'Varje timme', 'En gång i veckan'],
     'En gång om dagen, på lunchen.', '{飼|か}い{主|ぬし}は1{日|にち}1{回|かい}、{昼休|ひるやす}みに{散歩|さんぽ}に{連|つ}れていきます。'),
  tf('q4', 'inference', 'Yuki har bara pratat med grannen en gång.', False,
     'Yuki har pratat med grannen gång på gång.', 'ユキは{何度|なんど}も{隣|となり}の{人|ひと}と{話|はな}しました。'),
  ch('q5', 'inference', 'Varför låter hunden mindre nu?', ['Den är inte ensam lika länge', 'Grannen har slutat jobba', 'Yuki har flyttat', 'Den har blivit gammal'],
     'Nu går Yuki ut med hunden titt som tätt, och emellanåt tar grannen med honom till jobbet.', 'ユキがしょっちゅう{散歩|さんぽ}に{連|つ}れていくので、{犬|いぬ}がひとりでいる{時間|じかん}が{短|みじか}くなりました。')])
conv = ('Ni berättar om saker som händer ofta, ibland eller hela tiden i er vardag.',
 ['Vad gör du dagligen?', 'Vad händer jämt i din vardag som du är trött på?', 'Vad gör du regelbundet för att må bra?', 'Vad gör du nästan alltid på helgen?'])

kmod('jamt-och-hela-tiden', 'いつも・しょっちゅう',
 'Att säga hur ofta något händer, från en gång om dagen till hela tiden, och välja mellan vardagliga och formella ord för det.',
 '「1{日|にち}1{回|かい}」から「ずっと」まで、{何|なに}かがどのくらいよく{起|お}こるかを{言|い}えるようになります。くだけた{言葉|ことば}とかたい{言葉|ことば}の{使|つか}い{分|わ}けも{学|まな}びます。',
 'B1', words, reading, conv, E)
textwords(*[w for w in words if w in ('s.jämt.1', 's.hela-tiden.1', 's.ständigt.1', 's.emellanåt.1', 's.titt-som-tätt.1', 's.nästan-alltid.1')])
