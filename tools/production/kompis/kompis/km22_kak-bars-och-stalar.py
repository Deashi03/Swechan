import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kb_plan import vplan, vis

INF = 'informal'
# befintliga betydelser som flyttas fram: en förklaring om stilen
set_sense('s.macka.1', explanation={
  'sv': 'Macka är det vardagliga ordet för smörgås, och det är så de flesta säger hemma och med vänner. Smörgås passar överallt, också i en meny eller en text.',
  'ja': '「macka」は「smörgås（{具|ぐ}をのせたパン）」のくだけた{言|い}い{方|かた}で、{家|いえ}や{友|とも}だちの{間|あいだ}ではたいていこう{言|い}います。「smörgås」はメニューや{文章|ぶんしょう}など、どこでも{使|つか}えます。'})
set_sense('s.godis.1', defSv='Små söta saker som man äter för att det är gott.', explanation={
  'sv': 'Godis är ett vanligt ord för små söta saker som man äter för att det är gott. Många svenska barn äter godis på lördagen, och det kallas lördagsgodis.',
  'ja': '「godis」は{飴|あめ}など、{小|ちい}さな{甘|あま}いお{菓子|かし}を{指|さ}すふつうの{言葉|ことば}です。スウェーデンの{子|こ}どもの{多|おお}くは{土曜日|どようび}にお{菓子|かし}を{食|た}べ、これを「lördagsgodis（{土曜日|どようび}のお{菓子|かし}）」と{言|い}います。'})
# deg: vardagsbetydelsen (bakning) först, slangbetydelsen som ny betydelse 2
set_sense('s.deg.1', order=1)
set_label('s.deg.1', 'bakning')
add_sense('e.deg', 2, s('カネ', 'Slangord för pengar.', '「pengar（お{金|かね}）」のスラング。',
  'Jag har ingen deg förrän nästa vecka.', '{来週|らいしゅう}まで{金|かね}がないんだ。',
  lab='slang: pengar', reg=INF, order=2, lv='B2', syn=[('s.stålar.1', 'near'), ('s.kosing.1', 'near')],
  expl=('Deg betyder pengar i slang, ungefär som stålar och kosing. Man säger att man har deg eller inte har någon deg. Stålar och kosing betyder samma sak; deg är kanske det vanligaste av de tre bland unga.',
        '「deg」はスラングで「お{金|かね}」の{意味|いみ}で、「stålar」や「kosing」とほぼ{同|おな}じです。「ha deg（{金|かね}がある）」「inte ha någon deg（{金|かね}がない）」のように{言|い}います。{三|みっ}つとも{同|おな}じ{意味|いみ}ですが、{若者|わかもの}の{間|あいだ}では「deg」がいちばんよく{使|つか}われるかもしれません。'),
  note=('Deg om pengar passar bara med vänner. I banken eller i ett mejl säger man pengar.',
        'お{金|かね}の{意味|いみ}の「deg」は{友|とも}だちとの{会話|かいわ}だけで{使|つか}います。{銀行|ぎんこう}やメールでは「pengar」と{言|い}います。'),
  ex2=('Han får mycket deg på sitt nya jobb.', '{彼|かれ}は{新|あたら}しい{仕事|しごと}でたくさん{金|かね}をもらっている。')))
