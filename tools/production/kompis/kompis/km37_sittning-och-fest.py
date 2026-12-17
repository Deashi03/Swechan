import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *

# moved senses: rewritten so that they pass the vocabulary check of this module
set_sense('s.toastmaster.1', defSv='En person som har hand om en fest, till exempel ett bröllop eller en sittning, och säger vem som ska hålla tal.',
  defJa='{結婚式|けっこんしき}や{学生|がくせい}のディナーパーティーなどで{会|かい}を{進行|しんこう}し、{誰|だれ}がスピーチをするかを{告|つ}げる{人|ひと}。',
  explanation={'sv': 'På svenska bröllop och sittningar finns det ofta en toastmaster. Hen säger hej till gästerna, säger när det är dags för tal och ser till att middagen går bra. Den som vill hålla tal säger till toastmastern före festen.',
    'ja': 'スウェーデンの{結婚式|けっこんしき}や{学生|がくせい}のディナーパーティーには、よく{司会者|しかいしゃ}（toastmaster）がいます。お{客|きゃく}さんにあいさつし、スピーチの{時間|じかん}を{知|し}らせ、{食事|しょくじ}がうまく{進|すす}むように{気|き}を{配|くば}ります。スピーチをしたい{人|ひと}は、パーティーの{前|まえ}に{司会者|しかいしゃ}に{伝|つた}えます。'})
set_sense('s.klädkod.1', usageNote={'sv': 'Klädkod är reglerna för kläderna. Ordet säger inte hur en person faktiskt är klädd.', 'ja': '「klädkod」は{服装|ふくそう}の{決|き}まりのことです。{人|ひと}が{実際|じっさい}にどんな{服装|ふくそう}をしているかは{表|あらわ}しません。'},
  explanation={'sv': 'En klädkod är regler för vilka kläder man ska ha på sig vid ett tillfälle, till exempel på en fest, ett bröllop eller på jobbet. Den står ofta på inbjudan.',
    'ja': '「klädkod」は、パーティー・{結婚式|けっこんしき}・{職場|しょくば}など、ある{場|ば}でどんな{服|ふく}を{着|き}るかの{決|き}まりです。{招待状|しょうたいじょう}によく{書|か}かれています。'})
set_sense('s.mörk-kostym.1', defSv='En klädkod: män har mörk jacka och byxor i samma färg, kvinnor har fina kläder för fest.',
  defJa='ドレスコードの{一|ひと}つ：{男性|だんせい}は{同|おな}じ{暗|くら}い{色|いろ}の{上着|うわぎ}とズボン、{女性|じょせい}はパーティー{用|よう}のきちんとした{服|ふく}。',
  explanation={'sv': 'Mörk kostym är en vanlig klädkod på fester. Män har jacka och byxor i samma mörka färg och en vit skjorta, och kvinnor har fina kläder, ofta lite längre.',
    'ja': 'パーティーでよくあるドレスコードです。{男性|だんせい}は{同|おな}じ{濃|こ}い{色|いろ}の{上着|うわぎ}とズボンに{白|しろ}いシャツ、{女性|じょせい}はきちんとした、{少|すこ}し{丈|たけ}の{長|なが}めの{服|ふく}を{着|き}ることが{多|おお}いです。'})
set_sense('s.långklänning.1', defSv='Ett långt plagg för kvinnor som går från axlarna ner till fötterna, ofta för fest.',
  defJa='{肩|かた}から{足|あし}まである{女性用|じょせいよう}の{長|なが}い{服|ふく}。パーティー{用|よう}のことが{多|おお}い。')
set_sense('s.hålla-tal.1', examples=[{'sv': 'Hennes pappa höll tal och alla skrattade.', 'ja': '{彼女|かのじょ}の{父親|ちちおや}がスピーチをして、みんなが{笑|わら}いました。'}])

