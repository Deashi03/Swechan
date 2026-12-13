import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tvetydig.1', explanation={
 'sv': 'Något som är tvetydigt har mer än en möjlig betydelse, och man vet inte vilken som är den rätta. Det kan vara ett ord, en mening eller ett helt meddelande. I text är det lätt att skriva tvetydigt, eftersom den andra inte hör hur man säger det.',
 'ja': '「tvetydig」なものには{複数|ふくすう}の{意味|いみ}があり、どれが{正|ただ}しいのかわかりません。{言葉|ことば}・{文|ぶん}・メッセージ{全体|ぜんたい}についても{使|つか}います。{文字|もじ}では{相手|あいて}に{言|い}い{方|かた}が{伝|つた}わらないので、{曖昧|あいまい}になりやすいです。'})
fix('s.mångtydig.1',
 examples=[{'sv': '”Frihet” är ett mångtydigt ord.', 'ja': '「{自由|じゆう}」は{多義的|たぎてき}な{言葉|ことば}です。'},
           {'sv': 'Texten är mångtydig, och alla läser den på sitt eget sätt.', 'ja': 'その{文章|ぶんしょう}は{多義的|たぎてき}で、{誰|だれ}もが{自分|じぶん}なりに{読|よ}みます。'}],
 explanation={'sv': 'Ett mångtydigt ord har många betydelser. Tvetydig används oftast när det finns två möjliga betydelser och det skapar problem. Mångtydig används när det finns ännu fler, till exempel om stora begrepp som frihet, kärlek och kultur.',
              'ja': '「mångtydig」な{言葉|ことば}は{多|おお}くの{意味|いみ}を{持|も}ちます。「tvetydig」はたいてい{二|ふた}つの{意味|いみ}が{考|かんが}えられて{問題|もんだい}になるときに{使|つか}います。「mångtydig」は、{自由|じゆう}、{愛|あい}、{文化|ぶんか}のような{大|おお}きな{概念|がいねん}など、もっと{多|おお}くの{意味|いみ}があるときに{使|つか}います。'})
fix('s.värdeladdad.1',
 synonyms=[{'senseId': 's.känsloladdad.1', 'relation': 'related'}],
 examples=[{'sv': 'Tidningen valde ett neutralt ord i stället för ett värdeladdat.', 'ja': 'その{新聞|しんぶん}は、{色|いろ}のついた{言葉|ことば}ではなく{中立的|ちゅうりつてき}な{言葉|ことば}を{選|えら}びました。'},
           {'sv': 'Många tycker att ordet är för värdeladdat för en nyhet.', 'ja': '{多|おお}くの{人|ひと}は、その{言葉|ことば}はニュースで{使|つか}うには{価値判断|かちはんだん}が{強|つよ}すぎると{思|おも}っています。'}],
 explanation={'sv': 'Ett värdeladdat ord säger samma sak som ett neutralt ord, men det ger också en känsla av att något är bra eller dåligt. Den som skriver kan påverka läsaren bara genom att välja ord. Därför ska en nyhet helst använda neutrala ord.',
              'ja': '「värdeladdad」な{言葉|ことば}は、{中立|ちゅうりつ}な{言葉|ことば}と{同|おな}じ{内容|ないよう}を{伝|つた}えながら、{良|よ}い・{悪|わる}いという{感|かん}じも{与|あた}えます。{書|か}く{人|ひと}は{言葉|ことば}の{選|えら}び{方|かた}だけで{読者|どくしゃ}を{動|うご}かすことができます。だからニュースではできるだけ{中立|ちゅうりつ}な{言葉|ことば}を{使|つか}います。'})
fix('s.fast-uttryck.1',
 defSv='Några ord som man alltid använder tillsammans, till exempel ”ta hand om” och ”hålla med”.',
 defJa='いつも{一緒|いっしょ}に{使|つか}う{言葉|ことば}の{組|く}み{合|あ}わせ。たとえば「ta hand om（{世話|せわ}をする）」や「hålla med（{賛成|さんせい}する）」。',
 examples=[{'sv': 'Man säger ”ställa en fråga”, inte ”göra en fråga”. Det är ett fast uttryck.', 'ja': '「göra en fråga」ではなく「ställa en fråga（{質問|しつもん}をする）」と{言|い}います。これは{決|き}まった{言|い}い{方|かた}です。'}])
