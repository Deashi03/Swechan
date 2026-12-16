import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.handelsfartyg.1', explanation={'sv': 'Ett handelsfartyg är byggt för att ha mycket plats för varor. Förr hade även handelsfartygen ofta kanoner för att kunna försvara sig. I dag är de flesta handelsfartyg mycket stora och kan ha tusentals stora lådor av metall med varor.',
    'ja': '「handelsfartyg」は、{品物|しなもの}をたくさん{積|つ}めるように{作|つく}られた{船|ふね}です。{昔|むかし}は、{商船|しょうせん}も{身|み}を{守|まも}るために{大砲|たいほう}を{積|つ}んでいることがよくありました。{今日|こんにち}の{商船|しょうせん}のほとんどはとても{大|おお}きく、{品物|しなもの}の{入|はい}った{金属|きんぞく}の{大|おお}きな{箱|はこ}を{何千|なんぜん}も{積|つ}むことができます。'})
fix('s.last.1', examples=[{'sv': 'Fartygets last bestod av te och siden.', 'ja': 'その{船|ふね}の{積|つ}み{荷|に}は{茶|ちゃ}と{絹|きぬ}でした。'},
    {'sv': 'Lastbilen tappade en del av lasten på vägen.', 'ja': 'トラックは{途中|とちゅう}で{積|つ}み{荷|に}の{一部|いちぶ}を{落|お}としました。'}])
fix('s.handelskompani.1', explanation={'sv': 'På 1600- och 1700-talet startades handelskompanier i flera länder i Europa, till exempel ett stort handelskompani i Nederländerna år 1602. Många personer gav pengar till handelskompanierna och delade sedan på vinsten. I Sverige fanns ett handelskompani i Göteborg mellan 1731 och 1813. Det hämtade bland annat te och siden från Kina.',
    'ja': '17～18{世紀|せいき}には、ヨーロッパのいくつかの{国|くに}で{貿易会社|ぼうえきがいしゃ}が{作|つく}られました。たとえば1602{年|ねん}にオランダにできた{大|おお}きな{貿易会社|ぼうえきがいしゃ}（{東|ひがし}インド{会社|がいしゃ}）です。{多|おお}くの{人|ひと}が{会社|かいしゃ}にお{金|かね}を{出|だ}し、{利益|りえき}を{分|わ}け{合|あ}いました。スウェーデンには、1731{年|ねん}から1813{年|ねん}までヨーテボリにスウェーデン{東|ひがし}インド{会社|がいしゃ}がありました。{中国|ちゅうごく}から{茶|ちゃ}や{絹|きぬ}などを{運|はこ}んできました。'})
fix('s.upplysningen.1', explanation={'sv': 'Upplysningen är namnet på ett nytt sätt att tänka och en period i Europa under 1700-talet. Ordet kommer från ljus: man ville lysa upp mörkret med kunskap. Det används nästan alltid i bestämd form: under upplysningen, upplysningens idéer.',
    'ja': '「upplysningen」は、1700{年代|ねんだい}のヨーロッパの{新|あたら}しい{考|かんが}え{方|かた}と、その{時代|じだい}の{名前|なまえ}です。「{光|ひかり}」から{来|き}た{言葉|ことば}で、{知識|ちしき}で{暗|くら}やみを{照|て}らそうという{意味|いみ}があります。ほとんどいつも{既知形|きちけい}で、「under upplysningen（{啓蒙|けいもう}{時代|じだい}に）」「upplysningens idéer（{啓蒙|けいもう}{思想|しそう}）」のように{使|つか}います。'})

