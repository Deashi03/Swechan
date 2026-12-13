import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb_plan import vplan, vis

INF = 'informal'
set_sense('s.chatta.1', explanation={
  'sv': 'Chatta betyder att skriva korta meddelanden fram och tillbaka, ofta snabbt och med kompisar: chatta med någon, chatta i en grupp. Man kan också chatta med en kundtjänst på nätet.',
  'ja': '「chatta」は、{短|みじか}いメッセージをやりとりすることで、たいてい{友|とも}だちとすばやく{書|か}き{合|あ}います：「chatta med någon（{誰|だれ}かとチャットする）」「chatta i en grupp（グループでチャットする）」。ネットでカスタマーサービスとチャットすることもあります。'})
set_sense('s.posta.2', explanation={
  'sv': 'Posta betyder här att lägga ut en bild eller en text på nätet så att andra kan se den: posta en bild, posta i en app. Med messa skickar man något till en person, men när man postar kan många se det.',
  'ja': 'ここでの「posta」は、ほかの{人|ひと}が{見|み}られるように{写真|しゃしん}や{文章|ぶんしょう}をネットに{載|の}せることです：「posta en bild（{写真|しゃしん}を{投稿|とうこう}する）」「posta i en app（アプリに{投稿|とうこう}する）」。「messa」は{一人|ひとり}に{送|おく}りますが、「posta」すると{多|おお}くの{人|ひと}が{見|み}られます。'})
set_sense('s.skärmdump.1', defSv='En bild av det som syns på mobilen eller datorn just då.',
  usageNote={'sv': 'Man säger att man tar en skärmdump.', 'ja': '「ta en skärmdump（スクリーンショットを{撮|と}る）」と{言|い}います。'})