reading = ('När orden betyder mer', [
 'Ett ord eller en mening kan ibland förstås på två sätt. Då är den tvetydig. Ett ord som kan förstås på många sätt, som frihet eller kultur, kallas mångtydigt. Även ord som betyder nästan samma sak kan skilja sig lite. Den lilla skillnaden kallas en nyans.',
 'Ett uttryck kan ha en bokstavlig och en bildlig betydelse. Den bokstavliga betydelsen är precis det som orden säger. Den bildliga betydelsen är en bild för något annat. ”Sitta i samma båt” betyder bildligt att man har samma problem.',
 'Ett idiom är ett uttryck med en bildlig betydelse. Att ”ha is i magen” betyder att man är lugn, inte att man har ätit is. Ett idiom är en sorts fast uttryck, alltså några ord som man alltid använder tillsammans. Man säger till exempel ställa en fråga, inte göra en fråga.',
 'Ett ordspråk är en hel mening som ger ett råd eller säger något klokt om livet, till exempel ”Borta bra men hemma bäst”. Många ordspråk finns på flera språk.',
 'Idiom och ordspråk är svåra i en översättning. Om man översätter ord för ord försvinner den bildliga betydelsen. Den som översätter måste också se upp med värdeladdade ord, som inte bara beskriver utan också säger att något är bra eller dåligt.'],
 [ch('q1', 'detail', 'Vad betyder idiomet ”ha is i magen”?', ['Att man är lugn', 'Att man har ätit is', 'Att man fryser', 'Att man är hungrig'],
     'Att ”ha is i magen” betyder att man är lugn, inte att man har ätit is.', '「ha is i magen」は「{落|お}ち{着|つ}いている」という{意味|いみ}です。'),
  ch('q2', 'usage', 'Vad kallas en liten skillnad mellan två ord som betyder nästan samma sak?', ['En nyans', 'Ett ordspråk', 'En översättning', 'Ett idiom'],
     'Den lilla skillnaden kallas en nyans.', 'その{小|ちい}さな{違|ちが}いをニュアンス（nyans）と{言|い}います。'),
  tf('q3', 'detail', 'Ett ordspråk är en hel mening.', True,
     'Ett ordspråk är en hel mening som ger ett råd eller säger något klokt om livet, till exempel ”Borta bra men hemma bäst”.',
     'ことわざは、それだけで{成|な}り{立|た}つ{一|ひと}つの{文|ぶん}です。'),
  tf('q4', 'inference', 'Det är svårt att översätta ett idiom ord för ord.', True,
     'Om man översätter ord för ord försvinner den bildliga betydelsen.', '{一語|いちご}ずつ{訳|やく}すと{比喩的|ひゆてき}な{意味|いみ}が{消|き}えるので、{難|むずか}しいです。'),
  ch('q5', 'usage', '”Vi sitter i samma båt”, säger Ali till Sara på jobbet. Hur menar han det?', ['Bildligt', 'Bokstavligt', 'Tvetydigt', 'Värdeladdat'],
     'Den bildliga betydelsen är en bild för något annat.', '{職場|しょくば}にボートはないので、「{同|おな}じ{問題|もんだい}を{抱|かか}えている」という{比喩的|ひゆてき}な{意味|いみ}です。')])
conv = ('Ni pratar om idiom, ordspråk och översättning.',
 ['Vilket svenskt idiom tycker du är roligast?', 'Finns det ett japanskt ordspråk som liknar ”Borta bra men hemma bäst”?',
  'Vilket japanskt uttryck skulle vara svårt att översätta till svenska?', 'Har du varit med om att en tvetydig mening skapade problem?'])
gk(81, 'bildligt-sprak-och-idiom', 'Bildligt språk och idiom', '{比喩的|ひゆてき}な{言葉|ことば}と{慣用句|かんようく}',
   'Lär dig när ord och uttryck betyder mer än det som står, hur idiom och ordspråk fungerar och varför de är svåra att översätta.',
   '{言葉|ことば}や{表現|ひょうげん}が{書|か}かれている{以上|いじょう}の{意味|いみ}を{持|も}つのはどんなときか、{慣用句|かんようく}やことわざがどう{働|はたら}くか、そしてなぜ{翻訳|ほんやく}が{難|むずか}しいのかを{学|まな}びます。',
   'B2', reading, conv, tags=['språk', 'ordförråd'])