E = [
n('käk', 'ett käket - -', 'B1',
  s('めし、{食|た}べ{物|もの}', 'Slangord för mat.', '「mat（{食|た}べ{物|もの}）」のスラング。',
    'Käket på festen var jättegott.', 'パーティーのめしはすごくうまかった。',
    lab='slang', reg=INF,
    expl=('Käk är ett slangord för mat. Man säger det om mat i allmänhet, inte om en viss rätt: bra käk, billigt käk. Ordet låter lite skämtsamt.',
          '「käk」は「mat（{食|た}べ{物|もの}）」のスラングです。{特定|とくてい}の{料理|りょうり}ではなく、{食|た}べ{物|もの}{全般|ぜんぱん}について「bra käk（うまいめし）」「billigt käk（{安|やす}いめし）」のように{言|い}います。{少|すこ}しふざけた{響|ひび}きの{言葉|ことば}です。'),
    note=('Säg käk bara med vänner. I en restaurang eller till en lärare säger man mat.',
          '「käk」は{友|とも}だちとの{会話|かいわ}だけで{使|つか}います。レストランや{先生|せんせい}には「mat」と{言|い}います。')),
  inv='SO'),
v('käka', '1 käkar käkade käkat käka', 'B1',
  s('{食|く}う、{食|た}べる', 'Äta (vardagligt).', '「äta（{食|た}べる）」のくだけた{言|い}い{方|かた}。',
    'Ska vi käka ute i kväll?', '{今夜|こんや}は{外|そと}で{食|く}おうか？',
    lab='vardagligt', reg=INF, frame='någon|något',
    expl=('Käka betyder äta och är mycket vanligt bland unga: käka lunch, käka middag, käka ute. Det är mer vardagligt än äta, men inte fult.',
          '「käka」は「äta（{食|た}べる）」のことで、{若者|わかもの}の{間|あいだ}でとてもよく{使|つか}われます：「käka lunch（ランチを{食|く}う）」「käka middag（{夕食|ゆうしょく}を{食|く}う）」「käka ute（{外食|がいしょく}する）」。「äta」よりくだけていますが、{下品|げひん}ではありません。'),
    note=('Käka passar med vänner och i familjen. I en text skriver man äta.',
          '「käka」は{友|とも}だちや{家族|かぞく}との{会話|かいわ}で{使|つか}います。{文章|ぶんしょう}では「äta」と{書|か}きます。')),
  inv='SO'),
n('snacks', 'ett snacksen snacks snacksen', 'A2',
  s('スナック{菓子|がし}', 'Små salta saker som man äter mellan målen, till exempel nötter och popcorn.', 'ナッツやポップコーンなど、{食事|しょくじ}の{間|あいだ}に{食|た}べる{塩味|しおあじ}の{小|ちい}さなもの。',
    'Vi köpte snacks till filmen.', '{映画|えいが}のためにスナック{菓子|がし}を{買|か}った。',
    expl=('Snacks är salt mat som nötter och popcorn, som man äter framför en film eller på en fest. Godis är söt, snacks är salt.',
          '「snacks」はナッツやポップコーンのような{塩味|しおあじ}の{食|た}べ{物|もの}で、{映画|えいが}を{見|み}ながらやパーティーで{食|た}べます。「godis」は{甘|あま}いもの、「snacks」は{塩|しお}からいものです。')),
  inv='SO'),
n('bärs', 'en bärsen bärs bärsen', 'B1',
  s('ビール', 'Slangord för öl.', '「öl（ビール）」のスラング。',
    'Ska vi ta en bärs efter jobbet?', '{仕事|しごと}のあとでビール{一杯|いっぱい}どう？',
    lab='slang', reg=INF,
    expl=('Bärs är ett slangord för öl, oftast en flaska eller ett glas: ta en bärs, några bärs. Pluralen heter också bärs. Ordet är vanligt bland vänner, särskilt på en fest.',
          '「bärs」は「öl（ビール）」のスラングで、たいてい{瓶|びん}やグラス{一杯|いっぱい}を{指|さ}します：「ta en bärs（ビールを{一杯|いっぱい}やる）」「några bärs（ビール{何杯|なんばい}か）」。{複数形|ふくすうけい}も「bärs」です。{友|とも}だちどうし、とくにパーティーでよく{使|つか}います。'),
    note=('Säg bärs bara med vänner. I baren kan man säga en öl.',
          '「bärs」は{友|とも}だちとの{会話|かいわ}だけで{使|つか}います。バーで{注文|ちゅうもん}するときは「en öl」と{言|い}えます。')),
  inv='SO'),
n('stålar', 'en stålarna stålar stålarna', 'B1',
  s('カネ', 'Slangord för pengar.', '「pengar（お{金|かね}）」のスラング。',
    'Jag har stålar i dag, så jag bjuder!', '{今日|きょう}は{金|かね}があるから、おごるよ！',
    lab='slang', reg=INF,
    expl=('Stålar betyder pengar och finns bara i plural, precis som pengar: mycket stålar, inga stålar. Ordet låter lite gammaldags och skämtsamt.',
          '「stålar」は「pengar（お{金|かね}）」のことで、「pengar」と{同|おな}じく{複数形|ふくすうけい}しかありません：「mycket stålar（たくさんの{金|かね}）」「inga stålar（{金|かね}がない）」。{少|すこ}し{古|ふる}く、ふざけた{響|ひび}きがあります。'),
    note=('Stålar passar med vänner. I banken säger man pengar.',
          '「stålar」は{友|とも}だちとの{会話|かいわ}で{使|つか}います。{銀行|ぎんこう}では「pengar」と{言|い}います。')),
  inv='SO'),
n('spänn', 'ett spännen spänn spännen', 'B1',
  s('クローナ（お{金|かね}の{単位|たんい}）', 'Vardagligt ord för kronor, efter ett tal.', '{数|かず}のあとにつけて、「kronor（クローナ）」のくだけた{言|い}い{方|かた}。',
    'Biljetten kostar femtio spänn.', 'チケットは50クローナだよ。',
    lab='vardagligt', reg=INF,
    expl=('Spänn används efter ett tal i stället för kronor: tjugo spänn, hundra spänn. Man säger det mycket när man pratar om priser med vänner. Ordet ändrar inte form, och man säger inte ett spänn utan en krona.',
          '「spänn」は{数|かず}のあとで「kronor（クローナ）」の{代|か}わりに{使|つか}います：「tjugo spänn（20クローナ）」「hundra spänn（100クローナ）」。{友|とも}だちと{値段|ねだん}の{話|はなし}をするときによく{使|つか}います。{形|かたち}は{変|か}わらず、1クローナは「ett spänn」ではなく「en krona」と{言|い}います。'),
    note=('Spänn passar när man pratar. På en prislapp eller i en text står det kronor.',
          '「spänn」は{話|はな}し{言葉|ことば}です。{値札|ねふだ}や{文章|ぶんしょう}では「kronor」と{書|か}きます。')),
  inv='SO'),
n('kosing', 'en kosingen - -', 'B2',
  s('カネ', 'Slangord för pengar.', '「pengar（お{金|かね}）」のスラング。',
    'Här behöver man mycket kosing!', 'ここではたくさん{金|かね}がいるね！',
    lab='slang', reg=INF, syn=[('s.stålar.1', 'near')],
    expl=('Kosing är ännu ett slangord för pengar och används som stålar och deg: ha kosing, mycket kosing. Det har ingen plural. Ordet låter skämtsamt, och man hör det mest i uttryck som det kostar kosing.',
          '「kosing」も「pengar（お{金|かね}）」のスラングで、「stålar」や「deg」と{同|おな}じように{使|つか}います：「ha kosing（{金|かね}がある）」「mycket kosing（たくさんの{金|かね}）」。{複数形|ふくすうけい}はありません。ふざけた{響|ひび}きがあり、「det kostar kosing（{金|かね}がかかる）」のような{言|い}い{方|かた}でよく{聞|き}きます。'),
    coll=['ha kosing', 'mycket kosing', 'det kostar kosing'],
    note=('Säg kosing bara med vänner, aldrig i ett formellt samtal.',
          '「kosing」は{友|とも}だちとの{会話|かいわ}だけで{使|つか}い、あらたまった{会話|かいわ}では{使|つか}いません。'),
    ex2=('Det kostar en massa kosing att resa till Japan.', '{日本|にほん}に{旅行|りょこう}するのはすごく{金|かね}がかかる。')),
  inv='SO'),
]
words = ['s.käk.1', 's.käka.1', 's.macka.1', 's.godis.1', 's.snacks.1', 's.bärs.1', 's.stålar.1', 's.spänn.1', 's.kosing.1', 's.deg.2']
reading = ('Fredag kväll', [
  'Det är fredag, och Kenji har fått lön från sitt extrajobb. Han skriver till Ali: – Ska vi käka ute i kväll? Jag har stålar!',
  'Ali svarar direkt: – Gärna! Men jag har ingen deg alls förrän nästa vecka. Jag har bara femtio spänn kvar.',
  '– Lugnt, skriver Kenji. Vi tar en pizza och en bärs på restaurangen. Jag bjuder.',
  'På restaurangen kostar en bärs nittio spänn. Ali skrattar: – Här behöver man mycket kosing! Käket är gott, och pizzorna är stora.',
  'Efteråt går de hem till Ali och tittar på en film. Ali har popcorn och andra snacks, och Kenji har köpt godis. Mitt i filmen säger Ali: – Jag är hungrig igen. Han går ut i köket och gör en macka.'],
  [ch('q1', 'detail', 'Hur mycket pengar har Ali kvar?', ['Femtio kronor', 'Nittio kronor', 'Inga pengar alls', 'Hundra kronor'],
      'Jag har bara femtio spänn kvar.', 'アリは50クローナしか{残|のこ}っていません。'),
   ch('q2', 'usage', 'Vad beställer de att dricka på restaurangen?', ['Öl', 'Kaffe', 'Vatten', 'Te'],
      'Vi tar en pizza och en bärs på restaurangen.', '「bärs」はビールのことです。'),
   tf('q3', 'inference', 'Kenji betalar på restaurangen.', True,
      'Jag bjuder.', 'ケンジがおごると{言|い}っています。'),
   ch('q4', 'usage', 'Vilket ord i texten betyder inte pengar?', ['Käk', 'Stålar', 'Deg', 'Kosing'],
      'Käket är gott, och pizzorna är stora.', '「käk」は{食|た}べ{物|もの}のことです。'),
   tf('q5', 'detail', 'Kenji gör en macka mitt i filmen.', False,
      'Han går ut i köket och gör en macka.', 'マッカを{作|つく}るのはアリです。')])
