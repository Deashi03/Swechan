import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud" och "kristendom" lärs ut först senare på vägen; ordet gudom (ord 6) bär betydelsen i stället.
fix('s.religion.1', defSv='En tro på något som är större än människan, med egna regler, texter och ceremonier.',
    defJa='{人間|にんげん}を{超|こ}えたものへの{信仰|しんこう}と、それに{伴|ともな}う{教|おし}え・きまり・{儀式|ぎしき}をまとめたもの。',
    explanation={'sv': 'En religion ger svar på stora frågor om livet och döden. Till en religion hör ofta viktiga texter, ceremonier och högtider. Islam och judendomen är exempel på religioner.',
                 'ja': '{宗教|しゅうきょう}は{生|せい}と{死|し}についての{大|おお}きな{問|と}いに{答|こた}えを{与|あた}えます。{宗教|しゅうきょう}にはたいてい{大切|たいせつ}な{文書|ぶんしょ}、{儀式|ぎしき}、{祭|まつ}りがあります。イスラム{教|きょう}やユダヤ{教|きょう}は{宗教|しゅうきょう}の{例|れい}です。'})
fix('s.religiös.1', defSv='Som följer en religion och tycker att den är viktig.',
    defJa='{宗教|しゅうきょう}に{従|したが}い、それを{大切|たいせつ}にしている。{信心深|しんじんぶか}い。',
    explanation={'sv': 'Religiös beskriver en människa som följer en religion och lever efter den. Man kan vara mycket eller lite religiös.',
                 'ja': '「religiös」は、{宗教|しゅうきょう}に{従|したが}い、その{教|おし}えにそって{生|い}きている{人|ひと}を{表|あらわ}します。とても{信心深|しんじんぶか}い{人|ひと}も、{少|すこ}しだけの{人|ひと}もいます。'})
fix('s.tro.1', defSv='Det att man tror på det som en religion lär.', defJa='{宗教|しゅうきょう}が{教|おし}えることを{信|しん}じること。')
fix('s.troende.1', defSv='Som har en religiös tro.', defJa='{宗教的|しゅうきょうてき}な{信仰|しんこう}を{持|も}っている。',
    explanation={'sv': 'En troende människa har en religiös tro. Ordet används också som substantiv: en troende, de troende.',
                 'ja': '「troende」な{人|ひと}は{宗教的|しゅうきょうてき}な{信仰|しんこう}を{持|も}っています。「en troende（{信者|しんじゃ}）」「de troende（{信者|しんじゃ}たち）」のように{名詞|めいし}としても{使|つか}います。'})
fix('s.gudom.1', defSv='Något som människor ber till i en religion, och som de tror har stor makt över världen och människorna.',
    defJa='{宗教|しゅうきょう}で{人々|ひとびと}が{祈|いの}り、{世界|せかい}や{人間|にんげん}に{大|おお}きな{力|ちから}を{持|も}つと{信|しん}じられている{存在|そんざい}。{神|かみ}。',
    explanation={'sv': 'Gudom är ett lite formellt ord. Man använder det mest när man talar om religioner i allmänhet, till exempel om en gudom i en gammal religion. Ordet kan användas både om manliga och kvinnliga gudomar.',
                 'ja': '「gudom」は{少|すこ}しかたい{言葉|ことば}で、{宗教|しゅうきょう}について{一般的|いっぱんてき}に{話|はな}すとき、たとえば{古|ふる}い{宗教|しゅうきょう}の{神|かみ}について{主|おも}に{使|つか}います。{男|おとこ}の{神|かみ}にも{女神|めがみ}にも{使|つか}えます。ふだんは「gud（{神|かみ}）」と{言|い}います。'})
