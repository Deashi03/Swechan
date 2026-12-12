import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.campus.1',
 defSv='Området där ett universitet har sina hus. Där finns ofta också restauranger och lugna platser där man kan läsa.',
 defJa='{大学|だいがく}の{建物|たてもの}がある{場所|ばしょ}。レストランや、{静|しず}かに{勉強|べんきょう}できる{場所|ばしょ}もよくある。',
 examples=[{'sv': 'Vi äter lunch på en restaurang på campus.', 'ja': '{私|わたし}たちはキャンパスのレストランで{昼|ひる}ご{飯|はん}を{食|た}べます。'}])
fix('s.fakultet.1',
 examples=[{'sv': 'Hon läser medicin vid den medicinska fakulteten.', 'ja': '{彼女|かのじょ}は{医学部|いがくぶ}で{医学|いがく}を{学|まな}んでいます。'},
           {'sv': 'Fakulteten har många ämnen och över tusen studenter.', 'ja': 'その{学部|がくぶ}には{多|おお}くの{科目|かもく}があり、{学生|がくせい}は{千人|せんにん}を{超|こ}えています。'}],
 explanation={'sv': 'Ett universitet har flera fakulteter, till exempel en medicinsk och en juridisk fakultet. Varje fakultet har flera ämnen. Det liknar en fakultet på ett japanskt universitet, men i Sverige söker man oftast till en utbildning eller en kurs, inte till en fakultet.',
              'ja': '{大学|だいがく}には{医学部|いがくぶ}や{法学部|ほうがくぶ}など、いくつかの「fakultet」があります。それぞれの{学部|がくぶ}にはいくつかの{科目|かもく}があります。{日本|にほん}の{学部|がくぶ}に{似|に}ていますが、スウェーデンでは{学部|がくぶ}ではなく、{課程|かてい}や{科目|かもく}に{出願|しゅつがん}するのがふつうです。'})
fix('s.fakultet.2',
 defSv='Produkten av alla heltal från 1 upp till ett visst tal. Man skriver det så här: 5! = 5 · 4 · 3 · 2 · 1 = 120.',
 defJa='1からある{数|かず}までのすべての{整数|せいすう}を{掛|か}け{合|あ}わせたもの。5! = 5・4・3・2・1 = 120のように{書|か}く。')
fix('s.institution.2', explanation={
 'sv': 'På svenska universitet kallas en del som har hand om ett ämne ofta institution, till exempel institutionen för psykologi. Där har lärarna och forskarna sina rum, och där får studenterna hjälp med sina kurser. Flera institutioner tillsammans bildar en fakultet.',
 'ja': 'スウェーデンの{大学|だいがく}では、ある{科目|かもく}を{担当|たんとう}する{部分|ぶぶん}を「institution」と{呼|よ}ぶことが{多|おお}いです。{例|たと}えば「institutionen för psykologi（{心理学科|しんりがっか}）」です。{教員|きょういん}や{研究者|けんきゅうしゃ}の{部屋|へや}があり、{学生|がくせい}は{授業|じゅぎょう}についての{手助|てだす}けをここで{受|う}けます。いくつかの「institution」が{集|あつ}まって{学部|がくぶ}（fakultet）になります。'})
fix('s.professor.1',
 defSv='En forskare och lärare på den högsta nivån på ett universitet.',
 defJa='{大学|だいがく}でいちばん{上|うえ}の{地位|ちい}にいる{研究者|けんきゅうしゃ}・{教員|きょういん}。')
