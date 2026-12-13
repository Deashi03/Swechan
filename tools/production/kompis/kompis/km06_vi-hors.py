import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

INF = 'informal'
set_sense('s.kramas.1', defSv='Hålla armarna om varandra.')

E = [
x('ha det', 'phrase', 'A2',
  s('じゃあね', 'Ett kort sätt att säga hej då till en vän.', '{友|とも}だちに「じゃあね」と{言|い}う{短|みじか}い{言|い}い{方|かた}。', 'Ha det, vi ses i morgon!', 'じゃあね、また{明日|あした}！', lab='vardagligt', reg=INF,
    ex2=('Okej, ha det då!', 'オッケー、じゃあね！'),
    expl=('Ha det är kort för ha det bra och betyder hej då. Det är vanligt när man går ifrån en kompis eller slutar ett samtal i telefon. Hej då passar till alla, men ha det låter mer vardagligt.',
          '「ha det」は「ha det bra（{元気|げんき}でね）」を{短|みじか}くしたもので、「じゃあね」という{意味|いみ}です。{友|とも}だちと{別|わか}れるときや{電話|でんわ}を{切|き}るときによく{使|つか}います。「hej då」はだれにでも{使|つか}えますが、「ha det」のほうが{気楽|きらく}な{感|かん}じです。'),
    note=('Säg det till vänner och kollegor. Till en lärare säger man hej då eller ha det bra.', '{友|とも}だちや{同僚|どうりょう}に{使|つか}います。{先生|せんせい}には「hej då」や「ha det bra」と{言|い}います。')),
  inv='SO'),
x('ha det gött', 'phrase', 'B1',
  s('{元気|げんき}でね、{楽|たの}しんでね', 'Ett varmt hej då, när man vill att en vän ska ha det skönt och roligt.', '{友|とも}だちに{楽|たの}しく{気持|きも}ちよく{過|す}ごしてほしいときの、{温|あたた}かい「じゃあね」。', 'Ha det gött på semestern!', '{休暇|きゅうか}を{楽|たの}しんでね！', lab='vardagligt', reg=INF,
    ex2=('Ha det gött i helgen, vi hörs på måndag.', 'いい{週末|しゅうまつ}を。{月曜日|げつようび}に{連絡|れんらく}するね。'),
    expl=('Ha det gött betyder ungefär ha det skönt och säger man ofta före en ledighet eller en resa. Många säger det i Göteborg och längre ner i landet, men alla förstår det. Ha det bra passar överallt och är lite mer neutralt.',
          '「ha det gött」は「ha det skönt（のんびり{楽|たの}しんで）」とだいたい{同|おな}じ{意味|いみ}で、{休|やす}みや{旅行|りょこう}の{前|まえ}によく{言|い}います。ヨーテボリやスウェーデン{南部|なんぶ}でよく{使|つか}われますが、だれでもわかります。「ha det bra」はどこでも{使|つか}える、もう{少|すこ}しふつうの{言|い}い{方|かた}です。'),
    note=('Bara med vänner och folk man känner väl.', '{友|とも}だちやよく{知|し}っている{人|ひと}とだけ{使|つか}います。')),
  inv='SO'),
x('sköt om dig', 'phrase', 'B1',
  s('{体|からだ}に{気|き}をつけてね', 'Något man säger när någon är sjuk eller ska resa: ta hand om dig själv.', 'だれかが{病気|びょうき}のときや{旅|たび}に{出|で}るときに{言|い}う：{自分|じぶん}を{大事|だいじ}にしてね。', 'Sköt om dig och bli frisk snart!', '{体|からだ}に{気|き}をつけて、{早|はや}く{良|よ}くなってね！',
    ex2=('Hej då, sköt om dig nu!', 'じゃあね、{体|からだ}を{大事|だいじ}にね！'),
    expl=('Sköt om dig betyder att den andra ska ta hand om sig själv. Det passar extra bra till någon som är sjuk eller trött, men också som ett varmt hej då. Ta hand om dig betyder samma sak.',
          '「sköt om dig」は「{自分|じぶん}を{大事|だいじ}にしてね」という{意味|いみ}です。{病気|びょうき}の{人|ひと}や{疲|つか}れている{人|ひと}に{特|とく}によく{合|あ}いますが、{温|あたた}かい「さようなら」としても{使|つか}えます。「ta hand om dig」も{同|おな}じ{意味|いみ}です。')),
  inv='SO'),
n('puss', 'en pussen pussar pussarna', 'A2',
  s('キス、チュッ', 'När man snabbt sätter munnen mot någons kind eller mun för att visa att man tycker om hen.', '{好|す}きだという{気持|きも}ちを{表|あらわ}すために、{相手|あいて}のほおや{口|くち}にさっと{口|くち}をつけること。', 'Mormor gav mig en puss på kinden.', 'おばあちゃんがほおにチュッとしてくれた。', order=1,
    ex2=('Puss, vi ses snart!', 'チュッ、またすぐ{会|あ}おうね！'),
    expl=('En puss är kort och snäll, till exempel mellan föräldrar och barn eller mellan två som älskar varandra. I meddelanden skriver många puss sist till familj och nära vänner, ungefär som ett hej då med hjärta.',
          '「puss」は{短|みじか}くてやさしいキスで、たとえば{親|おや}と{子|こ}や{恋人|こいびと}どうしでします。メッセージの{最後|さいご}に、{家族|かぞく}や{親|した}しい{友|とも}だちへハートつきの「さようなら」のように「puss」と{書|か}く{人|ひと}も{多|おお}いです。'),
    note=('Puss i ett meddelande passar bara till familj och mycket nära vänner, inte till kollegor.', 'メッセージの「puss」は{家族|かぞく}やとても{親|した}しい{友|とも}だちだけに{使|つか}い、{同僚|どうりょう}には{使|つか}いません。')),
  inv='SO'),
x('hörs', 'interjection', 'B1',
  s('またね（また{連絡|れんらく}するね）', 'Hej då; vi pratar eller skriver snart igen.', 'じゃあね。またすぐ{話|はな}したり{連絡|れんらく}したりしよう。', 'Okej, hörs!', 'オッケー、またね！', lab='vardagligt', reg=INF,
    ex2=('Jag måste gå nu. Hörs i morgon!', 'もう{行|い}かなきゃ。また{明日|あした}{連絡|れんらく}するね！'),
    expl=('Hörs är kort för vi hörs och säger man i slutet av ett samtal i telefon eller i ett meddelande. Det betyder att man ska prata eller skriva igen. Vi ses säger man när man ska träffas, inte bara höras.',
          '「hörs」は「vi hörs（また{連絡|れんらく}しよう）」を{短|みじか}くしたもので、{電話|でんわ}やメッセージの{最後|さいご}に{言|い}います。また{話|はな}したり{書|か}いたりしようという{意味|いみ}です。{会|あ}う{予定|よてい}があるときは「vi ses」と{言|い}います。'),
    note=('Med vänner och kollegor man känner väl.', '{友|とも}だちや、よく{知|し}っている{同僚|どうりょう}と{使|つか}います。')),
  inv=('SO', None, 'Kort för vi hörs (av höras).')),
x('kör hårt', 'phrase', 'B1',
  s('がんばってね、{楽|たの}しんで', 'Något man säger till en vän som ska göra något: gör ditt bästa och ha roligt.', 'これから{何|なに}かをする{友|とも}だちに{言|い}う：がんばって、{楽|たの}しんでね。', 'Har du prov i dag? Kör hårt!', '{今日|きょう}テスト？がんばって！', lab='slang', reg=INF,
    ex2=('Kör hårt på festen i kväll!', '{今夜|こんや}のパーティー、{思|おも}いっきり{楽|たの}しんで！'),
    expl=('Kör hårt säger man när en kompis ska göra något: ett prov, en match, en fest eller en lång resa. Det betyder både ge allt och ha kul. Det är ett ungt och glatt sätt att säga att man hoppas att det går bra.',
          '「kör hårt」は、テストや{試合|しあい}、パーティー、{長|なが}い{旅|たび}など、{友|とも}だちがこれから{何|なに}かをするときに{言|い}います。「{全力|ぜんりょく}を{出|だ}して」と「{楽|たの}しんで」の{両方|りょうほう}の{意味|いみ}があります。うまくいくように{願|ねが}う、{若|わか}くて{元気|げんき}な{言|い}い{方|かた}です。'),
    note=('Bara till vänner, inte till en lärare eller chef.', '{友|とも}だちだけに{使|つか}い、{先生|せんせい}や{上司|じょうし}には{使|つか}いません。')),
  inv='SO'),
]
words = ['s.ses-snart.1', 's.ha-det.1', 's.ha-det-gött.1', 's.sköt-om-dig.1', 's.puss.1', 's.kram.1', 's.kramas.1', 's.höra-av-sig.1', 's.hörs.1', 's.kör-hårt.1']
reading = ('Hej då för den här gången', [
 'Det är sista dagen före sommaren. Sara ska åka till Japan i en månad. Hon träffar sina vänner hemma hos Johan för att säga hej då.',
 'Johan ger henne en stor kram. – Ha det gött i Japan! säger han. Ät mycket god mat. Ali kramas inte så gärna, så han säger bara: – Ha det, Sara! Vi ses snart.',
 'Yuki har ont i halsen. – Sköt om dig, säger Sara till henne. Och hör av dig om du vill att jag ska köpa något i Tokyo! – Kör hårt med japanskan, säger Yuki och skrattar.',
 'På vägen hem ringer Saras mamma. Hon vill veta när Sara ska åka. – Klockan sju i morgon. Jag ringer när jag är framme. Puss!',
 'Sedan skriver Kenji ett meddelande: ”Trevlig resa! Hörs!” Sara svarar med en bild på sin stora väska: ”Hörs! Kram.”'],
 [ch('q1', 'detail', 'Vart ska Sara åka?', ['Till Japan', 'Hem till sin mamma', 'Hem till Johan', 'Till Johan'],
     'Sara ska åka till Japan i en månad.', 'サラは1か{月|げつ}{日本|にほん}に{行|い}きます。'),
  ch('q2', 'usage', 'Varför säger Sara ”sköt om dig” till Yuki?', ['Yuki har ont i halsen', 'Yuki ska resa', 'Yuki har en fest', 'Yuki ska ha prov'],
     'Yuki har ont i halsen.', 'ユキはのどが{痛|いた}いからです。'),
  tf('q3', 'inference', 'Ali tycker inte så mycket om att kramas.', True,
     'Ali kramas inte så gärna, så han säger bara: – Ha det, Sara!', 'アリはハグがあまり{好|す}きではないので、ことばだけで{別|わか}れます。'),
  ch('q4', 'usage', 'Vad betyder ”hörs” i Kenjis meddelande?', ['Vi pratar eller skriver snart igen', 'Jag hör dig inte', 'Ring mig nu', 'Lyssna på musik'],
     'Sedan skriver Kenji ett meddelande: ”Trevlig resa! Hörs!”', '「Hörs!」は「また{連絡|れんらく}するね」という{意味|いみ}です。'),
  tf('q5', 'detail', 'Sara ska ringa sin mamma när hon har kommit fram.', True,
     'Jag ringer när jag är framme.', 'サラは{着|つ}いたら{電話|でんわ}すると{言|い}っています。')])
conv = ('Du säger hej då till en kompis som ska resa bort en tid.',
 ['Hur säger du hej då till en nära vän? Och till en lärare?', 'När kramas man i Sverige? Och i Japan?', 'Vad säger du till en kompis som är sjuk?', 'Hur slutar du ett meddelande till din familj?'])
vplan(text=['s.ha-det.1', 's.ha-det-gött.1', 's.sköt-om-dig.1', 's.hörs.1', 's.kör-hårt.1'], image=['s.puss.1'])
kmod('vi-hors', 'またね',
     'Lär dig säga hej då till vänner på olika sätt, önska dem något gott och lova att höra av dig.',
     '{友|とも}だちにいろいろな{言|い}い{方|かた}で「じゃあね」と{言|い}い、{相手|あいて}によいことを{願|ねが}い、また{連絡|れんらく}すると{約束|やくそく}できるようになります。',
     'A2', words, reading, conv, E)