E = [
n('sittning', 'en sittningen sittningar sittningarna', 'B1',
  s('{学生|がくせい}のディナーパーティー', 'En fest där studenter äter middag vid långa bord, sjunger och håller tal.',
    '{学生|がくせい}が{長|なが}いテーブルで{夕食|ゆうしょく}を{食|た}べ、{歌|うた}を{歌|うた}い、スピーチをするパーティー。',
    'Kåren har en stor sittning på fredag.', '{学生会|がくせいかい}は{金曜日|きんようび}に{大|おお}きなディナーパーティーを{開|ひら}きます。',
    lab='studentfest', order=1, tags=['studier', 'fritid'],
    expl=('På en sittning finns det en person som bestämmer när man ska sjunga och hålla tal, en sångbok och ofta regler för kläderna. Man sitter på bestämda platser, äter tre rätter och sjunger mellan rätterna. En vanlig fest är friare: där står man, går runt och dansar.',
          'ディナーパーティーには、いつ{歌|うた}うかやスピーチをするかを{決|き}める{人|ひと}がいて、{歌集|かしゅう}があり、{服装|ふくそう}の{決|き}まりがあることも{多|おお}いです。{決|き}まった{席|せき}に{座|すわ}り、3{品|ぴん}のコース{料理|りょうり}を{食|た}べ、{料理|りょうり}の{合間|あいま}に{歌|うた}います。{普通|ふつう}のパーティーはもっと{自由|じゆう}で、{立|た}ったり{歩|ある}き{回|まわ}ったり{踊|おど}ったりします。')),
  s('（{食事|しょくじ}の）{入|い}れ{替|か}え{時間|じかん}、{回|かい}', 'Ett av flera tillfällen då en grupp gäster äter, till exempel på en restaurang.',
    'レストランなどで、{客|きゃく}のグループが{順番|じゅんばん}に{食事|しょくじ}をする{回|かい}の{一|ひと}つ。',
    'Vi har bokat bord till första sittningen klockan sex.', '6{時|じ}からの{最初|さいしょ}の{回|かい}に{席|せき}を{予約|よやく}しました。',
    lab='tid för maten', order=2, tags=['mat']),
  s('{一度|いちど}に、{一気|いっき}に', 'i en sittning: utan att sluta och börja om; allt på en gång.',
    '{途中|とちゅう}でやめずに、{一度|いちど}で{全部|ぜんぶ}。',
    'Hon läste hela boken i en sittning.', '{彼女|かのじょ}は{本|ほん}を{一気|いっき}に{読|よ}み{終|お}えました。',
    lab='på en gång', order=3, lv='B2', tags=['vardag'],
    note=('Bara i uttrycket i en sittning.', '「i en sittning（{一気|いっき}に）」の{形|かたち}でだけ{使|つか}います。')),
  inv='SO'),
n('snapsvisa', 'en snapsvisan snapsvisor snapsvisorna', 'B1',
  s('{乾杯|かんぱい}の{歌|うた}', 'En kort, rolig sång som man sjunger tillsammans innan man skålar.',
    '{乾杯|かんぱい}の{前|まえ}にみんなで{歌|うた}う、{短|みじか}くて{楽|たの}しい{歌|うた}。',
    'Alla kan den första snapsvisan utantill.', 'みんな、{最初|さいしょ}の{乾杯|かんぱい}の{歌|うた}を{覚|おぼ}えています。',
    tags=['fritid', 'kultur'],
    expl=('Snapsvisor sjungs på midsommar, vid jul och på sittningar. Den mest kända heter Helan går. Man behöver inte dricka något starkt för att sjunga med; många skålar i vatten eller läsk.',
          '{乾杯|かんぱい}の{歌|うた}は、{夏至祭|げしさい}やクリスマス、{学生|がくせい}のディナーパーティーで{歌|うた}われます。いちばん{有名|ゆうめい}なのは「Helan går」です。{一緒|いっしょ}に{歌|うた}うのに{強|つよ}いお{酒|さけ}を{飲|の}む{必要|ひつよう}はなく、{水|みず}やジュースで{乾杯|かんぱい}する{人|ひと}もたくさんいます。')),
  inv='SO'),
x('skål', 'interjection', 'A2',
  s('{乾杯|かんぱい}！', 'Det man säger när man lyfter glaset tillsammans innan man dricker.',
    'みんなでグラスを{上|あ}げて{飲|の}む{前|まえ}に{言|い}う{言葉|ことば}。',
    '– Skål för Sara! – Skål!', '「サラに{乾杯|かんぱい}！」「{乾杯|かんぱい}！」',
    tags=['fritid', 'samtal'],
    expl=('Man säger skål och ser varandra i ögonen, både före och efter man dricker. Skål för någon betyder att man skålar för att fira den personen. Verbet är skåla: man skålar med varandra.',
          '「skål」と{言|い}うときは、{飲|の}む{前|まえ}と{後|あと}に{相手|あいて}の{目|め}を{見|み}ます。「skål för 〜」は、その{人|ひと}を{祝|いわ}って{乾杯|かんぱい}するという{意味|いみ}です。{動詞|どうし}は「skåla（{乾杯|かんぱい}する）」です。'),
    ex2=('Vi lyfte glasen och sa skål.', '{私|わたし}たちはグラスを{上|あ}げて「{乾杯|かんぱい}」と{言|い}いました。')),
  inv=('SO', 1)),
n('skål', 'en skålen skålar skålarna', 'A1',
  s('ボウル、{鉢|はち}', 'Ett runt, ganska djupt kärl som man har mat i.', '{食|た}べ{物|もの}を{入|い}れる、{丸|まる}くて{深|ふか}めの{器|うつわ}。',
    'Hon äter yoghurt ur en skål.', '{彼女|かのじょ}はボウルからヨーグルトを{食|た}べます。', lab='kärl', order=1, tags=['mat']),
  s('{乾杯|かんぱい}（の{言葉|ことば}）', 'Det att man skålar för någon eller något.', '{誰|だれ}かや{何|なに}かのために{乾杯|かんぱい}すること。',
    'Vi drack en skål för brudparet.', '{私|わたし}たちは{新郎新婦|しんろうしんぷ}のために{乾杯|かんぱい}しました。', lab='skåla', order=2, lv='B2', tags=['fritid']),
  key='skål-noun', inv=('SO', 1)),
n('bordsherre', 'en bordsherren bordsherrar bordsherrarna', 'B2',
  s('（パーティーで）{隣|となり}の{席|せき}の{男性|だんせい}', 'Den man som sitter bredvid en kvinna på en fin middag och ska prata med henne.',
    'フォーマルな{夕食会|ゆうしょくかい}で{女性|じょせい}の{隣|となり}に{座|すわ}り、その{人|ひと}の{話|はな}し{相手|あいて}をする{男性|だんせい}。',
    'Min bordsherre var rolig och pratade hela kvällen.', '{隣|となり}の{席|せき}の{男性|だんせい}は{面白|おもしろ}くて、{一晩中|ひとばんじゅう}{話|はな}していました。',
    coll=['få en bordsherre', 'skåla med sin bordsherre'], tags=['fritid', 'kultur'],
    expl=('Vid en fin middag eller en sittning bestämmer man ofta vem som sitter bredvid vem. Bordsherren ska prata med kvinnan som han sitter bredvid, skåla med henne och se till att hon har det trevligt. En toastmaster har hand om hela festen, men en bordsherre tar bara hand om en person.',
          'フォーマルな{夕食会|ゆうしょくかい}や{学生|がくせい}のディナーパーティーでは、{誰|だれ}が{誰|だれ}の{隣|となり}に{座|すわ}るかが{決|き}められていることがよくあります。「bordsherre」は{隣|となり}の{女性|じょせい}と{話|はな}し、{乾杯|かんぱい}し、{相手|あいて}が{楽|たの}しく{過|す}ごせるように{気|き}を{配|くば}ります。{司会者|しかいしゃ}（toastmaster）はパーティー{全体|ぜんたい}を{進行|しんこう}しますが、「bordsherre」が{気|き}を{配|くば}るのは{一人|ひとり}だけです。'),
    ex2=('Vem blev din bordsherre på sittningen?', 'ディナーパーティーで{隣|となり}の{席|せき}の{男性|だんせい}は{誰|だれ}だった？')),
  inv='SO'),
]