fix('s.världsreligion.1', examples=[{'sv': 'Islam är en av de stora världsreligionerna.', 'ja': 'イスラム{教|きょう}は{大|おお}きな{世界宗教|せかいしゅうきょう}の{一|ひと}つです。'}],
    explanation={'sv': 'En världsreligion har troende i många länder. De största världsreligionerna är islam och den religion som bygger på Jesus och Bibeln. Judendomen har färre troende, men den har varit viktig i historien och finns i många länder.',
                 'ja': '{世界宗教|せかいしゅうきょう}は、{多|おお}くの{国|くに}に{信者|しんじゃ}がいる{宗教|しゅうきょう}です。キリスト{教|きょう}とイスラム{教|きょう}がもっとも{大|おお}きな{世界宗教|せかいしゅうきょう}です。ユダヤ{教|きょう}は{信者|しんじゃ}が{少|すく}ないですが、{歴史|れきし}の{中|なか}で{重要|じゅうよう}な{役割|やくわり}を{果|は}たし、{多|おお}くの{国|くに}に{広|ひろ}がっています。'})
fix('s.polyteism.1', defSv='Tron på att det finns många gudomar.', defJa='{多|おお}くの{神|かみ}が{存在|そんざい}すると{信|しん}じること。',
    examples=[{'sv': 'De gamla grekernas religion är ett exempel på polyteism.', 'ja': '{古代|こだい}ギリシャ{人|じん}の{宗教|しゅうきょう}は、{多神教|たしんきょう}の{一例|いちれい}です。'},
              {'sv': 'I polyteism har varje gudom sin egen uppgift.', 'ja': '{多神教|たしんきょう}では、それぞれの{神|かみ}が{自分|じぶん}の{役目|やくめ}を{持|も}っています。'}],
    explanation={'sv': 'Polyteism betyder att man tror på många gudomar. Ofta har varje gudom ansvar för en viss sak, till exempel havet, kriget eller kärleken. Människorna i det gamla Grekland trodde på många gudomar, och det gjorde också människorna i Norden förr i tiden.',
                 'ja': '「polyteism」は、{多|おお}くの{神|かみ}を{信|しん}じることです。それぞれの{神|かみ}が、{海|うみ}、{戦争|せんそう}、{愛|あい}など、{決|き}まったことを{受|う}け{持|も}っていることがよくあります。{古代|こだい}ギリシャの{人々|ひとびと}や、{昔|むかし}の{北欧|ほくおう}の{人々|ひとびと}は、{多|おお}くの{神|かみ}を{信|しん}じていました。{日本|にほん}の「{八百万|やおよろず}の{神|かみ}」も、たくさんの{神|かみ}がいるという{考|かんが}え{方|かた}です。'})
fix('s.monoteism.1', defSv='Tron på att det bara finns en enda gudom.', defJa='{神|かみ}はただ{一|ひと}つだけ{存在|そんざい}すると{信|しん}じること。',
    examples=[{'sv': 'Judendomen och islam bygger på monoteism.', 'ja': 'ユダヤ{教|きょう}とイスラム{教|きょう}は{一神教|いっしんきょう}です。'},
              {'sv': 'Monoteism betyder att man bara tror på en gudom.', 'ja': '{一神教|いっしんきょう}とは、ただ{一|ひと}つの{神|かみ}だけを{信|しん}じることです。'}],
    explanation={'sv': 'Ordet monoteism kommer från grekiska och betyder ungefär tro på en enda gudom. Judendomen, islam och den religion som bygger på Jesus och Bibeln är de största religionerna som bygger på monoteism. De har också delar av sin historia tillsammans. Motsatsen till monoteism är polyteism.',
                 'ja': '「monoteism」はギリシャ{語|ご}から{来|き}た{言葉|ことば}で、「ただ{一|ひと}つの{神|かみ}への{信仰|しんこう}」という{意味|いみ}です。ユダヤ{教|きょう}、キリスト{教|きょう}、イスラム{教|きょう}が{代表的|だいひょうてき}な{一神教|いっしんきょう}で、{歴史|れきし}にも{共通|きょうつう}の{部分|ぶぶん}があります。{反対|はんたい}の{言葉|ことば}は「polyteism（{多神教|たしんきょう}）」です。'})

