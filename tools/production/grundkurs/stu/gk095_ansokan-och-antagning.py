import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.högskoleprov.1',
 defSv='Ett prov som man inte måste skriva, men som man kan skriva för att få en plats på universitetet utan att bara använda sina betyg.',
 defJa='{受|う}けなくてもよいが、{成績|せいせき}だけに{頼|たよ}らずに{大学|だいがく}の{席|せき}を{得|え}るために{受|う}けられる{試験|しけん}。',
 examples=[{'sv': 'Hon skrev högskoleprovet för att komma in på läkarutbildningen.', 'ja': '{彼女|かのじょ}は{医学課程|いがくかてい}に{入|はい}るために{大学入学試験|だいがくにゅうがくしけん}を{受|う}けました。'},
           {'sv': 'Hon gjorde mycket bra ifrån sig på högskoleprovet och kom in på läkarutbildningen.', 'ja': '{彼女|かのじょ}は{大学入学試験|だいがくにゅうがくしけん}でとてもよい{結果|けっか}を{出|だ}し、{医学|いがく}の{課程|かてい}に{入|はい}れました。'}])
fix('s.antagning.1',
 examples=[{'sv': 'Resultatet av antagningen kommer i juli.', 'ja': '{選考|せんこう}の{結果|けっか}は7{月|がつ}に{出|で}ます。'},
           {'sv': 'Efter den första antagningen i april kan man fortfarande ändra sina val.', 'ja': '4{月|がつ}の{最初|さいしょ}の{合否決定|ごうひけってい}のあとでも、まだ{志望|しぼう}を{変|か}えることができます。'}],
 explanation={'sv': 'Antagning är när en skola, ett gymnasium eller en högskola bestämmer vilka sökande som kommer in. Man talar om antagningen till gymnasiet eller till en utbildning. Ordet urval betyder att man väljer ut några bland alla som söker, till exempel efter betyg; antagningen är hela arbetet och beslutet om vem som kommer in. Den som kommer in blir antagen och får ett meddelande om det.',
              'ja': '「antagning（{入学者|にゅうがくしゃ}の{選考|せんこう}）」は、{学校|がっこう}や{高校|こうこう}、{大学|だいがく}が、{出願者|しゅつがんしゃ}のうちだれが{入|はい}れるかを{決|き}めることです。「{高校|こうこう}の{入学選考|にゅうがくせんこう}」や「{課程|かてい}の{入学選考|にゅうがくせんこう}」のように{言|い}います。「urval（{選抜|せんばつ}）」は{成績|せいせき}などで{出願者|しゅつがんしゃ}の{中|なか}から{選|えら}び{出|だ}すことで、antagningは{合否|ごうひ}を{決|き}める{手続|てつづ}き{全体|ぜんたい}とその{決定|けってい}を{指|さ}します。{入|はい}れた{人|ひと}は「antagen（{合格|ごうかく}した）」となり、その{知|し}らせを{受|う}け{取|と}ります。'})
fix('s.bli-antagen.1',
 examples=[{'sv': 'Han blev antagen till utbildningen till läkare i Uppsala.', 'ja': '{彼|かれ}はウプサラの{医学課程|いがくかてい}に{合格|ごうかく}しました。'}],
 usageNote={'sv': 'Man blir antagen till en utbildning eller på en utbildning. Vardagligt säger man också komma in: Jag kom in på utbildningen!',
            'ja': '「bli antagen till / på en utbildning」と{言|い}います。くだけた{言|い}い{方|かた}では「komma in（{入|はい}る）」も{使|つか}います：Jag kom in på utbildningen!（{課程|かてい}に{受|う}かった！）'})
fix('s.reservplats.1', examples=[
 {'sv': 'Jag har reservplats nummer 12 på utbildningen.', 'ja': '{私|わたし}はその{課程|かてい}の{補欠|ほけつ}12{番|ばん}です。'},
 {'sv': 'Efter andra urvalet hade hon flyttat upp till reservplats nummer tre.', 'ja': '2{回目|かいめ}の{選考|せんこう}のあと、{彼女|かのじょ}は{補欠|ほけつ}3{番|ばん}まで{繰|く}り{上|あ}がっていました。'}])
fix('s.studieuppehåll.1',
 examples=[{'sv': 'Hon tog studieuppehåll i ett år för att resa.', 'ja': '{彼女|かのじょ}は{旅行|りょこう}のために1{年間|ねんかん}{休学|きゅうがく}しました。'},
           {'sv': 'Efter studieuppehållet var det svårt att börja studera igen.', 'ja': '{休学|きゅうがく}のあと、また{勉強|べんきょう}を{始|はじ}めるのは{大変|たいへん}でした。'}],
 explanation={'sv': 'På ett utbildningsprogram kan man ansöka om studieuppehåll om man vill göra en paus, till exempel för att jobba, resa eller få barn. Om universitetet säger ja får man behålla sin plats och fortsätta senare. Den som bara slutar utan att ansöka kan förlora sin plats.',
              'ja': '{課程|かてい}の{途中|とちゅう}で、{仕事|しごと}、{旅行|りょこう}、{出産|しゅっさん}などのために{休|やす}みたいときは、「studieuppehåll」を{申請|しんせい}できます。{大学|だいがく}が{認|みと}めれば、{席|せき}を{残|のこ}したまま、あとで{続|つづ}けられます。{申請|しんせい}せずにやめてしまうと、{席|せき}を{失|うしな}うことがあります。'})
