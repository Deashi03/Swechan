import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.öppna-sig.1', explanation={'sv': 'Att öppna sig betyder att man berättar om sina djupaste känslor, problem eller tankar för någon annan. Det kräver tillit och kan kännas svårt, särskilt för den som är van vid att klara allt själv. Många mår bättre när de har vågat öppna sig för en vän eller en kurator.', 'ja': '「öppna sig」は、{心|こころ}の{奥|おく}の{気持|きも}ち・{悩|なや}み・{考|かんが}えをほかの{人|ひと}に{話|はな}すことです。{信頼|しんらい}が{必要|ひつよう}で、とくに{何|なん}でも{自分|じぶん}でこなすことに{慣|な}れている{人|ひと}には{難|むずか}しく{感|かん}じられることがあります。{友達|ともだち}やカウンセラーに{心|こころ}を{開|ひら}いたあと、{気持|きも}ちが{楽|らく}になる{人|ひと}は{多|おお}いです。'})
fix('s.stödsamtal.1', defSv='Ett samtal med en kurator eller någon annan som har som jobb att hjälpa en att hantera problem.', defJa='カウンセラーなど、{問題|もんだい}に{対処|たいしょ}できるよう{手助|てだす}けすることを{仕事|しごと}にしている{人|ひと}との{面談|めんだん}。',
    explanation={'sv': 'Ett stödsamtal är ett samtal med en person som har det som jobb, till exempel en kurator, som lyssnar och hjälper en att förstå och hantera det man går igenom. Man kan få stödsamtal via vårdcentralen, skolan eller jobbet. Det är oftast kortare och enklare än en lång behandling.', 'ja': '「stödsamtal」は、カウンセラーなどの{専門家|せんもんか}との{面談|めんだん}で、{話|はなし}を{聞|き}いてもらい、{今|いま}{経験|けいけん}していることを{理解|りかい}し{対処|たいしょ}する{手助|てだす}けをしてもらうものです。{診療所|しんりょうじょ}・{学校|がっこう}・{職場|しょくば}を{通|とお}して{受|う}けられます。{長期|ちょうき}の{治療|ちりょう}より{短|みじか}く{簡単|かんたん}なことが{多|おお}いです。'})
fix('s.terapeut.1', explanation={'sv': 'En terapeut har ofta studerat länge för att kunna hjälpa andra genom samtal. Man träffas ofta en gång i veckan och pratar om det som är svårt.', 'ja': 'terapeut は、{会話|かいわ}を{通|とお}して{人|ひと}を{助|たす}けられるよう、たいてい{長|なが}く{勉強|べんきょう}してきた{人|ひと}です。たいてい{週|しゅう}に1{回|かい}{会|あ}って、つらいことについて{話|はな}します。'})
reading = ('Emil söker hjälp', [
 'Emil har mått dåligt länge. Till slut bestämmer han sig för att söka stöd. Det är inte lätt för honom, eftersom han brukar klara allt själv.',
 'Först pratar han med Max. Max är bra på att lyssna och är en axel att gråta mot. – Det är bra att du vill öppna dig, säger Max. Emil kan prata av sig i flera timmar.',
 'Han vill också anförtro sig åt sin syster Sara. Sara är alltid stöttande och dömer honom aldrig. När Emil får lätta sitt hjärta, känns det bättre.',
 'Läkaren på vårdcentralen föreslår stödsamtal med en terapeut. Emil går i terapi en gång i veckan. Han hittar också en stödgrupp för människor med stress.',
 'En kväll när det är mycket jobbigt ringer han en stödlinje. Kvinnan som svarar är en vänlig medmänniska. – Vi finns här för att stödja dig, säger hon. Emil förstår att det är styrka, inte svaghet, att be om hjälp.'],
 [ch('q1', 'detail', 'Vad bestämmer sig Emil för?', ['Att söka stöd', 'Att byta jobb', 'Att flytta', 'Att resa'],
     'Till slut bestämmer han sig för att söka stöd.', 'エミルは、{支|ささ}えを{求|もと}めることにしました。'),
 tf('q2', 'detail', 'Det är lätt för Emil att be om hjälp.', False,
     'Det är inte lätt för honom, eftersom han brukar klara allt själv.', 'エミルはいつも{何|なん}でも{自分|じぶん}でこなすので、{助|たす}けを{求|もと}めるのは{簡単|かんたん}ではありません。'),
 ch('q3', 'usage', 'Vad menar texten med att Max är en axel att gråta mot?', ['Emil kan få tröst och prata med honom när det är svårt', 'Max har ont i axeln', 'Max gråter ofta', 'Max är Emils läkare'],
     'Max är bra på att lyssna och är en axel att gråta mot.', '「axel att gråta mot（{泣|な}きつける{肩|かた}）」は、つらいときに{慰|なぐさ}めてくれて{頼|たよ}れる{人|ひと}のことです。'),
 ch('q4', 'detail', 'Hur ofta går Emil i terapi?', ['En gång i veckan', 'Varje dag', 'En gång i månaden', 'En gång om året'],
     'Emil går i terapi en gång i veckan.', 'エミルは{週|しゅう}に1{回|かい}セラピーに{通|かよ}います。'),
 tf('q5', 'inference', 'Emil tycker att det är svagt att be om hjälp.', False,
     'Emil förstår att det är styrka, inte svaghet, att be om hjälp.', 'エミルは、{助|たす}けを{求|もと}めるのは{弱|よわ}さではなく{強|つよ}さだとわかります。')])
conv = ('Ni pratar om att söka stöd.',
 ['Vem pratar du med när du mår dåligt?', 'Är det vanligt att gå i terapi i Japan?', 'Är det lätt för dig att öppna dig?', 'Hur kan man stötta en vän som har det svårt?'])
v3(108, 'soka-stod', 'Söka stöd', '{支|ささ}えを{求|もと}める',
   'Lär dig be om hjälp och prata om dina känslor när du har det svårt, och om var man kan få stöd.',
   'つらいときに{助|たす}けを{求|もと}めたり{自分|じぶん}の{気持|きも}ちを{話|はな}したりすること、またどこで{支|ささ}えを{得|え}られるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['stress', 'stöd'])
