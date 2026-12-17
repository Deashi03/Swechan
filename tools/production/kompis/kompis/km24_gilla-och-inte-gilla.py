import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.gilla.2', defSv='Tycka om något eller någon.', labelSv='vardagligt', register=INF,
  examples=[{'sv': 'Jag gillar glass.', 'ja': 'アイスが{好|す}き。'},
            {'sv': 'Gillar du din nya lärare?', 'ja': '{新|あたら}しい{先生|せんせい}のこと、{気|き}に{入|い}ってる？'}],
  explanation={'sv': 'Gilla betyder tycka om och är mycket vanligt i tal. Det är lite mer vardagligt än tycka om, men passar nästan överallt. Älska är mycket starkare. Gilla betyder också att trycka på en knapp för att visa att man tycker om en bild på nätet.',
               'ja': '「gilla」は「tycka om（{好|す}き）」と{同|おな}じ{意味|いみ}で、{会話|かいわ}でとてもよく{使|つか}います。「tycka om」より{少|すこ}しくだけていますが、ほとんどどこでも{使|つか}えます。「älska」はもっと{強|つよ}い{言|い}い{方|かた}です。ネットの{写真|しゃしん}などに「いいね」を{押|お}すことも「gilla」と{言|い}います。'},
  usageNote={'sv': 'Vardagligt men vanligt överallt.', 'ja': 'くだけた{言葉|ことば}ですが、どこでもよく{使|つか}います。'})
set_sense('s.äcklig.1', examples=[{'sv': 'Den gamla soppan är äcklig.', 'ja': 'その{古|ふる}いスープは{気持|きも}ち{悪|わる}い。'},
                                  {'sv': 'Usch, vad äckligt!', 'ja': 'うわっ、{気持|きも}ち{悪|わる}い！'}],
  explanation={'sv': 'Äcklig säger man om mat, lukt eller saker som får en att inte vilja äta eller röra. Usch, vad äckligt! är ett vanligt sätt att säga det. Inte gott är ett mjukare och artigare sätt att säga att man inte tycker om maten.',
               'ja': '「äcklig」は、{食|た}べたくない、{触|さわ}りたくないと{思|おも}わせる{食|た}べ{物|もの}やにおい、{物|もの}について{言|い}います。「Usch, vad äckligt!（うわっ、{気持|きも}ち{悪|わる}い！）」はよく{使|つか}う{言|い}い{方|かた}です。「inte gott（おいしくない）」のほうが、{料理|りょうり}が{好|す}きではないことを{柔|やわ}らかく、ていねいに{伝|つた}えられます。'})

set_sense('s.fan.1', defSv='En person som tycker väldigt mycket om ett band, ett lag eller en känd person.', defJa='バンドやチーム、{有名人|ゆうめいじん}がとても{好|す}きな{人|ひと}。',
  usageNote={'sv': 'Uttalas som på engelska, och plural är fans. Det fula ordet fan är ett annat ord med ett annat uttal.',
             'ja': '{英語|えいご}のように{発音|はつおん}し、{複数形|ふくすうけい}は「fans」です。ののしり{言葉|ことば}の「fan」は、{発音|はつおん}の{違|ちが}う{別|べつ}の{言葉|ことば}です。'},
  explanation={'sv': 'Fans köper biljetter, kläder och skivor och följer bandet på nätet. Man säger att man är ett fan av någon.',
               'ja': 'ファンはチケットや{服|ふく}、レコードを{買|か}い、ネットでバンドをフォローします。「vara ett fan av någon（{誰|だれ}かのファンだ）」と{言|い}います。'})
set_sense('s.inte-min-grej.1', explanation={'sv': 'Man säger det om något man gör eller en sak som man inte gillar, till exempel dans eller sport. Det är ett lätt och vänligt sätt att säga nej utan att säga något dåligt om saken.',
  'ja': 'ダンスやスポーツなど、{好|す}きではない{活動|かつどう}や{物|もの}について{言|い}います。{相手|あいて}を{批判|ひはん}せずに{断|ことわ}れる、{軽|かる}くて{感|かん}じのよい{言|い}い{方|かた}です。'})

