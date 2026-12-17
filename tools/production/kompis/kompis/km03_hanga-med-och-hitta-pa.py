import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.hänga.3', labelSv='umgås', register=INF,
  explanation={'sv': 'Hänga betyder här att vara med vänner utan någon plan: vi hängde hemma hos Sara. Det är ett vardagligt ord som unga använder mycket. Träffas säger bara att man kommer till samma plats, men hänga säger att man tar det lugnt tillsammans en lång stund.',
               'ja': 'ここでの「hänga」は、{特|とく}に{予定|よてい}もなく{友|とも}だちと{一緒|いっしょ}に{過|す}ごすことです（vi hängde hemma hos Sara＝サラの{家|いえ}でだらだら{過|す}ごした）。{若|わか}い{人|ひと}がよく{使|つか}うくだけた{言葉|ことば}です。「träffas」は{同|おな}じ{場所|ばしょ}に{集|あつ}まることだけを{言|い}いますが、「hänga」は{長|なが}い{時間|じかん}、のんびり{一緒|いっしょ}にいることを{表|あらわ}します。'},
  usageNote={'sv': 'Säg det till vänner. I ett mejl till läraren skriver man träffas eller vara tillsammans.', 'ja': '{友|とも}だちに{使|つか}います。{先生|せんせい}へのメールでは「träffas」などを{使|つか}います。'},
  examples=[{'sv': 'Vi hängde hemma hos en kompis hela kvällen.', 'ja': '{友|とも}だちの{家|いえ}で{一晩中|ひとばんじゅう}ぶらぶらしていた。'},
            {'sv': 'Vill du hänga med oss efter skolan?', 'ja': '{放課後|ほうかご}、{一緒|いっしょ}に{遊|あそ}ばない？'}])
set_sense('s.gå-ut.3', explanation={'sv': 'Gå ut betyder här att man går till en restaurang, en bar eller en klubb på kvällen för att ha roligt. Man säger ofta gå ut och äta eller gå ut på lördag. Gå ut kan också bara betyda att man lämnar huset, så det är sammanhanget som visar vad man menar.',
  'ja': 'ここでの「gå ut」は、{夜|よる}にレストランやバー、クラブに{遊|あそ}びに{行|い}くことです。「gå ut och äta（{外食|がいしょく}する）」や「gå ut på lördag（{土曜日|どようび}に{遊|あそ}びに{行|い}く）」のように{言|い}います。「gå ut」は{単|たん}に{家|いえ}から{外|そと}に{出|で}るという{意味|いみ}もあるので、どちらの{意味|いみ}かは{前後|ぜんご}の{文脈|ぶんみゃく}でわかります。'},
  examples=[{'sv': 'Ska vi gå ut och äta i kväll?', 'ja': '{今夜|こんや}、{外|そと}で{食事|しょくじ}しない？'},
            {'sv': 'Vi gick ut på lördagen och kom hem sent.', 'ja': '{土曜日|どようび}に{遊|あそ}びに{出|で}かけて、{遅|おそ}く{帰|かえ}ってきた。'}])
set_sense('s.pigg.2', register=INF,
  explanation={'sv': 'Är man pigg på något vill man gärna göra det: Är du pigg på bio? Det är ett trevligt och vardagligt sätt att fråga om någon vill följa med. Pigg utan på betyder att man inte är trött.',
               'ja': '「pigg på …」は、それをしたい{気持|きも}ちがあるという{意味|いみ}です（Är du pigg på bio?＝{映画|えいが}に{行|い}く{気|き}ある？）。{一緒|いっしょ}に{行|い}きたいかを{聞|き}く、{親|した}しみのあるくだけた{言|い}い{方|かた}です。「på」がない「pigg」は「{疲|つか}れていない」という{意味|いみ}です。'},
  examples=[{'sv': 'Är du pigg på att gå på bio?', 'ja': '{映画|えいが}に{行|い}く{気|き}ある？'},
            {'sv': 'Jag är inte så pigg på att gå ut i kväll.', 'ja': '{今夜|こんや}はあまり{出|で}かける{気分|きぶん}じゃないな。'}])