conv = ('Ni planerar en kväll med kompisar och pratar om mat och pengar så som vänner gör.',
        ['Vad käkar du helst när du är ute med kompisar?', 'Vad kostar en bärs eller en kaffe där du bor?',
         'Vad gör du när du inte har någon deg kvar i slutet av månaden?', 'Vilka snacks eller vilket godis tycker du om?'])
kmod('kak-bars-och-stalar', 'めし・ビール・カネ',
     'Hur man pratar om mat, öl och pengar med vänner på vardaglig svenska och slang, till exempel när man bjuder på något eller inte har råd.',
     '{友|とも}だちとくだけたスウェーデン{語|ご}やスラングで{食|た}べ{物|もの}・ビール・お{金|かね}について{話|はな}す{方法|ほうほう}を{学|まな}びます。たとえば、おごるときやお{金|かね}がないときの{言|い}い{方|かた}です。',
     'B1', words, reading, conv, E)
vplan(scene=['s.käk.1', 's.snacks.1', 's.bärs.1', 's.stålar.1', 's.spänn.1', 's.kosing.1', 's.deg.2'], animation=['s.käka.1'])
vis([('käk', 'mat', 'q'), ('käka', 'ata', 'qa'), ('snacks', 'snacks', 'q'), ('bärs', 'bars', 'q'),
     ('stålar', 'pengar', '', {'confusableWith': ['s.kosing.1', 's.deg.2']}), ('spänn', 'pengar', ''),
     ('kosing', 'pengar', '', {'confusableWith': ['s.stålar.1', 's.deg.2']}), ('deg.2', 'pengar', '', {'confusableWith': ['s.stålar.1', 's.kosing.1']})])
