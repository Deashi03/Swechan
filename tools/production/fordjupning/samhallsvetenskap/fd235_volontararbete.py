import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.frivilligorganisation.1', examples=[
 {'sv': 'Efter stormen hjälpte flera frivilligorganisationer till i byn.', 'ja': '{嵐|あらし}のあと、いくつものボランティア{団体|だんたい}が{村|むら}で{手伝|てつだ}いました。'},
 {'sv': 'Han arbetar utan lön i en frivilligorganisation som hjälper hemlösa.', 'ja': '{彼|かれ}は、ホームレスを{支援|しえん}するボランティア{団体|だんたい}で{無給|むきゅう}で{活動|かつどう}しています。'}],
 explanation={
 'sv': 'En frivilligorganisation bygger på att människor vill hjälpa till på sin fritid. Den kan arbeta med till exempel hemlösa, äldre, flyktingar, djur eller med hjälp vid olyckor och kriser. Många frivilligorganisationer har några få anställda, men de flesta som gör jobbet är frivilliga utan lön.',
 'ja': '「frivilligorganisation」は、{人々|ひとびと}が{自由|じゆう}な{時間|じかん}に{手伝|てつだ}いたいという{気持|きも}ちで{成|な}り{立|た}っている{団体|だんたい}です。ホームレスの{人|ひと}、{高齢者|こうれいしゃ}、{難民|なんみん}、{動物|どうぶつ}、{事故|じこ}や{危機|きき}のときの{支援|しえん}などに{取|と}り{組|く}みます。{職員|しょくいん}が{少|すこ}しいることも{多|おお}いですが、{実際|じっさい}に{活動|かつどう}するのはほとんどが{無給|むきゅう}のボランティアです。'})
fix('s.ge-av-sin-tid.1', explanation={
 'sv': 'Att ge av sin tid betyder att man låter andra få en del av sin tid, på samma sätt som man kan ge pengar. Uttrycket används ofta om människor som hjälper till frivilligt och om ideellt arbete. Ordet sin ändras efter den som gör det: Jag ger av min tid. Vi ger av vår tid.',
 'ja': '「ge av sin tid」は、お{金|かね}をあげるのと{同|おな}じように、{自分|じぶん}の{時間|じかん}の{一部|いちぶ}をほかの{人|ひと}のために{差|さ}し{出|だ}すことです。ボランティアや{無償|むしょう}の{活動|かつどう}についてよく{使|つか}われます。「sin」は{主語|しゅご}によって{変|か}わります：「Jag ger av min tid」「Vi ger av vår tid」。'})
fix('s.matutdelning.1', explanation={
 'sv': 'Vid en matutdelning får människor med låg inkomst eller utan hem gratis mat, ofta mat som affärer annars skulle slänga. Matutdelningar ordnas av kyrkor och frivilligorganisationer, och det är frivilliga utan lön som hämtar, sorterar och delar ut maten.',
 'ja': '{食料配布|しょくりょうはいふ}では、{収入|しゅうにゅう}の{少|すく}ない{人|ひと}や{家|いえ}のない{人|ひと}が、{無料|むりょう}で{食|た}べ{物|もの}を{受|う}け{取|と}ります。{店|みせ}が{捨|す}ててしまうはずだった{食品|しょくひん}であることもよくあります。{教会|きょうかい}やボランティア{団体|だんたい}が{開|ひら}き、{食品|しょくひん}を{集|あつ}めて{仕分|しわ}けし、{配|くば}るのは{無給|むきゅう}のボランティアです。'})
