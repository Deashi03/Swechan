import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.ta-det-lugnt.2', labelSv='lugna sig',
  examples=[{'sv': 'Ta det lugnt, det är ingen fara.', 'ja': '{落|お}ち{着|つ}いて、{大丈夫|だいじょうぶ}だよ。'},
            {'sv': 'Han tog det lugnt fast alla andra var arga.', 'ja': 'ほかのみんなが{怒|おこ}っていても、{彼|かれ}は{落|お}ち{着|つ}いていた。'}],
  explanation={'sv': 'Ta det lugnt! säger man till någon som blir arg, rädd eller stressad, för att få hen att bli lugn igen. Ta det lugnt kan också betyda att man vilar och inte har bråttom, men här handlar det om känslor.',
               'ja': '「Ta det lugnt!」は、{怒|おこ}ったり{怖|こわ}がったりあせったりしている{人|ひと}を{落|お}ち{着|つ}かせるために{言|い}います。「ta det lugnt」は、{休|やす}んでのんびりするという{意味|いみ}もありますが、ここでは{気持|きも}ちについての{意味|いみ}です。'})
# betydelser som flyttas fram till dag 33: exempel och definitioner med ord som eleven redan kan
set_sense('s.det-är-lugnt.1', examples=[{'sv': '– Förlåt att jag glömde boken. – Det är lugnt.', 'ja': '「{本|ほん}を{忘|わす}れてごめん」「{大丈夫|だいじょうぶ}だよ」'}])
set_sense('s.inga-problem.1', examples=[{'sv': '– Kan du hjälpa mig med väskan? – Inga problem!', 'ja': '「かばんを{運|はこ}ぶの{手伝|てつだ}ってくれる？」「いいよ！」'}])
set_sense('s.det-gör-inget.1', defSv='Det man säger när någon säger förlåt för något litet.')
set_sense('s.det-kvittar.1', defSv='Det man säger när man tycker att allt man kan välja är lika bra.',
  explanation={'sv': 'Det kvittar säger man när man inte bryr sig om vad som väljs. Det är vardagligt och betyder samma sak som det spelar ingen roll.',
               'ja': 'どれが{選|えら}ばれても{気|き}にしないときに「det kvittar」と{言|い}います。くだけた{言|い}い{方|かた}で、「det spelar ingen roll（どうでもいい）」と{同|おな}じ{意味|いみ}です。'})