TXT = ('I en formell text skriver man hela orden.', 'かたい{文章|ぶんしょう}では、{略|りゃく}さずに{書|か}きます。')
E = [
x('lol', 'interjection', 'B1',
  s('（{笑|わら}）、ｗ', 'Används i chatten för att visa att man skrattar eller tycker att något är roligt.', 'チャットで、{笑|わら}っていることやおもしろいと{思|おも}っていることを{示|しめ}す。',
    'Lol, vad roligt!', '（{笑|わら}）、おもしろい！',
    lab='slang', reg=INF,
    expl=('Lol kommer från engelska och betyder att man skrattar högt. Det motsvarar ungefär w i japanska chattar. Man skriver det mest i chatten, men en del unga säger också lol när de pratar.',
          '「lol」は{英語|えいご}から{来|き}た{言葉|ことば}で、{声|こえ}を{出|だ}して{笑|わら}っていることを{表|あらわ}します。{日本語|にほんご}の「ｗ」や「（{笑|わら}）」にあたります。おもにチャットで{書|か}きますが、{話|はな}すときに「lol」と{言|い}う{若者|わかもの}もいます。'),
    note=('Skriv lol bara till vänner, aldrig i ett mejl till en lärare.', '「lol」は{友|とも}だちにだけ{書|か}き、{先生|せんせい}へのメールには{書|か}きません。'),
    ex2=('Han ramlade i snön, lol.', '{彼|かれ}、{雪|ゆき}の{中|なか}で{転|ころ}んだんだよ（{笑|わら}）。')),
  inv='SO'),
x('mvh', 'phrase', 'B1',
  s('{敬具|けいぐ}（med vänlig hälsningの{略|りゃく}）', 'Förkortning av med vänlig hälsning, som man skriver före sitt namn i slutet av ett mejl.', 'メールの{最後|さいご}、{名前|なまえ}の{前|まえ}に{書|か}く「med vänlig hälsning」の{略|りゃく}。',
    'Mvh Kenji', '{敬具|けいぐ} ケンジ',
    expl=('Mvh är ett kort och artigt sätt att avsluta ett mejl till någon man inte känner så väl, till exempel en lärare eller en hyresvärd. Med vänlig hälsning är samma sak skrivet helt. Till vänner skriver man hellre bara hej.',
          '「mvh」は、{先生|せんせい}や{大家|おおや}さんなど、それほど{親|した}しくない{相手|あいて}へのメールを{丁寧|ていねい}に{短|みじか}く{終|お}える{言|い}い{方|かた}です。「med vänlig hälsning」はそれを{略|りゃく}さずに{書|か}いたものです。{友|とも}だちには「hej」とだけ{書|か}くほうがふつうです。'),
    note=('Mvh passar i mejl, men i ett brev skriver man ofta hela orden.', '「mvh」はメールでは{使|つか}えますが、{手紙|てがみ}では{略|りゃく}さずに{書|か}くことが{多|おお}いです。'),
    ex2=('Tack för hjälpen! Mvh Sara', '{手伝|てつだ}ってくれてありがとうございました。{敬具|けいぐ} サラ')),
  inv='SO'),
x('osv', 'adverb', 'B1',
  s('など（och så vidareの{略|りゃく}）', 'Förkortning av och så vidare: det finns fler saker av samma slag.', '「och så vidare」の{略|りゃく}。{同|おな}じ{種類|しゅるい}のものがまだあることを{表|あらわ}す。',
    'Vi behöver mjölk, bröd, ost osv.', '{牛乳|ぎゅうにゅう}、パン、チーズなどが{必要|ひつよう}だ。',
    expl=('Osv står sist i en lista och visar att listan kunde vara längre: äpplen, päron osv. Man läser det som och så vidare.',
          '「osv」はリストの{最後|さいご}に{置|お}いて、リストがもっと{続|つづ}くことを{示|しめ}します：「äpplen, päron osv（りんご、なしなど）」。「och så vidare」と{読|よ}みます。'),
    ex2=('Vi pratade om kursen, datum, tider osv.', 'コースや{日付|ひづけ}、{時間|じかん}などについて{話|はな}した。')),
  inv='SO'),
x('pga', 'preposition', 'B1',
  s('〜のため（på grund avの{略|りゃく}）', 'Förkortning av på grund av: säger varför något händer.', '「på grund av」の{略|りゃく}。{何|なに}かが{起|お}きる{理由|りゆう}を{言|い}う。',
    'Bussen är sen pga snön.', '{雪|ゆき}のせいでバスが{遅|おく}れている。',
    expl=('Pga står före ett ord som säger orsaken: pga regnet, pga jobbet. Man läser det som på grund av. Det är vanligt i chatten och i korta meddelanden, men i en text skriver man oftast hela orden.',
          '「pga」は{原因|げんいん}を{表|あらわ}す{言葉|ことば}の{前|まえ}に{置|お}きます：「pga regnet（{雨|あめ}のため）」「pga jobbet（{仕事|しごと}のため）」。「på grund av」と{読|よ}みます。チャットや{短|みじか}いメッセージでよく{使|つか}いますが、{文章|ぶんしょう}ではたいてい{略|りゃく}さずに{書|か}きます。'),
    note=TXT,
    ex2=('Jag kan inte komma pga jobbet.', '{仕事|しごと}のせいで{行|い}けない。')),
  inv='SO'),
x('iaf', 'adverb', 'B1',
  s('とにかく、{少|すく}なくとも（i alla fallの{略|りゃく}）', 'Förkortning av i alla fall, som man skriver i chatten.', 'チャットで{書|か}く「i alla fall」の{略|りゃく}。',
    'Jag kommer iaf på fredag.', 'とにかく{金曜日|きんようび}には{行|い}くよ。',
    lab='vardagligt', reg=INF,
    expl=('Iaf betyder i alla fall: Det regnar, men vi går ut iaf. Det kan också visa att något är bra fast annat är dåligt: Iaf har jag ett jobb. Man skriver iaf bara i chatten och i sms; man säger det inte.',
          '「iaf」は「i alla fall（とにかく、それでも）」のことです：「Det regnar, men vi går ut iaf（{雨|あめ}だけど、それでも{出|で}かける）」。ほかがだめでも、これはいい、という{意味|いみ}にもなります：「Iaf har jag ett jobb（{少|すく}なくとも{仕事|しごと}はある）」。「iaf」はチャットやショートメールで{書|か}くだけで、{口|くち}では{言|い}いません。'),
    note=('Iaf passar bara i chatten. I ett mejl skriver man i alla fall.', '「iaf」はチャットだけで{使|つか}います。メールでは「i alla fall」と{書|か}きます。'),
    ex2=('Tack iaf!', 'とにかくありがとう！')),
  inv='SO'),
v('messa', '1 messar messade messat messa', 'A2',
  s('メッセージを{送|おく}る', 'Skicka ett kort meddelande med mobilen (vardagligt).', '{携帯|けいたい}で{短|みじか}いメッセージを{送|おく}る（くだけた{言|い}い{方|かた}）。',
    'Messa mej när du är framme!', '{着|つ}いたらメッセージちょうだい！',
    lab='vardagligt', reg=INF, frame='någon|någon',
    expl=('Messa betyder att skicka ett meddelande till någon med mobilen, i en app eller som sms. Man messar någon, inte till någon.',
          '「messa」は、アプリやショートメールで、{携帯|けいたい}から{誰|だれ}かにメッセージを{送|おく}ることです。「messa någon（{誰|だれ}かにメッセージを{送|おく}る）」と{言|い}い、「till」は{使|つか}いません。'),
    note=('Messa passar med vänner och kollegor. I en formell text skriver man skicka ett meddelande.',
          '「messa」は{友|とも}だちや{同僚|どうりょう}との{会話|かいわ}で{使|つか}います。かたい{文章|ぶんしょう}では「skicka ett meddelande」と{書|か}きます。')),
  inv='SO'),
]
words = ['s.lol.1', 's.mvh.1', 's.osv.1', 's.pga.1', 's.iaf.1', 's.messa.1', 's.chatta.1', 's.posta.2', 's.emoji.1', 's.skärmdump.1']
reading = ('I gruppchatten', [
  'På kvällen messar Kenji Sara: ”Kommer du på fikat i morgon iaf?” Sara svarar bara med tre emojier: en kaffekopp, en kaka och ett hjärta.',
  'Sedan chattar alla tre i gruppen. Ali skriver: ”Jag kan inte komma pga jobbet. Förlåt!” Kenji svarar: ”Lol, du jobbar alltid!”',
  'Sara postar en bild från förra fikat. Ali tar en skärmdump och skickar den till sin syrra: ”Kolla in mina kompisar!”',
  'Senare skriver Kenji ett mejl till läraren. Han vill fråga om kursen, om datum, tider osv. Han avslutar med ”Mvh Kenji”.',
  'Ali ser mejlet när Kenji visar det i gruppen. Han skrattar: ”Du skriver mvh till läraren men lol till oss!”'],
  [ch('q1', 'detail', 'Varför kan Ali inte komma på fikat?', ['Han måste jobba', 'Han är sjuk', 'Han har ett prov', 'Han är i Japan'],
      'Jag kan inte komma pga jobbet.', '{仕事|しごと}のために{行|い}けません。'),
   ch('q2', 'usage', 'Vad betyder pga i Alis meddelande?', ['På grund av', 'Precis som', 'Med vänlig hälsning', 'I alla fall'],
      'Jag kan inte komma pga jobbet.', '「pga」は「på grund av」の{略|りゃく}です。'),
   tf('q3', 'detail', 'Sara svarar Kenji med många ord.', False,
      'Sara svarar bara med tre emojier: en kaffekopp, en kaka och ett hjärta.', 'サラは{絵文字|えもじ}だけで{返事|へんじ}しました。'),
   ch('q4', 'usage', 'Var skriver Kenji mvh?', ['I ett mejl till läraren', 'I gruppchatten', 'Under Saras bild', 'I ett meddelande till Ali'],
      'Han avslutar med ”Mvh Kenji”.', '{先生|せんせい}へのメールの{最後|さいご}に{書|か}きました。'),
   ch('q5', 'inference', 'Varför tar Ali en skärmdump?', ['För att visa bilden för sin syster', 'För att posta den själv', 'För att skicka den till läraren', 'För att ta bort den'],
      'Ali tar en skärmdump och skickar den till sin syrra: ”Kolla in mina kompisar!”', '{妹|いもうと}に{写真|しゃしん}を{見|み}せたかったのです。')])
conv = ('Ni jämför hur ni skriver i chatten med vänner och hur ni skriver ett mejl till en lärare eller ett företag.',
        ['Vilka förkortningar använder du när du chattar på svenska eller japanska?', 'Hur ofta messar du dina kompisar, och vad skriver ni om?',
         'Postar du bilder på nätet? Vad tar du skärmdumpar av?', 'Hur avslutar du ett mejl till en lärare, och hur avslutar du ett meddelande till en vän?'])
kmod('forkortningar-i-chatten', 'チャットの{略語|りゃくご}',
     'Hur man förstår och använder vanliga förkortningar och ord i chatten, och hur man skriver i stället i ett mejl till en lärare.',
     'チャットでよく{使|つか}う{略語|りゃくご}や{言葉|ことば}を{理解|りかい}して{使|つか}う{方法|ほうほう}と、{先生|せんせい}へのメールでは{代|か}わりにどう{書|か}くかを{学|まな}びます。',
     'B1', words, reading, conv, E)
vplan(text=['s.lol.1', 's.mvh.1', 's.osv.1', 's.pga.1', 's.iaf.1'], animation=['s.messa.1', 's.posta.2'])
vis([('messa', 'messa', 'qa'), ('posta.2', 'posta', 'qa')])