reading = ('Religion och tro', [
 'En religion ger svar på stora frågor om livet och döden. Till en religion hör ofta viktiga texter, regler, ceremonier och högtider. Många människor tror på en religion, men andra gör det inte.',
 'I många religioner ber människorna till en gudom. Monoteism är tron på att det bara finns en enda gudom. Judendomen och islam bygger på monoteism. Polyteism är tron på många gudomar. Människorna i det gamla Grekland trodde på många gudomar, som hade ansvar för till exempel havet eller kriget.',
 'Några religioner har troende i många länder i världen. De kallas världsreligioner, och islam är ett exempel. Många religioner lär också att människan har en själ, som lever vidare när kroppen dör.',
 'En troende människa kan vara mer eller mindre religiös. En del ber varje dag och försöker leva som religionen lär. Andra ber sällan, men tron är ändå viktig för dem.',
 'Tro är något personligt. I Sverige har alla rätt att ha sin egen tro, och man får också välja att inte tro på någon religion alls. I Japan följer många människor gamla traditioner från flera religioner, men de flesta säger ändå att de inte är religiösa.'],
 [ch('q1', 'detail', 'Vad kallas tron på att det bara finns en enda gudom?', ['Monoteism', 'Polyteism', 'Världsreligion', 'Själ'],
     'Monoteism är tron på att det bara finns en enda gudom.', 'ただ{一|ひと}つの{神|かみ}だけがいると{信|しん}じることを「monoteism（{一神教|いっしんきょう}）」と{言|い}います。'),
  ch('q2', 'detail', 'Vilka trodde på många gudomar, enligt texten?', ['Människorna i det gamla Grekland', 'Alla troende i dag', 'De som följer islam', 'De som följer judendomen'],
     'Människorna i det gamla Grekland trodde på många gudomar, som hade ansvar för till exempel havet eller kriget.', '{古代|こだい}ギリシャの{人々|ひとびと}は、{海|うみ}や{戦争|せんそう}などを{受|う}け{持|も}つ{多|おお}くの{神|かみ}を{信|しん}じていました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Islam har troende i många länder. Det är en …”', ['världsreligion', 'gudom', 'själ', 'polyteism'],
     'De kallas världsreligioner, och islam är ett exempel.', '{多|おお}くの{国|くに}に{信者|しんじゃ}がいる{宗教|しゅうきょう}は「världsreligion（{世界宗教|せかいしゅうきょう}）」です。'),
  tf('q4', 'inference', 'Alla troende människor är lika religiösa.', False,
     'En troende människa kan vara mer eller mindre religiös.', '{信仰|しんこう}を{持|も}つ{人|ひと}でも、{信心深|しんじんぶか}さの{程度|ていど}はさまざまです。'),
  tf('q5', 'inference', 'I Sverige måste alla tro på en religion.', False,
     'I Sverige har alla rätt att ha sin egen tro, och man får också välja att inte tro på någon religion alls.', 'スウェーデンでは、だれもが{自分|じぶん}の{信仰|しんこう}を{持|も}つ{権利|けんり}があり、どの{宗教|しゅうきょう}も{信|しん}じないことも{選|えら}べます。')])
conv = ('Ni pratar om religion och tro i Sverige och i Japan.',
 ['Vilka religioner är vanliga i ditt land?', 'Vad är skillnaden mellan att vara troende och att följa traditioner?',
  'Tror du att människan har en själ? Varför eller varför inte?', 'Varför är det viktigt att alla får ha sin egen tro?'])
gk(119, 'tro-och-overtygelse', 'Tro och övertygelse', '{信仰|しんこう}と{信念|しんねん}',
   'Lär dig tala om religion och tro: skillnaden mellan att tro på en eller många gudomar, vad en världsreligion är och hur personlig tro kan se ut.',
   '{宗教|しゅうきょう}と{信仰|しんこう}について{話|はな}せるようになります。{一|ひと}つの{神|かみ}を{信|しん}じることと{多|おお}くの{神|かみ}を{信|しん}じることの{違|ちが}い、{世界宗教|せかいしゅうきょう}とは{何|なに}か、そして{個人|こじん}の{信仰|しんこう}のさまざまな{形|かたち}を{学|まな}びます。',
   'B1', reading, conv, tags=['religion', 'filosofi'],
   factSources=[('Judendomen, kristendomen och islam är monoteistiska religioner; antikens grekiska religion var polyteistisk.', 'Nationalencyklopedin, ”monoteism”, ”polyteism”', 'aldrig'),
                ('I Sverige är religionsfriheten skyddad i grundlagen (regeringsformen).', 'Regeringsformen 2 kap. 1 §', 'årligen')])