E = [
x('ingen stress', 'phrase', 'A2',
  s('{急|いそ}がなくていいよ', 'Något man säger när någon inte behöver ha bråttom.', '{相手|あいて}が{急|いそ}ぐ{必要|ひつよう}がないときに{言|い}う{言葉|ことば}。', '– Jag kommer tio minuter sent. – Ingen stress!', '「10{分|ぷん}{遅|おく}れるよ」「{急|いそ}がなくていいよ！」', lab='vardagligt', reg=INF,
    ex2=('Ingen stress, du kan svara i morgon.', '{急|いそ}がなくていいよ、{明日|あした}{返事|へんじ}してくれれば。'),
    expl=('Ingen stress säger man när någon är sen eller inte har hunnit med något, och man vill visa att det går bra att vänta. Det låter snällt och lugnt. Ingen fara säger mer att något inte är farligt eller inte är ett problem.',
          '「ingen stress」は、だれかが{遅|おく}れているときや{何|なに}かが{間|ま}に{合|あ}っていないときに、{待|ま}っても{大丈夫|だいじょうぶ}だと{伝|つた}える{言葉|ことば}です。やさしく{落|お}ち{着|つ}いた{感|かん}じがします。「ingen fara」は、{危|あぶ}なくない、{問題|もんだい}ではないという{意味|いみ}が{強|つよ}いです。')),
  inv='SO'),
x('det spelar ingen roll', 'phrase', 'A2',
  s('どうでもいい、{関係|かんけい}ない', 'Något man säger när det inte är viktigt vilket man väljer eller vad som händer.', 'どれを{選|えら}ぶか、{何|なに}が{起|お}きるかが{大事|だいじ}ではないときに{言|い}う{言葉|ことば}。', '– Vill du sitta här eller där? – Det spelar ingen roll.', '「ここに{座|すわ}る？あっち？」「どっちでもいいよ。」',
    ex2=('Det spelar ingen roll om du är sen.', '{遅|おく}れても{関係|かんけい}ないよ。'),
    expl=('Det spelar ingen roll betyder att något inte är viktigt. Med om efter säger man att något inte ändrar något: det spelar ingen roll om det regnar. Det passar både med vänner och i mer formella samtal.',
          '「det spelar ingen roll」は、{何|なに}かが{大事|だいじ}ではないという{意味|いみ}です。{後|あと}に「om」を{続|つづ}けると、それで{何|なに}も{変|か}わらないことを{表|あらわ}します（det spelar ingen roll om det regnar＝{雨|あめ}が{降|ふ}っても{関係|かんけい}ない）。{友|とも}だちとの{会話|かいわ}でも、あらたまった{場面|ばめん}でも{使|つか}えます。')),
  inv='SO'),
x('glöm det', 'phrase', 'A2',
  s('{忘|わす}れて、もういいよ', 'Något man säger när man inte vill att den andra ska tänka mer på något.', 'もうそのことを{気|き}にしてほしくないときに{言|い}う{言葉|ことば}。', '– Vad sa du? – Ingenting, glöm det.', '「{何|なん}て{言|い}ったの？」「なんでもない、もういいよ。」', lab='vardagligt', reg=INF, order=1,
    ex2=('Glöm det, det var inget viktigt.', '{忘|わす}れて、{大|たい}したことじゃないから。'),
    expl=('Glöm det säger man när något inte är viktigt längre: en fråga man inte vill säga en gång till, en sak som en vän vill betala tillbaka. Det låter lugnt och snällt. Med en hård röst kan det i stället betyda absolut inte.',
          '「glöm det」は、もう{大事|だいじ}ではないことに{使|つか}います。たとえば、くり{返|かえ}したくない{質問|しつもん}や、{友|とも}だちが{返|かえ}そうとしているお{金|かね}などです。{落|お}ち{着|つ}いた、やさしい{感|かん}じがします。きつい{声|こえ}で{言|い}うと、「{絶対|ぜったい}だめ」という{意味|いみ}になることもあります。')),
  s('{絶対|ぜったい}だめ、ありえない', 'Ett hårt nej: det kommer aldrig att hända.', 'きつい「いいえ」：そんなことは{絶対|ぜったい}にない。', 'Ska jag låna ut min bil till honom? Glöm det!', '{彼|かれ}に{車|くるま}を{貸|か}す？ありえない！', lab='hårt nej', reg=INF, order=2, lv='B1'),
  inv='SO'),
x('det löser sig', 'phrase', 'B1',
  s('なんとかなるよ', 'Något man säger för att någon ska må bättre: problemet kommer att gå bort.', '{相手|あいて}をなぐさめるときに{言|い}う：{問題|もんだい}はなくなるよ。', 'Var inte orolig, det löser sig.', '{心配|しんぱい}しないで、なんとかなるよ。',
    ex2=('Det löste sig till slut, och vi hittade en lägenhet.', '{最後|さいご}にはなんとかなって、アパートが{見|み}つかった。'),
    expl=('Det löser sig säger man till en vän som är orolig för ett problem, till exempel ett prov eller en bostad. Det betyder att det kommer att bli bra, även om man inte vet hur än. Om något som redan har hänt säger man det löste sig.',
          '「det löser sig」は、テストや{住|す}まいなどの{問題|もんだい}を{心配|しんぱい}している{友|とも}だちに{言|い}います。どうなるかはまだわからなくても、きっとうまくいくという{意味|いみ}です。{過去形|かこけい}では「det löste sig（なんとかなった）」と{言|い}います。')),
  inv='SO'),
x('inte hela världen', 'phrase', 'B1',
  s('{大|たい}したことじゃない', 'Något man säger om ett problem som inte är så stort som det känns.', '{感|かん}じるほど{大|おお}きくない{問題|もんだい}について{言|い}う{言葉|ことば}。', 'Bussen gick utan dig, men det är inte hela världen.', 'バスに{乗|の}り{遅|おく}れたけど、{大|たい}したことじゃないよ。',
    ex2=('Det är inte hela världen om vi kommer lite sent.', '{少|すこ}し{遅|おく}れても{大|たい}したことじゃない。'),
    expl=('Det är inte hela världen säger man för att hjälpa någon som tycker att ett problem är jättestort. Man menar att livet går vidare. Det spelar ingen roll säger att något inte är viktigt alls, men inte hela världen säger att det är tråkigt men inte farligt.',
          '「det är inte hela världen」は、{問題|もんだい}をとても{大|おお}きく{感|かん}じている{人|ひと}をなぐさめるときに{言|い}います。{人生|じんせい}はそのまま{続|つづ}いていくという{意味|いみ}です。「det spelar ingen roll」はまったく{大事|だいじ}ではないという{意味|いみ}ですが、「inte hela världen」は、{残念|ざんねん}だけれど{大変|たいへん}なことではないという{意味|いみ}です。')),
  inv='SO'),
]
words = ['s.det-är-lugnt.1', 's.inga-problem.1', 's.det-gör-inget.1', 's.ingen-stress.1', 's.ta-det-lugnt.2', 's.det-spelar-ingen-roll.1', 's.glöm-det.1', 's.det-löser-sig.1', 's.inte-hela-världen.1', 's.det-kvittar.1']
reading = ('Ingen fara', [
 'Yuki ska träffa Ali vid skolan klockan tre, men bussen är sen. Hon skriver: ”Förlåt, jag kommer tio minuter sent!” Ali svarar: ”Ingen stress! Jag läser så länge.”',
 'När Yuki kommer fram har hon glömt boken som hon skulle ge tillbaka. – Nej, förlåt! – Det gör inget, säger Ali. Jag behöver den inte i dag.',
 'Sedan ska de äta. – Vill du ha fisk eller kött? frågar Ali. – Det kvittar, säger Yuki. Det spelar ingen roll för mig, jag är bara hungrig.',
 'På kvällen får Yuki ett mejl: hon har inte klarat ett prov. Hon blir ledsen och ringer Ali. – Ta det lugnt, säger han. Det är inte hela världen. Du kan göra provet igen i maj. – Men jag har pluggat så mycket! – Jag vet. Det löser sig, du ska se.',
 'Yuki tackar för hjälpen. – Inga problem, säger Ali. – Och boken? – Glöm det, det är lugnt!'],
 [ch('q1', 'detail', 'Varför kommer Yuki sent till Ali?', ['Bussen är sen', 'Hon har glömt boken', 'Hon pluggar', 'Hon äter'],
     'Yuki ska träffa Ali vid skolan klockan tre, men bussen är sen.', 'バスが{遅|おく}れているからです。'),
  ch('q2', 'usage', 'Vad menar Yuki med ”det kvittar”?', ['Fisk och kött är lika bra', 'Hon vill inte äta', 'Hon vill ha fisk', 'Hon vill ha kött'],
     'Det spelar ingen roll för mig, jag är bara hungrig.', 'どちらでもいいという{意味|いみ}です。'),
  tf('q3', 'inference', 'Ali blir arg när Yuki har glömt boken.', False,
     '– Det gör inget, säger Ali.', 'アリは「{気|き}にしないで」と{言|い}っています。'),
  ch('q4', 'usage', 'Varför säger Ali att det inte är hela världen?', ['Yuki kan göra provet igen', 'Yuki har klarat provet', 'Ali har tappat boken', 'Bussen var sen'],
     'Du kan göra provet igen i maj.', 'ユキは5{月|がつ}にもう{一度|いちど}テストを{受|う}けられます。'),
  tf('q5', 'detail', 'Yuki har pluggat mycket till provet.', True,
     '– Men jag har pluggat så mycket!', 'ユキはたくさん{勉強|べんきょう}したと{言|い}っています。')])
conv = ('En kompis ber om ursäkt eller är orolig för något. Säg att det inte är någon fara.',
 ['Vad säger du när en kompis kommer sent?', 'Vad säger du till en vän som inte har klarat ett prov?', 'Vad är inte hela världen för dig, men stort för andra?', 'Hur säger man ”ingen fara” på japanska, och när?'])
vplan(text=['s.ingen-stress.1', 's.det-spelar-ingen-roll.1', 's.glöm-det.1', 's.det-löser-sig.1', 's.inte-hela-världen.1'], anim=['s.ta-det-lugnt.2'])
kmod('lugnt-och-ingen-fara', '{大丈夫|だいじょうぶ}、{気|き}にしないで',
     'Lär dig säga att något inte är ett problem, lugna en kompis som är stressad och trösta när något har gått fel.',
     '{何|なに}かが{問題|もんだい}ではないと{伝|つた}えたり、あせっている{友|とも}だちを{落|お}ち{着|つ}かせたり、うまくいかなかったときになぐさめたりできるようになります。',
     'A2', words, reading, conv, E)