reading = ('Från ansökan till plats', [
 'Den som vill studera på ett svenskt universitet skickar en ansökan på nätet. Man kan söka till flera utbildningar samtidigt och skriva i vilken ordning man vill ha dem. Det är viktigt att komma ihåg sista ansökningsdag, för efter den är det oftast för sent.',
 'Om fler söker än det finns platser måste universitetet göra ett urval. Oftast väljer man efter betygen från gymnasiet. Men man kan också skriva högskoleprovet. Det är ett prov som man inte måste skriva, men ett bra resultat kan ge en plats även om betygen är låga.',
 'När antagningen är klar får alla sökande ett antagningsbesked på nätet. Där står om man har blivit antagen, alltså har fått en plats. Den som inte har kommit in kan få en reservplats. Om någon annan tackar nej kan man få platsen, ibland så sent som när terminen börjar.',
 'Ibland vill en student göra en paus. Då kan hon ansöka om studieuppehåll, till exempel för att jobba eller resa. Om universitetet säger ja får hon behålla sin plats och fortsätta senare.',
 'Den som har läst kurser tidigare, till exempel i Japan, kan ansöka om att få tillgodoräkna dem. Då behöver man inte läsa samma sak två gånger.'],
 [ch('q1', 'detail', 'Vad kan en reservplats ge?', ['En plats om någon annan tackar nej', 'Ett nytt högskoleprov', 'Ett studieuppehåll', 'En ny ansökan'],
     'Om någon annan tackar nej kan man få platsen, ibland så sent som när terminen börjar.', 'ほかの{人|ひと}が{辞退|じたい}すれば、{補欠|ほけつ}の{人|ひと}が{席|せき}をもらえます。'),
  tf('q2', 'detail', 'Alla måste skriva högskoleprovet.', False,
     'Det är ett prov som man inte måste skriva, men ett bra resultat kan ge en plats även om betygen är låga.', '{大学入学試験|だいがくにゅうがくしけん}は{受|う}けなくてもかまいません。'),
  ch('q3', 'usage', 'Vilket uttryck passar? ”Jag har kommit in! Jag har …”', ['blivit antagen', 'tagit studieuppehåll', 'fått en reservplats', 'skickat en ansökan'],
     'Där står om man har blivit antagen, alltså har fått en plats.', '{席|せき}をもらうことを「bli antagen（{合格|ごうかく}する）」と{言|い}います。'),
  tf('q4', 'inference', 'En student som har läst en kurs i Japan kanske inte behöver läsa samma kurs i Sverige.', True,
     'Då behöver man inte läsa samma sak två gånger.', '{日本|にほん}の{単位|たんい}が{認定|にんてい}されれば、{同|おな}じ{科目|かもく}をもう{一度|いちど}{学|まな}ぶ{必要|ひつよう}はありません。'),
  ch('q5', 'detail', 'Varför gör universitetet ett urval?', ['Fler söker än det finns platser', 'Alla sökande har låga betyg', 'Ingen har skrivit högskoleprovet', 'Terminen har redan börjat'],
     'Om fler söker än det finns platser måste universitetet göra ett urval.', '{定員|ていいん}より{応募者|おうぼしゃ}が{多|おお}いときに{選抜|せんばつ}をします。')])
conv = ('Ni pratar om hur man söker till universitetet i Sverige och i Japan.',
 ['Hur kommer man in på ett universitet i Japan?', 'Vad tycker du om att man kan skriva högskoleprovet hur många gånger man vill?',
  'Skulle du vilja ta studieuppehåll? Vad skulle du göra då?', 'Vilka kurser skulle du vilja tillgodoräkna dig i Sverige?'])
gk(95, 'ansokan-och-antagning', 'Ansökan och antagning', '{出願|しゅつがん}と{入学選考|にゅうがくせんこう}',
   'Lär dig hur man söker till en utbildning i Sverige, hur universitetet väljer studenter och vad man kan göra om man vill göra en paus eller redan har läst kurser.',
   'スウェーデンで{教育課程|きょういくかてい}にどのように{出願|しゅつがん}するか、{大学|だいがく}がどのように{学生|がくせい}を{選|えら}ぶか、そして{休|やす}みたいときや、すでに{科目|かもく}を{学|まな}んでいるときにどうすればよいかを{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'universitet'])
