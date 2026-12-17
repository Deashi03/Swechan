import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
E = [
x('tack för i kväll', 'phrase', 'A2',
  s('{今夜|こんや}はありがとう', 'Något man säger när man går hem efter en kväll med någon.', 'だれかと{夜|よる}を{過|す}ごして{帰|かえ}るときに{言|い}う{言葉|ことば}。', 'Tack för i kväll, det var jättekul!', '{今夜|こんや}はありがとう、すごく{楽|たの}しかった！',
    ex2=('Tack för i kväll! Vi ses snart igen.', '{今夜|こんや}はありがとう！またすぐ{会|あ}おうね。'),
    expl=('Tack för i kväll säger både den som har bjudit och den som har varit gäst, när kvällen är slut. Svaret är ofta tack själv. Om man träffas igen senare kan man säga tack för senast om samma kväll.',
          '「tack för i kväll」は、{夜|よる}の{集|あつ}まりが{終|お}わったときに、{招|まね}いた{人|ひと}も{招|まね}かれた{人|ひと}も{言|い}います。{答|こた}えはよく「tack själv」です。あとで{会|あ}ったときには、その{夜|よる}のことを「tack för senast」と{言|い}えます。')),
  inv=('SO', None, 'Planens stavning ikväll; SAOL har i kväll (ikväll som variant).')),
x('tack för hjälpen', 'phrase', 'A1',
  s('{手伝|てつだ}ってくれてありがとう', 'Något man säger till någon som har hjälpt en.', '{手伝|てつだ}ってくれた{人|ひと}に{言|い}う{言葉|ことば}。', 'Tack för hjälpen med flytten!', '{引|ひ}っ{越|こ}しを{手伝|てつだ}ってくれてありがとう！',
    ex2=('Tack för hjälpen, nu förstår jag.', '{教|おし}えてくれてありがとう、これでわかったよ。'),
    expl=('Tack för hjälpen passar efter allt från en liten fråga till en hel dag när någon flyttar. Om man lägger till med kan man säga vad det gällde: tack för hjälpen med provet. Svaret är ofta det var så lite eller ingen orsak.',
          '「tack för hjälpen」は、ちょっとした{質問|しつもん}から{一日|いちにち}がかりの{引|ひ}っ{越|こ}しまで、どんな{手伝|てつだ}いのあとにも{使|つか}えます。「med」をつけると{何|なに}の{手伝|てつだ}いかを{言|い}えます（tack för hjälpen med provet＝テストのことで{助|たす}けてくれてありがとう）。{答|こた}えはよく「det var så lite」や「ingen orsak」です。')),
  inv='SO'),
x('tack för det', 'phrase', 'A1',
  s('それはどうも', 'Ett kort tack för något som någon just har sagt eller gett.', 'だれかが{今|いま}{言|い}ったことやくれたものへの{短|みじか}いお{礼|れい}。', '– Du ser glad ut i dag! – Tack för det!', '「{今日|きょう}はうれしそうだね！」「ありがとう！」', order=1,
    ex2=('Här är din bok. – Tack för det.', 'はい、きみの{本|ほん}。「どうも。」'),
    expl=('Tack för det säger man om något som just har hänt: en present, en fin sak någon säger eller en hjälp. Det är kortare än att säga vad man tackar för. Med en sur röst kan det också betyda att man inte alls är glad.',
          '「tack för det」は、プレゼントやほめ{言葉|ことば}、{手伝|てつだ}いなど、{今|いま}あったことへのお{礼|れい}です。{何|なに}に{対|たい}してのお{礼|れい}かを{言|い}うより{短|みじか}い{言|い}い{方|かた}です。{不満|ふまん}そうな{声|こえ}で{言|い}うと、まったくうれしくないという{意味|いみ}にもなります。')),
  s('（{皮肉|ひにく}で）どうもありがとう', 'Används när man inte är glad, för att visa att något var dåligt.', 'うれしくないときに、ひどいことだったと{示|しめ}すために{使|つか}う。', 'Nu regnar det igen. Tack för det!', 'また{雨|あめ}か。どうもありがとうね！', lab='ironiskt', reg=INF, order=2, lv='B1'),
  inv='SO'),
x('tackar', 'interjection', 'A2',
  s('どうも', 'Ett kort och vardagligt tack.', '{短|みじか}くてくだけた「ありがとう」。', '– Här är ditt kaffe. – Tackar!', '「コーヒーどうぞ」「どうも！」', lab='vardagligt', reg=INF,
    ex2=('Tackar, det var snällt av dig.', 'どうも、{親切|しんせつ}にありがとう。'),
    expl=('Tackar betyder samma sak som tack, men låter lite gladare och mer vardagligt. Många säger tackar när de får något i en affär eller av en vän. I ett mejl skriver man hellre tack.',
          '「tackar」は「tack」と{同|おな}じ{意味|いみ}ですが、{少|すこ}し{明|あか}るく{気楽|きらく}に{聞|き}こえます。お{店|みせ}で{何|なに}かを{受|う}け{取|と}ったときや、{友|とも}だちから{何|なに}かをもらったときに「tackar」と{言|い}う{人|ひと}が{多|おお}いです。メールでは「tack」と{書|か}くほうがいいです。')),
  inv=('SO', None, 'Presens av tacka, använt som interjektion.')),
x('jag bjuder', 'phrase', 'A2',
  s('おごるよ', 'Något man säger när man vill betala för de andra.', 'ほかの{人|ひと}の{分|ぶん}も{払|はら}いたいときに{言|い}う{言葉|ことば}。', 'Sätt dig, jag bjuder på kaffe.', '{座|すわ}って、コーヒーおごるよ。',
    ex2=('Det är min födelsedag, så jag bjuder!', '{今日|きょう}は{私|わたし}の{誕生日|たんじょうび}だから、おごるよ！'),
    expl=('Jag bjuder betyder att man betalar för de andra, till exempel för kaffe eller mat. Med på efter säger man vad: jag bjuder på glass. I Sverige är det vanligt att alla betalar för sig, så den som bjuder säger det ofta tydligt.',
          '「jag bjuder」は、コーヒーや{食事|しょくじ}などをほかの{人|ひと}の{分|ぶん}も{払|はら}うという{意味|いみ}です。「på」をつけると{何|なに}をおごるかを{言|い}えます（jag bjuder på glass＝アイスをおごるよ）。スウェーデンではそれぞれが{自分|じぶん}の{分|ぶん}を{払|はら}うのがふつうなので、おごる{人|ひと}ははっきりそう{言|い}うことが{多|おお}いです。')),
  inv='SO'),
x('det var trevligt', 'phrase', 'A1',
  s('{楽|たの}しかったです', 'Något man säger efter att man har träffat någon och tyckt om det.', 'だれかと{会|あ}って、よかったと{思|おも}ったあとに{言|い}う{言葉|ことば}。', 'Tack för maten, det var trevligt!', 'ごちそうさま、{楽|たの}しかった！',
    ex2=('Det var trevligt att träffa dig.', 'お{会|あ}いできてよかったです。'),
    expl=('Det var trevligt är ett snällt sätt att avsluta en träff. Med att efter kan man säga vad som var trevligt: det var trevligt att ses. Det passar både med vänner och med folk man nyss har träffat.',
          '「det var trevligt」は、{会|あ}ったあとを{感|かん}じよくしめくくる{言|い}い{方|かた}です。「att」を{続|つづ}けると、{何|なに}がよかったかを{言|い}えます（det var trevligt att ses＝{会|あ}えてよかった）。{友|とも}だちにも、{会|あ}ったばかりの{人|ひと}にも{使|つか}えます。')),
  inv='SO'),
]
words = ['s.tack-för-i-kväll.1', 's.tack-för-hjälpen.1', 's.tack-för-det.1', 's.tackar.1', 's.tack-själv.1', 's.det-var-så-lite.1', 's.ingen-orsak.1', 's.inget-att-tacka-för.1', 's.jag-bjuder.1', 's.det-var-trevligt.1']
reading = ('Tack för i kväll!', [
 'Kenji har bjudit hem sina vänner på japansk mat. Han har lagat fisk och soppa och gjort en sallad. Efteråt hjälper Johan honom att diska. – Tack för hjälpen! säger Kenji. – Det var så lite, svarar Johan.',
 'Sara har tagit med en stor kaka. – Tack för det, den ser jättegod ut! säger Kenji. – Ingen orsak, säger Sara. Det var min tur.',
 'Sent på kvällen går alla hem. – Tack för i kväll, Kenji! säger Ali. Det var trevligt. – Tack själv! säger Kenji. Kul att ni kom.',
 'Veckan efter går de ut och äter. När de ska betala säger Johan: – Jag bjuder i dag. Du lagade ju mat till oss alla. – Tackar! säger Kenji och ler.',
 'På vägen hem tackar Kenji en gång till. – Inget att tacka för, säger Johan. Så gör vänner.'],
 [ch('q1', 'detail', 'Vad har Kenji lagat?', ['Fisk, soppa och en sallad', 'En stor kaka', 'Fisk och potatis', 'Ingenting'],
     'Han har lagat fisk och soppa och gjort en sallad.', 'ケンジは{魚|さかな}とスープ、サラダを{作|つく}りました。'),
  ch('q2', 'usage', 'Vad svarar Johan när Kenji tackar för hjälpen med disken?', ['Det var så lite', 'Tack själv', 'Jag bjuder', 'Tackar'],
     '– Det var så lite, svarar Johan.', 'ヨハンは「どういたしまして」と{答|こた}えます。'),
  tf('q3', 'usage', 'Ali säger ”tack för i kväll” när han kommer till Kenji.', False,
     'Sent på kvällen går alla hem.', '「tack för i kväll」は{帰|かえ}るときに{言|い}います。'),
  ch('q4', 'inference', 'Varför betalar Johan på restaurangen?', ['Kenji lagade mat till dem förra veckan', 'Johan har fått ett nytt jobb', 'Kenji har inga pengar', 'Det är Johans födelsedag'],
     'Du lagade ju mat till oss alla.', 'ケンジが{前|まえ}にみんなに{料理|りょうり}を{作|つく}ってくれたからです。'),
  tf('q5', 'inference', 'Johan tycker att Kenji inte behöver tacka mer.', True,
     '– Inget att tacka för, säger Johan.', 'ヨハンは「お{礼|れい}なんていらないよ」と{言|い}っています。')])
conv = ('Du tackar en kompis för hjälpen, för en kväll eller för att hen bjöd.',
 ['Vad säger du när du går hem från en fest hos en vän?', 'Vad svarar du när någon tackar dig?', 'Vem betalar när vänner äter ute i Japan? Och i Sverige?', 'När sa du senast jag bjuder?'])
vplan(text=['s.tack-för-i-kväll.1', 's.tack-för-hjälpen.1', 's.tack-för-det.1', 's.tackar.1', 's.jag-bjuder.1', 's.det-var-trevligt.1'])
kmod('tack-for-senast', 'この{間|あいだ}はありがとう',
     'Lär dig tacka en kompis för hjälp, mat eller en trevlig kväll, svara när någon tackar dig och säga att du bjuder.',
     '{手伝|てつだ}いや{食事|しょくじ}、{楽|たの}しい{夜|よる}について{友|とも}だちにお{礼|れい}を{言|い}い、お{礼|れい}を{言|い}われたときに{答|こた}え、「おごるよ」と{言|い}えるようになります。',
     'A2', words, reading, conv, E)