words = ['s.sittning.1', 's.toastmaster.1', 's.snapsvisa.1', 's.skål.1', 's.skåla.1', 's.klädkod.1', 's.mörk-kostym.1', 's.långklänning.1', 's.hålla-tal.1', 's.bordsherre.1']
reading = ('Yukis första sittning', [
  'På lördag är det sittning, och Yuki har fått en inbjudan. Klädkoden är mörk kostym. – Vad betyder det för mig? frågar hon Sara. – Du kan ha långklänning eller något annat fint, svarar Sara.',
  'Vid bordet sitter Yuki bredvid Jonas. Han är hennes bordsherre i kväll. Han hälsar på henne, frågar vad hon läser och häller upp vatten åt henne.',
  'Toastmastern slår på sitt glas och säger hej till alla. Sedan får alla en sångbok. Innan man skålar sjunger alla i rummet en snapsvisa, och Yuki lär sig snabbt att man ska titta på varandra när man skålar.',
  'Efter maten ska Jonas hålla tal för dem som har lagat maten. Alla reser sig, lyfter glasen och ropar: – Skål! Yuki dricker bara vatten, men hon sjunger med i alla visor. – Det här är det roligaste jag har gjort i Sverige, säger hon.'],
  [ch('q1', 'detail', 'Vilken klädkod gäller på sittningen?', ['Mörk kostym', 'Vardagskläder', 'Overall', 'Ingen klädkod'],
      'Klädkoden är mörk kostym.', 'ドレスコードはダークスーツです。'),
   ch('q2', 'usage', 'Vad är Jonas för Yuki den här kvällen?', ['Hennes bordsherre', 'Hennes fadder', 'Toastmaster', 'Hennes lärare'],
      'Han är hennes bordsherre i kväll.', 'ヨナスはユキの{隣|となり}の{席|せき}の{男性|だんせい}です。'),
   ch('q3', 'detail', 'Vad gör alla innan de skålar?', ['Sjunger en snapsvisa', 'Håller tal', 'Reser sig och dansar', 'Läser en bok'],
      'Innan man skålar sjunger alla i rummet en snapsvisa.', '{乾杯|かんぱい}の{前|まえ}に、みんなで{乾杯|かんぱい}の{歌|うた}を{歌|うた}います。'),
   ch('q4', 'usage', 'Vad gör toastmastern?', ['Säger hej till alla och har hand om festen', 'Lagar maten', 'Sitter bredvid Yuki', 'Säljer sångböcker'],
      'Toastmastern slår på sitt glas och säger hej till alla.', '{司会者|しかいしゃ}がみんなにあいさつします。'),
   tf('q5', 'inference', 'Man måste dricka alkohol för att vara med på en sittning.', False,
      'Yuki dricker bara vatten, men hon sjunger med i alla visor.', 'ユキは{水|みず}だけでも、{全部|ぜんぶ}の{歌|うた}を{一緒|いっしょ}に{歌|うた}っています。')])
conv = ('Ni pratar om fina middagar och fester, i Sverige och i Japan.',
  ['Har du varit på en sittning eller en liknande fest? Hur var det?', 'Vad säger man i Japan när man skålar, och vad gör man?', 'Vad skulle du ha på dig om klädkoden var mörk kostym?', 'Skulle du våga hålla tal på en fest? Om vad?'])
kmod('sittning-och-fest', '{学生|がくせい}のディナーパーティー',
  'Hur en svensk studentmiddag går till och vad man säger där: klädkoden, platsen bredvid sin bordsherre, sånger och tal, och hur man skålar.',
  'スウェーデンの{学生|がくせい}のディナーパーティーの{流|なが}れと、そこで{使|つか}う{表現|ひょうげん}を{学|まな}びます。ドレスコード、{隣|となり}の{席|せき}の{人|ひと}、{歌|うた}やスピーチ、そして{乾杯|かんぱい}のしかたです。',
  'B1', words, reading, conv, E)