reading = ('Att hjälpa till utan lön', [
 'I Sverige gör många människor ideellt arbete, alltså arbete utan lön i en förening eller organisation. Det kan vara att träna ett fotbollslag, sjunga i en kör som uppträder på äldreboenden eller hjälpa till vid en olycka. Ett annat ord för samma sak är volontärarbete.',
 'Mycket av arbetet sker i frivilligorganisationer. Där finns ofta några få anställda, men de flesta arbetar oavlönat. En vanlig uppgift är matutdelning. Kyrkor och organisationer hämtar mat som affärer annars skulle slänga, och sedan delar de ut den till människor som inte har råd att köpa mat. I slutet av månaden, när pengarna har tagit slut, kommer ofta fler.',
 'Varför vill människor ge av sin tid? Många säger att de vill göra något meningsfullt. Andra vill träffa nya människor, lära sig svenska eller få erfarenheter som kan hjälpa dem att få ett jobb. Den som inte har tid kan i stället skänka pengar eller kläder.',
 'För föreningarna är det viktigt med ett stort medlemsantal. Fler medlemmar ger mer pengar från avgifter, fler som kan hjälpa till och större möjlighet att påverka. Därför försöker många föreningar värva nya medlemmar, till exempel i skolor, på mässor och på nätet.',
 'Men medlemmar kommer också och går. Den som flyttar eller inte längre har tid begär ofta utträde ur föreningen. Det är vanligt att man skickar ett mejl eller ett brev, och i stadgarna står det hur man ska göra. Många föreningar har i dag svårt att hitta nya ledare, medan fler än förr vill hjälpa till en kort tid utan att bli medlemmar.'],
 [ch('q1', 'detail', 'Vad gör man vid en matutdelning?', ['Delar ut mat till människor som inte har råd', 'Säljer mat billigt', 'Lagar mat för en förening', 'Köper mat till affärer'],
     'Kyrkor och organisationer hämtar mat som affärer annars skulle slänga, och sedan delar de ut den till människor som inte har råd att köpa mat.', '{店|みせ}が{捨|す}てるはずの{食品|しょくひん}を{集|あつ}めて、{食|た}べ{物|もの}を{買|か}えない{人|ひと}に{配|くば}ります。'),
  tf('q2', 'detail', 'I frivilligorganisationer får de flesta lön.', False,
     'Där finns ofta några få anställda, men de flesta arbetar oavlönat.', '{職員|しょくいん}は{少|すこ}しいますが、ほとんどの{人|ひと}は{無給|むきゅう}で{働|はたら}いています。'),
  ch('q3', 'usage', 'Lars vill inte vara medlem i klubben längre och skickar ett mejl. Vad begär han?', ['Utträde', 'Matutdelning', 'Medlemsantal', 'Lön'],
     'Den som flyttar eller inte längre har tid begär ofta utträde ur föreningen.', '{会員|かいいん}をやめることを「utträde」と{言|い}います。'),
  tf('q4', 'inference', 'Den som inte har tid att hjälpa till kan ändå stödja en organisation.', True,
     'Den som inte har tid kan i stället skänka pengar eller kläder.', '{時間|じかん}がない{人|ひと}は、{代|か}わりにお{金|かね}や{服|ふく}を{寄付|きふ}できます。'),
  ch('q5', 'inference', 'Varför vill en förening ha många medlemmar?', ['Det ger mer pengar och större möjlighet att påverka', 'Det gör arbetet oavlönat', 'Det gör att ingen begär utträde', 'Det ger alla lön'],
     'Fler medlemmar ger mer pengar från avgifter, fler som kan hjälpa till och större möjlighet att påverka.', '{会員|かいいん}が{多|おお}いと、{会費|かいひ}が{増|ふ}え、{手伝|てつだ}う{人|ひと}も{増|ふ}え、{影響力|えいきょうりょく}も{大|おお}きくなります。')])
conv = ('Ni pratar om att hjälpa andra utan att få betalt.',
 ['Har du gjort volontärarbete någon gång? Vad gjorde du?', 'Varför tror du att människor vill ge av sin tid?',
  'Är det vanligt med ideellt arbete i Japan? Ge exempel.', 'Vad skulle få dig att gå med i en förening, och vad skulle få dig att gå ur?'])
fd(235, 'volontararbete', 'Volontärarbete', 'ボランティア{活動|かつどう}',
   'Lär dig tala om att hjälpa andra utan lön och förstå varför föreningar behöver medlemmar och frivilliga.',
   '{無給|むきゅう}で{人|ひと}を{助|たす}けることについて{話|はな}し、{団体|だんたい}になぜ{会員|かいいん}やボランティアが{必要|ひつよう}なのかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'föreningsliv'])