reading = ('Te, siden och nya tankar', [
 'Under lång tid kom kryddor och siden från Asien till Europa över land. Varorna gick genom många mellanhänder, och varje mellanhand ville få en vinst. Därför var varorna mycket dyra när de kom fram.',
 'På 1600- och 1700-talet började länder i Europa i stället skicka egna handelsfartyg till Asien. Stora handelskompanier fick rätt av staten att handla med ett visst område. Många personer gav pengar till handelskompanierna och delade sedan på vinsten.',
 'Resorna var långa och farliga. Fartygen kunde gå under när det blåste hårt, och på vissa hav fanns det sjörövare som ville ta lasten. Därför hade även handelsfartygen ofta kanoner.',
 'I Sverige fanns ett handelskompani i Göteborg mellan 1731 och 1813. Handelskompaniets fartyg seglade till Kina och kom tillbaka med te, siden och porslin. Importen av porslin blev så stor att fina koppar och tallrikar från Kina blev vanliga i rika hem i Sverige.',
 'Samtidigt kom också nya tankar till Europa. Det var under upplysningen, när många ville att människor skulle använda sitt förnuft. Flera tänkare, som Voltaire i Frankrike, beundrade Kina. De menade att landet styrdes av kloka män som hade studerat länge.',
 ], [
 ch('q1', 'detail', 'Varför var varorna från Asien dyra i Europa?', ['De gick genom många mellanhänder', 'Fartygen var små', 'Kungen tog all vinst', 'Det fanns för lite siden'],
    'Varorna gick genom många mellanhänder, och varje mellanhand ville få en vinst.',
    '{多|おお}くの{仲介者|ちゅうかいしゃ}がそれぞれ{利益|りえき}を{得|え}ようとしたので、{値段|ねだん}が{高|たか}くなりました。'),
 ch('q2', 'usage', 'Vad var ett handelskompani?', ['Ett stort företag som fick rätt att handla med ett område', 'Ett fartyg med kanoner', 'En grupp sjörövare', 'En marknad i Kina'],
    'Stora handelskompanier fick rätt av staten att handla med ett visst område.',
    '{貿易会社|ぼうえきがいしゃ}は、ある{地域|ちいき}と{貿易|ぼうえき}する{権利|けんり}を{国|くに}から{与|あた}えられた{大|おお}きな{会社|かいしゃ}でした。'),
 tf('q3', 'detail', 'Det svenska handelskompaniet fanns i Stockholm.', False,
    'I Sverige fanns ett handelskompani i Göteborg mellan 1731 och 1813.',
    'スウェーデンの{貿易会社|ぼうえきがいしゃ}はヨーテボリにありました。'),
 ch('q4', 'inference', 'Varför hade handelsfartygen kanoner?', ['För att skydda lasten mot sjörövare', 'För att ta andra länders fartyg', 'För att fira när de kom hem', 'För att de var billiga'],
    'Därför hade även handelsfartygen ofta kanoner.',
    '{海賊|かいぞく}が{積|つ}み{荷|に}を{奪|うば}おうとしたので、{商船|しょうせん}も{大砲|たいほう}で{身|み}を{守|まも}る{必要|ひつよう}がありました。'),
 tf('q5', 'inference', 'Upplysningens tänkare såg bara negativt på Kina.', False,
    'Flera tänkare, som Voltaire i Frankrike, beundrade Kina.',
    'ヴォルテールなど{多|おお}くの{思想家|しそうか}は{中国|ちゅうごく}を{高|たか}く{評価|ひょうか}していました。'),
 ])
conv = ('Ni pratar om handel mellan Europa och Asien förr och nu.',
 ['Vilka varor från Asien använder du i din vardag?', 'Varför blir varor dyrare när det finns många mellanhänder?',
  'Hur tror du att det var att arbeta på ett handelsfartyg på 1700-talet?', 'Vilket land har du lärt dig mycket av, och varför?'])
fo(158, 'europas-handelsvagar', 'Europas handelsvägar', 'ヨーロッパの{交易路|こうえきろ}',
   'Lär dig berätta hur handeln med Asien gick till på 1600- och 1700-talet och hur varor och nya tankar kom till Europa och Sverige.',
   '17～18{世紀|せいき}のアジアとの{貿易|ぼうえき}がどのように{行|おこな}われ、{品物|しなもの}と{新|あたら}しい{考|かんが}えがどうヨーロッパやスウェーデンに{届|とど}いたかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'handel'],
   factSources=[('Svenska Ostindiska kompaniet hade sitt säte i Göteborg 1731–1813 och importerade främst te, porslin och siden från Kina; Nederländska Ostindiska kompaniet grundades 1602.', 'Nationalencyklopedin, artiklarna Ostindiska kompaniet och Nederländska ostindiska kompaniet', 'aldrig'),
    ('Voltaire och andra upplysningsfilosofer beundrade Kinas statsstyre och konfucianska ämbetsmän.', 'Encyclopaedia Britannica, Voltaire; Stanford Encyclopedia of Philosophy', 'aldrig')])