fix('s.lektor.1',
 defSv='En lärare på ett universitet som har en lång utbildning som forskare och som både lär ut och forskar.',
 defJa='{研究者|けんきゅうしゃ}としての{長|なが}い{教育|きょういく}を{受|う}け、{教|おし}えることと{研究|けんきゅう}の{両方|りょうほう}をする{大学|だいがく}の{教員|きょういん}。',
 examples=[{'sv': 'Lektorn håller i kursen om svensk historia.', 'ja': 'その{講師|こうし}がスウェーデン{史|し}の{授業|じゅぎょう}を{担当|たんとう}しています。'},
           {'sv': 'Efter många år som forskare fick hon jobb som lektor i Umeå.', 'ja': '{何年|なんねん}も{研究者|けんきゅうしゃ}として{働|はたら}いたあと、{彼女|かのじょ}はウメオで{講師|こうし}の{仕事|しごと}に{就|つ}きました。'}],
 explanation={'sv': 'På universitetet är lektor ett vanligt jobb för lärare som har forskat i flera år och har den högsta utbildningen för forskare. En lektor lär ut på kurser och forskar också. En professor har ett högre jobb. Ordet används också för vissa lärare på gymnasiet, men här menar vi universitetet.',
              'ja': '{大学|だいがく}では、「lektor」は{何年|なんねん}も{研究|けんきゅう}をして、{研究者|けんきゅうしゃ}としていちばん{上|うえ}の{教育|きょういく}を{受|う}けた{教員|きょういん}のふつうの{職|しょく}です。{授業|じゅぎょう}を{教|おし}え、{研究|けんきゅう}もします。「professor（{教授|きょうじゅ}）」はそれより{上|うえ}の{職|しょく}です。{高校|こうこう}の{一部|いちぶ}の{教師|きょうし}にも{使|つか}いますが、ここでは{大学|だいがく}の{意味|いみ}です。'})
fix('s.doktorand.1',
 defSv='En person som forskar på ett universitet för att bli doktor, alltså få den högsta utbildningen som forskare.',
 defJa='{博士|はかせ}になるために、つまり{研究者|けんきゅうしゃ}としていちばん{上|うえ}の{教育|きょういく}を{終|お}えるために、{大学|だいがく}で{研究|けんきゅう}している{人|ひと}。',
 explanation={'sv': 'En doktorand studerar för att bli forskare. I Sverige har doktorander ofta jobb på universitetet och får lön, och utbildningen tar oftast fyra år. Doktoranden skriver en stor bok om sin forskning och lär ibland ut på kurser.',
              'ja': '「doktorand」は{博士課程|はくしかてい}で{学|まな}ぶ{人|ひと}です。スウェーデンでは、{大学|だいがく}で{働|はたら}いて{給料|きゅうりょう}をもらうことが{多|おお}く、{期間|きかん}はたいてい4{年|ねん}です。{研究|けんきゅう}について{大|おお}きな{論文|ろんぶん}を{書|か}き、{授業|じゅぎょう}を{教|おし}えることもあります。'})
fix('s.prefekt.1',
 defSv='Den person som är chef för en institution på ett universitet.',
 examples=[{'sv': 'Prefekten bestämmer vilka lärare som har vilka kurser.', 'ja': '{学科長|がっかちょう}が、どの{教員|きょういん}がどの{授業|じゅぎょう}を{担当|たんとう}するかを{決|き}めます。'},
           {'sv': 'Två nya lärare börjar på institutionen till hösten, säger prefekten.', 'ja': '「{秋|あき}から{新|あたら}しい{教員|きょういん}が2{人|ふたり}{学科|がっか}に{来|き}ます」と{学科長|がっかちょう}は{言|い}います。'}],
 explanation={'sv': 'En prefekt är chef för en institution, alltså för ett ämne eller några ämnen. Prefekten har hand om personalen, pengarna och kurserna. I andra länder är en prefekt något annat, men på svenska universitet betyder det just chef för en institution.',
              'ja': '「prefekt」は{学科|がっか}（institution）の{長|ちょう}です。{職員|しょくいん}、お{金|かね}、{授業|じゅぎょう}を{担当|たんとう}します。ほかの{国|くに}では{別|べつ}の{意味|いみ}もありますが、スウェーデンの{大学|だいがく}では{学科|がっか}の{長|ちょう}のことです。'})