E = [
v('digga', '1 diggar diggade diggat digga', 'B1',
  s('すごく{気|き}に{入|い}る', 'Tycka mycket om något, ofta musik, kläder eller en stil.', '{音楽|おんがく}や{服|ふく}、スタイルなどをとても{気|き}に{入|い}る。', 'Jag diggar verkligen den låten.', 'その{曲|きょく}、ほんとに{好|す}き。', lab='slang', reg=INF,
    note=('Slang, mest bland unga och med vänner.', 'スラングで、おもに{若|わか}い{人|ひと}や{友|とも}だちの{間|あいだ}で{使|つか}います。'),
    ex2=('Hon diggar gamla filmer.', '{彼女|かのじょ}は{古|ふる}い{映画|えいが}が{大好|だいす}きだ。'),
    expl=('Digga kommer från engelskan och betyder ungefär gilla mycket. Man säger det ofta om musik och stil: Jag diggar hans kläder. Det låter glatt och är slang, så det passar inte på jobbet. Gilla är neutralt och fungerar överallt.',
          '「digga」は{英語|えいご}から{来|き}た{言葉|ことば}で、「とても{好|す}き」くらいの{意味|いみ}です。よく{音楽|おんがく}やスタイルについて{言|い}います（Jag diggar hans kläder.＝{彼|かれ}の{服|ふく}、いいね）。{明|あか}るく、{少|すこ}しスラングっぽいので、{職場|しょくば}には{合|あ}いません。「gilla」は{中立的|ちゅうりつてき}で、どこでも{使|つか}えます。')),
  inv=('SO', None, 'Slang, av engelskans dig.')),
v('avsky', '3 avskyr avskydde avskytt avsky', 'B1',
  s('ひどく{嫌|きら}う', 'Inte tycka om något alls; tycka mycket illa om det.', 'まったく{好|す}きではない。ひどく{嫌|きら}う。', 'Jag avskyr när bussen är sen.', 'バスが{遅|おく}れるのは{大嫌|だいきら}い。',
    ex2=('Han avskyr att gå upp tidigt.', '{彼|かれ}は{早起|はやお}きが{大嫌|だいきら}いだ。'),
    expl=('Avsky är det starka motsatsordet till gilla och betyder att man tycker mycket illa om något. Man säger det oftare om saker och vanor än om personer, eftersom det låter hårt. Inte min grej är ett mycket mjukare sätt att säga att man inte gillar något.',
          '「avsky」は「gilla」の{強|つよ}い{反対|はんたい}の{言葉|ことば}で、まったく{我慢|がまん}できないという{意味|いみ}です。{強|つよ}く{聞|き}こえるので、{人|ひと}よりも{物事|ものごと}や{習慣|しゅうかん}について{言|い}うことが{多|おお}いです。「inte min grej」は、{好|す}きではないことをずっと{柔|やわ}らかく{言|い}う{言|い}い{方|かた}です。')),
  inv='SO'),
a('vidrig', 'vidrigt vidriga vidriga vidrigare vidrigast', 'B1',
  s('ひどい、{最悪|さいあく}な', 'Mycket äcklig eller mycket otrevlig.', 'とても{気持|きも}ち{悪|わる}い、またはとても{不快|ふかい}な。', 'Fisken luktade vidrigt.', 'その{魚|さかな}はひどいにおいがした。',
    ex2=('Det var vidrigt att säga så till henne.', '{彼女|かのじょ}にそんなことを{言|い}うなんて、ひどかった。'),
    expl=('Vidrig är starkare än äcklig. Man använder det om mat och lukt, men också om väder och om hur någon beter sig: ett vidrigt skämt. Det låter starkt, så man säger det när något verkligen är dåligt.',
          '「vidrig」は「äcklig」より{強|つよ}い{言葉|ことば}です。{食|た}べ{物|もの}やにおいだけでなく、{天気|てんき}や{人|ひと}のふるまいにも{使|つか}います（ett vidrigt skämt＝ひどい{冗談|じょうだん}）。{強|つよ}く{聞|き}こえるので、{本当|ほんとう}にひどいときに{使|つか}います。')),
  inv='SO'),
a('överskattad', 'överskattat överskattade överskattade', 'B2',
  s('{過大評価|かだいひょうか}された', 'Som folk tycker är bättre än det egentligen är.', '{実際|じっさい}よりもよいと{思|おも}われている。', 'Den filmen är överskattad.', 'あの{映画|えいが}は{過大評価|かだいひょうか}されている。', coll=['en överskattad film', 'helt överskattad'],
    note=('Ofta när man inte håller med om det alla andra tycker.', '{周|まわ}りのみんなの{意見|いけん}に{賛成|さんせい}しないときによく{使|つか}います。'),
    ex2=('Ärligt, sushi är lite överskattat.', '{正直|しょうじき}、{寿司|すし}ってちょっと{過大評価|かだいひょうか}されてると{思|おも}う。'),
    expl=('Överskattad säger man om något som många gillar, när man själv tycker att det inte är så bra: Den restaurangen är överskattad. Det är ett vanligt sätt att inte hålla med. Inte min grej säger bara att man själv inte gillar något, inte att andra tycker för bra om det.',
          '「överskattad」は、みんなが{好|す}きなのに、{自分|じぶん}はそれほどよくないと{思|おも}うものについて{言|い}います（Den restaurangen är överskattad.＝あのレストランは{評判|ひょうばん}ほどではない）。みんなと{違|ちが}う{意見|いけん}を{言|い}うときによく{使|つか}います。「inte min grej」は{自分|じぶん}が{好|す}きではないと{言|い}うだけで、ほかの{人|ひと}の{評価|ひょうか}とは{関係|かんけい}ありません。')),
  inv=('SO', None, 'Perfekt particip av överskatta, lexikaliserat som adjektiv.')),
a('kass', 'kasst kassa kassa kassare kassast', 'B1',
  s('だめな、ひどい', 'Dålig; inte bra alls.', '{悪|わる}い。まったくよくない。', 'Filmen var helt kass.', 'その{映画|えいが}、まったくだめだった。', lab='vardagligt', reg=INF,
    note=('Vardagligt, med vänner. Säg dålig i andra lägen.', '{友|とも}だちとの{会話|かいわ}で{使|つか}う、くだけた{言葉|ことば}です。ほかの{場面|ばめん}では「dålig」と{言|い}います。'),
    ex2=('Jag är kass på att laga mat.', '{私|わたし}、{料理|りょうり}が{下手|へた}なんだ。'),
    expl=('Kass betyder dålig och är vanligt bland vänner: en kass film, ett kasst väder. Man kan också vara kass på något, som hopplös på. Vidrig är mycket starkare och betyder nästan äcklig.',
          '「kass」は「dålig（{悪|わる}い）」という{意味|いみ}で、{友|とも}だちの{間|あいだ}でよく{使|つか}います（en kass film＝だめな{映画|えいが}、ett kasst väder＝ひどい{天気|てんき}）。「kass på något」で「〜が{下手|へた}」という{意味|いみ}にもなります。「vidrig」はずっと{強|つよ}く、「{気持|きも}ち{悪|わる}い」に{近|ちか}い{意味|いみ}です。')),
  inv=('SO', None, 'Vard. adjektiv.')),
]
words = ['s.gilla.2', 's.digga.1', 's.fan.1', 's.favorit.1', 's.inte-min-grej.1', 's.avsky.1', 's.äcklig.1', 's.vidrig.1', 's.överskattad.1', 's.kass.1']
reading = ('En film med monster', [
 'Maja och Per ska se en ny film med monster. – Jag diggar verkligen de här filmerna, säger Maja. Jag är ett stort fan. – Jag gillar dem också, säger Per. Men den förra var lite överskattad, tycker jag. Alla sa att den var fantastisk.',
 'Innan filmen köper de något att dricka. – Vill du ha kaffe? frågar Maja. – Nej tack, kaffe är inte min grej. Jag avskyr kaffe. – Va? Det är min favorit!',
 'Filmen börjar. Efter tjugo minuter säger Per tyst: – Det här är kass. Ljudet är dåligt och historien är tråkig.',
 'Sedan äter ett monster i filmen en stor, grön fisk med händerna. – Usch, vad äckligt! säger Maja. – Vidrigt, säger Per. Jag kan inte titta.',
 'Efter filmen frågar Maja: – Nå, vad tyckte du? – Ärligt? Den var inte så kass ändå. Slutet var bra. – Så du gillar den? – Lite grann, säger Per och skrattar.'],
 [ch('q1', 'detail', 'Vad tycker Per om den förra filmen?', ['Att den var överskattad', 'Att den var hans favorit', 'Att den var vidrig', 'Han har inte sett den'],
     'Men den förra var lite överskattad, tycker jag.', 'ペールは、{前|まえ}の{映画|えいが}は{評判|ひょうばん}ほどではなかったと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad menar Per med ”kaffe är inte min grej”?', ['Han tycker inte om kaffe', 'Han har inget kaffe', 'Kaffet är Majas', 'Han vill ha mer kaffe'],
     '– Nej tack, kaffe är inte min grej.', '「inte min grej」は「{好|す}きではない」という{意味|いみ}です。'),
  ch('q3', 'usage', 'Hur mycket tycker Maja om filmerna när hon säger ”jag diggar”?', ['Mycket', 'Lite grann', 'Inte alls', 'Hon vet inte'],
     '– Jag diggar verkligen de här filmerna, säger Maja.', '「digga」は「とても{好|す}き」という{意味|いみ}です。'),
  tf('q4', 'inference', 'Per ändrar sig lite om filmen i slutet.', True,
     '– Ärligt? Den var inte så kass ändå.', '{最初|さいしょ}は「だめ」と{言|い}っていましたが、{最後|さいご}は「それほど{悪|わる}くない」と{言|い}っています。'),
  ch('q5', 'detail', 'Vad är Majas favorit?', ['Kaffe', 'Fisk', 'Te', 'Vatten'],
     '– Va? Det är min favorit!', 'マヤのお{気|き}に{入|い}りはコーヒーです。')])
conv = ('Du och en kompis pratar om musik, mat och filmer som ni gillar och inte gillar.',
 ['Berätta om något du verkligen gillar, med digga eller favorit.', 'Säg på ett mjukt sätt att något inte passar dig, med inte min grej.', 'Säg att något som alla gillar inte är så bra, med överskattad.', 'När är det bättre att säga dålig än kass?'])
vplan(anim=['s.gilla.2', 's.digga.1', 's.avsky.1'], symbol=['s.vidrig.1', 's.överskattad.1', 's.kass.1'])
kmod('gilla-och-inte-gilla', '{好|す}き・{好|す}きじゃない',
     'Lär dig säga vad du gillar och inte gillar, starkt eller mjukt, och hålla med eller inte när en kompis tycker något.',
     '{好|す}きなもの・{好|す}きではないものを、{強|つよ}く、または{柔|やわ}らかく{言|い}う{言|い}い{方|かた}と、{友|とも}だちの{意見|いけん}に{賛成|さんせい}したり{反対|はんたい}したりする{言|い}い{方|かた}を{学|まな}びます。',
     'B1', words, reading, conv, E)
