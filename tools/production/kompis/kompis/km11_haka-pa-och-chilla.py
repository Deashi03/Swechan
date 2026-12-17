import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.kolla.2', register=INF,
  examples=[{'sv': 'Ska vi kolla på en film i kväll?', 'ja': '{今夜|こんや}、{映画|えいが}{見|み}ない？'},
            {'sv': 'Kolla, där är Sara!', 'ja': '{見|み}て、サラがいるよ！'}],
  explanation={'sv': 'Kolla på betyder titta på och är mycket vanligt bland unga: kolla på tv, kolla på en match. Kolla! ensamt betyder titta! Titta är lite mer neutralt och passar överallt.',
               'ja': '「kolla på」は「titta på（{見|み}る）」と{同|おな}じ{意味|いみ}で、{若|わか}い{人|ひと}がとてもよく{使|つか}います（kolla på tv＝テレビを{見|み}る、kolla på en match＝{試合|しあい}を{見|み}る）。「Kolla!」だけだと「{見|み}て！」という{意味|いみ}です。「titta」のほうが{少|すこ}しふつうで、どこでも{使|つか}えます。'})

E = [
v('haka på', '1 hakar_på hakade_på hakat_på haka_på', 'B1',
  s('{乗|の}る、（{予定|よてい}に）{加|くわ}わる', 'Följa med på något som andra redan har bestämt.', 'ほかの{人|ひと}がもう{決|き}めたことに{一緒|いっしょ}に{加|くわ}わる。', 'Vi ska gå på bio. Vill du haka på?', '{映画|えいが}に{行|い}くんだけど、{一緒|いっしょ}に{来|く}る？', lab='vardagligt', reg=INF,
    ex2=('Jag hakade på när de gick ut och åt.', 'みんなが{外食|がいしょく}しに{行|い}ったとき、{私|わたし}もついていった。'),
    expl=('Haka på betyder att man följer med i en plan som andra har gjort. Det är vardagligt och låter lätt och glatt: vill du haka på? Följa med betyder samma sak men passar i alla sammanhang. Vara med säger mer att man är en del av gruppen.',
          '「haka på」は、ほかの{人|ひと}が{立|た}てた{予定|よてい}に{一緒|いっしょ}に{加|くわ}わるという{意味|いみ}です。くだけた{言|い}い{方|かた}で、{軽|かる}く{明|あか}るく{聞|き}こえます（vill du haka på?＝{一緒|いっしょ}に{来|く}る？）。「följa med」も{同|おな}じ{意味|いみ}ですが、どんな{場面|ばめん}でも{使|つか}えます。「vara med」はグループの{一員|いちいん}であることを{言|い}います。'),
    note=('Med vänner. I ett mejl skriver man följa med.', '{友|とも}だちとの{会話|かいわ}で{使|つか}います。メールでは「följa med」と{書|か}きます。')),
  inv=('SO', None, 'Partikelverb av haka (vard. följa med).')),
x('vara på', 'phrase', 'B1',
  s('{乗|の}り{気|き}だ、やる{気|き}だ', 'Vilja vara med på något; tycka att det låter roligt.', '{何|なに}かに{加|くわ}わりたい、{楽|たの}しそうだと{思|おも}う。', '– Ska vi gå ut i kväll? – Jag är på!', '「{今夜|こんや}{出|で}かけない？」「{乗|の}った！」', lab='vardagligt', reg=INF,
    ex2=('Är du på en kaffe efter jobbet?', '{仕事|しごと}のあと、コーヒー{飲|の}みに{行|い}く{気|き}ある？'),
    expl=('Jag är på! är ett glatt ja till ett förslag, ungefär som 乗った！ på japanska. Man frågar också är du på? när man vill veta om någon vill följa med. Pigg på betyder nästan samma sak men låter lite lugnare.',
          '「Jag är på!」は{提案|ていあん}へのうれしい「はい」で、{日本語|にほんご}の「{乗|の}った！」に{近|ちか}い{言|い}い{方|かた}です。{一緒|いっしょ}に{来|く}るかを{知|し}りたいときは「är du på?」と{聞|き}きます。「pigg på」もほとんど{同|おな}じ{意味|いみ}ですが、{少|すこ}し{落|お}ち{着|つ}いた{感|かん}じです。'),
    note=('Bara med vänner, mest i tal och chatt.', '{友|とも}だちとだけ、おもに{会話|かいわ}やチャットで{使|つか}います。')),
  inv='SO'),
n('hemmakväll', 'en hemmakvällen hemmakvällar hemmakvällarna', 'A2',
  s('{家|いえ}で{過|す}ごす{夜|よる}', 'En kväll när man stannar hemma och tar det lugnt.', '{家|いえ}にいてのんびり{過|す}ごす{夜|よる}。', 'I kväll blir det en hemmakväll med film.', '{今夜|こんや}は{家|いえ}で{映画|えいが}を{見|み}て{過|す}ごす。',
    ex2=('Efter en lång vecka behöver jag en hemmakväll.', '{長|なが}い{一週間|いっしゅうかん}のあとは、{家|いえ}でのんびりする{夜|よる}が{必要|ひつよう}だ。'),
    expl=('En hemmakväll är en kväll utan planer, ofta med soffa, film och något gott att äta. Man säger det blir en hemmakväll eller jag har en hemmakväll. Motsatsen är att gå ut.',
          '「hemmakväll」は{予定|よてい}のない{夜|よる}のことで、ソファや{映画|えいが}、おいしいものと{一緒|いっしょ}に{過|す}ごすことが{多|おお}いです。「det blir en hemmakväll」や「jag har en hemmakväll」と{言|い}います。{反対|はんたい}は「gå ut（{遊|あそ}びに{出|で}かける）」です。')),
  inv='SO'),
x('ta en öl', 'phrase', 'A2',
  s('ビールを{一杯|いっぱい}{飲|の}む', 'Gå någonstans och dricka en öl tillsammans, ofta för att prata.', '{話|はな}すために、よく{一緒|いっしょ}にどこかでビールを{一杯|いっぱい}{飲|の}む。', 'Ska vi ta en öl efter jobbet?', '{仕事|しごと}のあと、{一杯|いっぱい}{飲|の}みに{行|い}かない？',
    ex2=('Vi tog en öl och pratade om sommaren.', 'ビールを{飲|の}みながら{夏|なつ}のことを{話|はな}した。'),
    expl=('Ta en öl handlar mer om att träffas och prata än om ölen. Man kan säga det även om man dricker något utan alkohol. Ta en fika betyder samma sak men med kaffe och något sött.',
          '「ta en öl」は、ビールよりも{会|あ}って{話|はな}すことが{目的|もくてき}です。アルコールのない{飲|の}み{物|もの}を{飲|の}むときにも{言|い}えます。「ta en fika」も{同|おな}じような{意味|いみ}ですが、コーヒーと{甘|あま}いものです。'),
    note=('Det är okej att säga nej eller ta något annat: jag tar en läsk.', '{断|ことわ}ったり、ほかのものを{頼|たの}んだりしても{大丈夫|だいじょうぶ}です（jag tar en läsk＝ジュースにする）。')),
  inv='SO'),
x('på stan', 'phrase', 'A2',
  s('{街|まち}で、{街|まち}に（{出|で}かけて）', 'I staden, där det finns affärer, restauranger och folk.', 'お{店|みせ}やカフェ、{人|ひと}がいる{街|まち}の{中心|ちゅうしん}で。', 'Vi ses på stan klockan sex.', '6{時|じ}に{街|まち}で{会|あ}おう。', lab='vardagligt', reg=INF,
    ex2=('Hon gick på stan och tittade i affärer.', '{彼女|かのじょ}は{街|まち}に{出|で}てお{店|みせ}を{見|み}て{回|まわ}った。'),
    expl=('På stan betyder i centrum av staden där man bor. Stan är talspråk för staden. Gå på stan betyder ofta att man går runt och tittar i affärer, och ute på stan att man är ute på kvällen.',
          '「på stan」は、{住|す}んでいる{街|まち}の{中心部|ちゅうしんぶ}でという{意味|いみ}です。「stan」は「staden（{街|まち}）」の{話|はな}し{言葉|ことば}です。「gå på stan」は{街|まち}をぶらぶらしてお{店|みせ}を{見|み}ることが{多|おお}く、「ute på stan」は{夜|よる}に{街|まち}に{出|で}ていることを{言|い}います。')),
  inv='SO'),
x('gå en sväng', 'phrase', 'B1',
  s('ちょっと{散歩|さんぽ}する、ひと{回|まわ}りする', 'Gå en kort promenad eller gå någonstans en kort stund.', '{短|みじか}い{散歩|さんぽ}をする、または{少|すこ}しの{間|あいだ}どこかへ{行|い}く。', 'Ska vi gå en sväng i parken?', '{公園|こうえん}をちょっと{散歩|さんぽ}しない？', lab='vardagligt', reg=INF,
    ex2=('Jag går en sväng till affären.', 'ちょっと{店|みせ}まで{行|い}ってくる。'),
    expl=('Gå en sväng betyder en kort och lugn promenad, ofta utan mål: efter maten gick vi en sväng. Med till efter betyder det att man går någonstans snabbt och kommer tillbaka. Ta en promenad är lite mer neutralt.',
          '「gå en sväng」は、{目的|もくてき}のない{短|みじか}くのんびりした{散歩|さんぽ}のことです（efter maten gick vi en sväng＝{食後|しょくご}にちょっと{散歩|さんぽ}した）。「till」をつけると、どこかへさっと{行|い}って{戻|もど}ってくるという{意味|いみ}になります。「ta en promenad」は{少|すこ}しふつうの{言|い}い{方|かた}です。')),
  inv='SO'),
]
words = ['s.umgås.1', 's.kolla.2', 's.chilla.1', 's.haka-på.1', 's.vara-på.1', 's.hemmakväll.1', 's.ta-en-öl.1', 's.spontan.1', 's.på-stan.1', 's.gå-en-sväng.1']
reading = ('En spontan kväll', [
 'Det är fredag, och Kenji har tänkt ha en hemmakväll. Han vill bara chilla i soffan och kolla på en film.',
 'Men klockan sju ringer Johan. – Vi ska ta en öl på stan. Vill du haka på? – Jag vet inte, säger Kenji. Jag är lite trött.',
 '– Kom igen, var lite spontan! säger Johan. Sara och Ali verkar också vara på. Vi har inte umgåtts på länge.',
 'Kenji tänker en stund. Sedan tar han på sig jackan. – Okej, jag är på! Men bara en timme.',
 'På stan tar de en öl och pratar. Efteråt vill alla gå en sväng vid vattnet. Klockan är ett när Kenji kommer hem. – Så mycket för en lugn hemmakväll, tänker han och skrattar.'],
 [ch('q1', 'detail', 'Vad har Kenji först tänkt göra på fredag kväll?', ['Chilla och kolla på en film hemma', 'Gå ut med Johan', 'Plugga', 'Gå en sväng i parken'],
     'Han vill bara chilla i soffan och kolla på en film.', 'ケンジは{家|いえ}でのんびり{映画|えいが}を{見|み}るつもりでした。'),
  ch('q2', 'usage', 'Vad betyder Johans fråga ”Vill du haka på?”', ['Vill du följa med oss?', 'Vill du ringa oss?', 'Vill du stanna hemma?', 'Vill du köpa öl?'],
     'Vill du haka på?', '「{一緒|いっしょ}に{来|く}る？」という{意味|いみ}です。'),
  tf('q3', 'usage', 'När Kenji säger ”jag är på” betyder det att han vill följa med.', True,
     '– Okej, jag är på!', '「{乗|の}った！」という{意味|いみ}です。'),
  ch('q4', 'inference', 'Varför säger Johan ”var lite spontan”?', ['Kenji hade tänkt stanna hemma', 'Kenji vill planera allt', 'Kenji är sjuk', 'Kenji har inga pengar'],
     'Det är fredag, och Kenji har tänkt ha en hemmakväll.', 'ケンジは{家|いえ}で{過|す}ごすつもりだったからです。'),
  tf('q5', 'detail', 'Kenji kommer hem efter en timme.', False,
     'Klockan är ett när Kenji kommer hem.', 'ケンジが{帰|かえ}ったのは{夜中|よなか}の1{時|じ}です。')])
conv = ('En kompis ringer och vill göra något i kväll. Du hade tänkt stanna hemma.',
 ['Vad gör du helst en fredag kväll: hemmakväll eller gå ut?', 'Hur frågar du om en kompis vill haka på?', 'Är du en spontan person? Berätta.', 'Var umgås unga i din stad i Japan?'])
vplan(text=['s.vara-på.1', 's.ta-en-öl.1', 's.på-stan.1', 's.gå-en-sväng.1'], anim=['s.kolla.2', 's.haka-på.1'], image=['s.hemmakväll.1'])
kmod('haka-pa-och-chilla', '{乗|の}った！のんびりしよう',
     'Lär dig prata om att umgås, chilla hemma eller följa med på något spontant, så som unga svenskar säger det.',
     '{友|とも}だちと{過|す}ごすこと、{家|いえ}でのんびりすること、{思|おも}いつきで{何|なに}かに{加|くわ}わることを、スウェーデンの{若|わか}い{人|ひと}のように{話|はな}せるようになります。',
     'B1', words, reading, conv, E)