# andra betydelser av samma uppslagsord: skrivna med ord som eleven redan kan på dag 13
set_sense('s.hänga.1', defSv='Sätta upp något så att det inte står eller ligger, till exempel en bild på väggen eller kläder ute så att de blir torra.',
  examples=[{'sv': 'Hon hänger kläderna på balkongen.', 'ja': '{彼女|かのじょ}はベランダに{服|ふく}を{干|ほ}します。'}, {'sv': 'Bilden hänger på väggen.', 'ja': '{絵|え}が{壁|かべ}に{掛|か}かっています。'}])
set_sense('s.vara-med.2', examples=[{'sv': 'Jag var med när de vann matchen.', 'ja': '{彼|かれ}らが{試合|しあい}に{勝|か}ったとき、{私|わたし}はその{場|ば}にいました。'}])
set_sense('s.gå-ut.1', examples=[{'sv': 'Kortet går ut i maj.', 'ja': 'カードの{期限|きげん}は5{月|がつ}に{切|き}れます。'}])

E = [
x('ha tid', 'phrase', 'A1',
  s('{時間|じかん}がある', 'Kunna göra något, för att man inte har något annat att göra just då.', 'ほかに{用事|ようじ}がなく、{何|なに}かをすることができる。',
    'Har du tid i kväll?', '{今夜|こんや}、{時間|じかん}ある？',
    ex2=('Jag har inte tid i dag, men i morgon går bra.', '{今日|きょう}は{時間|じかん}がないけど、{明日|あした}なら{大丈夫|だいじょうぶ}。'),
    expl=('Har du tid? är det vanliga sättet att fråga om någon kan träffas eller hjälpa till. Med för eller att efter säger man vad det gäller: ha tid för en kopp kaffe, ha tid att plugga. Hinna säger att man klarar något innan tiden är slut.',
          '「Har du tid?」は、{会|あ}えるか、{手伝|てつだ}えるかをたずねるふつうの{言|い}い{方|かた}です。{後|あと}に「för」や「att」をつけて{何|なん}のための{時間|じかん}かを{言|い}います（ha tid för en kopp kaffe＝コーヒーを{飲|の}む{時間|じかん}がある、ha tid att plugga＝{勉強|べんきょう}する{時間|じかん}がある）。「hinna」は、{時間|じかん}が{終|お}わる{前|まえ}に{何|なに}かをやり{終|お}えられるという{意味|いみ}です。')),
  inv='SO'),
x('ska vi', 'phrase', 'A1',
  s('〜しようか？', 'Används när man föreslår att man ska göra något tillsammans.', '{一緒|いっしょ}に{何|なに}かをしようと{提案|ていあん}するときに{使|つか}う。',
    'Ska vi gå på bio i kväll?', '{今夜|こんや}、{映画|えいが}に{行|い}こうか？',
    ex2=('Ska vi ses klockan sex?', '6{時|じ}に{会|あ}おうか？'),
    expl=('Ska vi …? är ett trevligt förslag: man frågar om den andra vill göra något tillsammans med en. Svaret är ofta gärna eller ja, det gör vi. Vill du …? frågar bara vad den andra vill, och man säger inte att man själv ska vara med.',
          '「Ska vi …?」は{感|かん}じのいい{提案|ていあん}で、{相手|あいて}が{自分|じぶん}と{一緒|いっしょ}に{何|なに}かをしたいかをたずねます。{答|こた}えはよく「gärna（ぜひ）」や「ja, det gör vi（うん、そうしよう）」です。「Vill du …?」は{相手|あいて}の{希望|きぼう}を{聞|き}くだけで、{自分|じぶん}も{一緒|いっしょ}にするとは{言|い}っていません。')),
  inv='SO'),
]
words = ['s.hänga.3', 's.vara-med.1', 's.hitta-på.1', 's.ses.1', 's.träffas.1', 's.ha-tid.1', 's.ska-vi.1', 's.bjuda-in.1', 's.gå-ut.3', 's.pigg.2']
reading = ('Vad ska vi hitta på?', [
 'Det är fredag eftermiddag. Johan skriver till sina vänner: ”Är det någon som har tid i kväll? Jag vill gå ut och äta.” Sara svarar direkt: ”Jag är pigg på det! Var ska vi träffas?”',
 'Kenji läser meddelandet på bussen. Han är trött efter en lång vecka och vill helst bara hänga hemma. Men Johan skriver igen: ”Kenji, du måste vara med! Vi har inte setts på länge.”',
 '”Okej, jag kommer”, svarar Kenji. ”Ska vi ses utanför restaurangen klockan sju?” Sara skriver: ”Bra, då säger vi det.”',
 'På restaurangen pratar de om helgen. – Vad ska vi hitta på i morgon? frågar Sara. – Min kusin har bjudit in mig till en fest, säger Johan. Ni kan följa med.',
 '– Ska vi hänga hos mig först? säger Kenji. Då kan vi äta och se en film, och sedan gå till festen. Alla tycker att det låter bra. Sara vill bara ha tid att plugga lite på söndag.'],
 [ch('q1', 'detail', 'Vad vill Johan göra på fredag kväll?', ['Gå ut och äta', 'Se en film', 'Gå på fest', 'Plugga'],
     'Jag vill gå ut och äta.', 'ヨハンは{外食|がいしょく}したいと{書|か}いています。'),
  tf('q2', 'inference', 'Kenji vill först inte gå ut.', True,
     'Han är trött efter en lång vecka och vill helst bara hänga hemma.', 'ケンジは{疲|つか}れていて、{家|いえ}でのんびりしたいと{思|おも}っています。'),
  ch('q3', 'usage', 'Vad betyder det att Sara är ”pigg på det”?', ['Hon vill gärna följa med', 'Hon är inte trött', 'Hon är sjuk', 'Hon har inte tid'],
     'Jag är pigg på det!', '「pigg på」は「{乗|の}り{気|き}だ」という{意味|いみ}です。'),
  ch('q4', 'detail', 'Var ska de ses på fredag kväll?', ['Utanför restaurangen', 'Hemma hos Kenji', 'På festen', 'Hos Johans kusin'],
     'Ska vi ses utanför restaurangen klockan sju?', 'レストランの{前|まえ}で7{時|じ}に{会|あ}う{約束|やくそく}です。'),
  tf('q5', 'inference', 'På lördag ska de både vara hos Kenji och gå på fest.', True,
     'Då kan vi äta och se en film, och sedan gå till festen.', 'まずケンジの{家|いえ}で{過|す}ごして、そのあとパーティーに{行|い}きます。')])
conv = ('Du och en kompis gör upp planer för helgen.',
 ['Vad gillar du att hitta på med vänner på helgen?', 'Hur frågar du en kompis om hen har tid?', 'Vad gör du hellre: gå ut eller hänga hemma?', 'Hur bjuder man in vänner i Japan?'])
vplan(text=['s.ha-tid.1', 's.ska-vi.1'], anim=['s.hänga.3', 's.gå-ut.3'], symbol=['s.pigg.2'])
kmod('hanga-med-och-hitta-pa', 'いっしょに{遊|あそ}ぼう',
     'Lär dig föreslå något att göra, fråga om en kompis har tid och bestämma var och när ni ska ses.',
     '{何|なに}かをしようと{提案|ていあん}したり、{友|とも}だちに{時間|じかん}があるかを{聞|き}いたり、いつどこで{会|あ}うかを{決|き}めたりできるようになります。',
     'A2', words, reading, conv, E)