reading = ('Hur ett universitet är byggt', [
 'I Sverige kan man fortsätta att studera efter gymnasiet på ett universitet eller en högskola. Ett universitet är oftast större och har fler ämnen. I tidningar kallas båda för lärosäten. Lärosäte är alltså inte ett namn, utan ett ord för alla skolor av den sorten.',
 'Många universitet ligger i en universitetsstad, till exempel Uppsala eller Lund. Där är studenterna en stor del av livet i staden. Universitetets hus ligger ofta tillsammans på ett campus, med rum för lektioner, kontor och restauranger. På campus kan man både läsa, äta och träffa vänner.',
 'Ett universitet är delat i flera fakulteter. En fakultet har flera ämnen som hör ihop, till exempel medicin eller teknik. Varje fakultet består i sin tur av institutioner. En institution har hand om ett eller några ämnen, till exempel institutionen för historia.',
 'På institutionen arbetar lärare och forskare. En professor har den högsta platsen bland dem. En lektor lär ut på kurser och forskar också, men är inte professor. En doktorand forskar för att bli doktor och får ofta lön av universitetet under tiden.',
 'Chef för en institution är en prefekt. Prefekten bestämmer till exempel vilka lärare som har vilka kurser. Sara, som är ny student, träffar sällan prefekten. Men sin lektor och de andra lärarna träffar hon varje vecka.'],
 [ch('q1', 'detail', 'Vad har en fakultet, enligt texten?', ['Flera ämnen som hör ihop', 'Bara ett ämne', 'Bara kontor', 'Inga lärare'],
     'En fakultet har flera ämnen som hör ihop, till exempel medicin eller teknik.', '{学部|がくぶ}には、{関係|かんけい}のあるいくつかの{科目|かもく}があります。'),
  tf('q2', 'detail', 'Lärosäte är namnet på en högskola i Uppsala.', False,
     'Lärosäte är alltså inte ett namn, utan ett ord for alla skolor av den sorten.'.replace(' for ', ' för '),
     '「lärosäte」は{学校|がっこう}の{名前|なまえ}ではなく、{大学|だいがく}などをまとめて{言|い}う{言葉|ことば}です。'),
  ch('q3', 'usage', 'Vem är chef för en institution?', ['En prefekt', 'En doktorand', 'En lektor', 'En student'],
     'Chef för en institution är en prefekt.', '{学科|がっか}（institution）の{長|ちょう}は「prefekt（{学科長|がっかちょう}）」です。'),
  tf('q4', 'inference', 'En doktorand är både student och forskare.', True,
     'En doktorand forskar för att bli doktor och får ofta lön av universitetet under tiden.',
     '{博士課程|はくしかてい}の{学生|がくせい}は、{博士|はかせ}になるために{学|まな}びながら{研究|けんきゅう}もしています。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Vi äter lunch på … i dag.”', ['campus', 'fakultet', 'lärosäte', 'professor'],
     'På campus kan man både läsa, äta och träffa vänner.', 'キャンパスでは{勉強|べんきょう}も{食事|しょくじ}もできます。「på campus」と{言|い}います。')])
conv = ('Ni pratar om universitet i Sverige och i Japan.',
 ['Hur ser ett campus ut i Japan?', 'Vad är skillnaden mellan en lektor och en professor?',
  'Vilken universitetsstad i Sverige skulle du vilja bo i? Varför?', 'Söker man till en fakultet eller till ett program i Japan?'])
gk(7, 'universitet-och-fakultet', 'Universitet och fakultet', '{大学|だいがく}と{学部|がくぶ}',
   'Lär dig hur ett svenskt universitet är byggt, från campus och fakultet till institution, och vilka som arbetar där, från doktorand till prefekt.',
   'スウェーデンの{大学|だいがく}が、キャンパスや{学部|がくぶ}から{学科|がっか}まで、どのようにできているか、そして{博士課程|はくしかてい}の{学生|がくせい}から{学科長|がっかちょう}まで、どんな{人|ひと}が{働|はたら}いているかを{学|まな}びます。',
   'B1', reading, conv, tags=['utbildning', 'universitet'])
