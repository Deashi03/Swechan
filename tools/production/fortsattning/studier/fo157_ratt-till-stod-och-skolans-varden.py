import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.värdegrund.1', examples=[{'sv': 'Skolans värdegrund bygger på demokrati och mänskliga rättigheter.', 'ja': '{学校|がっこう}の{基本的価値観|きほんてきかちかん}は、{民主主義|みんしゅしゅぎ}と{人権|じんけん}にもとづいています。'},
    {'sv': 'Företaget har en värdegrund som alla som arbetar där ska följa.', 'ja': 'その{会社|かいしゃ}には、そこで{働|はたら}く{人|ひと}{全員|ぜんいん}が{守|まも}るべき{基本的価値観|きほんてきかちかん}があります。'}])
fix('s.jämställdhet.1', explanation={'sv': 'Jämställdhet betyder att kvinnor och män har samma makt, samma möjligheter och samma ansvar i samhället och hemma. I Sverige pratar man mycket om jämställdhet, till exempel om lika lön och att båda föräldrarna ska vara hemma med barnen. Ordet är vanligt i politiken och i skolan.',
    'ja': '「jämställdhet」は、{社会|しゃかい}でも{家庭|かてい}でも、{女性|じょせい}と{男性|だんせい}が{同|おな}じ{力|ちから}・{機会|きかい}・{責任|せきにん}を{持|も}つことです。スウェーデンでは、{同|おな}じ{給料|きゅうりょう}や、{両親|りょうしん}が{二人|ふたり}とも{子育|こそだ}てのために{家|いえ}にいることなど、{男女平等|だんじょびょうどう}についてよく{話|はな}されます。{政治|せいじ}や{学校|がっこう}でよく{使|つか}われる{言葉|ことば}です。'})

reading = ('Vad skollagen lovar eleverna', [
 'Skollagen är den viktigaste lagen för skolan i Sverige. Den beslutas av riksdagen och gäller för alla skolor, både kommunala skolor och friskolor. Under skollagen finns läroplanen, som regeringen beslutar. Läroplanen beskriver vad eleverna ska lära sig och vilken värdegrund skolan ska stå för.',
 'Värdegrunden säger bland annat att alla människor är lika mycket värda och att skolan ska arbeta för jämställdhet. Flickor och pojkar ska ha samma möjligheter, och ingen elev får behandlas illa. Värdegrunden ska inte bara stå på papper. Lärarna ska visa den i arbetet varje dag.',
 'Skollagen säger också att alla elever har rätt till stöd. En elev som har svårt i ett ämne kan få stödundervisning, alltså extra lektioner med en lärare. Barn som har en funktionsnedsättning som gör att de lär sig långsammare kan gå i anpassad grundskola. Där har man egna mål och en lugnare takt. Barnet börjar bara där om vårdnadshavarna vill det.',
 'Många elever har ett annat modersmål än svenska. De kan läsa svenska som andraspråk i stället för vanlig svenska. Ämnet ger samma behörighet när man söker vidare. Om eleven använder sitt språk hemma varje dag kan hon också få modersmålsundervisning, ofta efter skoltid. En elev som nyss har kommit till Sverige kan dessutom få studiehandledning, där en handledare förklarar ämnena på elevens eget språk.',
 'Till sist har skolan ett ansvar för hur barnen har det utanför skolan. Om lärarna är oroliga för att ett barn inte har det bra hemma, måste skolan göra en orosanmälan till socialtjänsten. En orosanmälan betyder inte att föräldrarna har gjort fel. Den betyder bara att någon vill att socialtjänsten tar reda på hur barnet har det.',
 ], [
 ch('q1', 'detail', 'Vem beslutar om läroplanen?', ['Regeringen', 'Riksdagen', 'Kommunen', 'Rektorn'],
    'Under skollagen finns läroplanen, som regeringen beslutar.',
    '{学習指導要領|がくしゅうしどうようりょう}は{政府|せいふ}が{決|き}めます。'),
 ch('q2', 'usage', 'Vad får en elev som har studiehandledning?', ['Förklaringar av ämnena på sitt eget språk', 'Extra lektioner i svenska', 'Ett eget klassrum', 'Hjälp av socialtjänsten'],
    'En elev som nyss har kommit till Sverige kan dessutom få studiehandledning, där en handledare förklarar ämnena på elevens eget språk.',
    '{指導者|しどうしゃ}が{各教科|かくきょうか}の{内容|ないよう}を{生徒|せいと}{自身|じしん}の{言葉|ことば}で{説明|せつめい}してくれます。'),
 tf('q3', 'detail', 'Svenska som andraspråk ger sämre behörighet än vanlig svenska.', False,
    'Ämnet ger samma behörighet när man söker vidare.',
    '{進学|しんがく}するときは、ふつうのスウェーデン{語|ご}と{同|おな}じ{資格|しかく}になります。'),
 tf('q4', 'inference', 'Skolan kan bestämma att ett barn ska börja i anpassad grundskola, även om föräldrarna inte vill.', False,
    'Barnet börjar bara där om vårdnadshavarna vill det.',
    '{保護者|ほごしゃ}が{望|のぞ}まなければ、{子|こ}どもは{特別支援学校|とくべつしえんがっこう}に{入|はい}りません。'),
 ch('q5', 'usage', 'När gör skolan en orosanmälan?', ['När lärarna är oroliga för hur ett barn har det hemma', 'När en elev har svårt i ett ämne', 'När en elev har ett annat modersmål', 'När föräldrarna vill byta skola'],
    'Om lärarna är oroliga för att ett barn inte har det bra hemma, måste skolan göra en orosanmälan till socialtjänsten.',
    '{子|こ}どもが{家|いえ}でよくない{状態|じょうたい}にあると{先生|せんせい}が{心配|しんぱい}するときです。'),
 ])
conv = ('Ni pratar om vilka rättigheter elever har i skolan.', ['Vilket stöd kunde elever få i skolan där du växte upp?', 'Vad tycker du om att elever kan få undervisning i sitt modersmål?', 'Vilka värden tycker du är viktigast i en skola?', 'Hur arbetade din skola för jämställdhet?'])
fo(157, 'ratt-till-stod-och-skolans-varden', 'Rätt till stöd och skolans värden', '{支援|しえん}を{受|う}ける{権利|けんり}と{学校|がっこう}の{価値観|かちかん}',
   'Du lär dig förklara vad skollagen och läroplanen lovar eleverna: vilka värden skolan ska stå för, vilket stöd en elev kan få, vad elever med ett annat modersmål har rätt till och när skolan måste kontakta socialtjänsten.',
   '{学校教育法|がっこうきょういくほう}と{学習指導要領|がくしゅうしどうようりょう}が{生徒|せいと}に{何|なに}を{約束|やくそく}しているかを{説明|せつめい}できるようになります。{学校|がっこう}が{大切|たいせつ}にする{価値観|かちかん}、{生徒|せいと}が{受|う}けられる{支援|しえん}、{母語|ぼご}がスウェーデン{語|ご}でない{生徒|せいと}の{権利|けんり}、そして{学校|がっこう}が{社会福祉|しゃかいふくし}の{窓口|まどぐち}に{連絡|れんらく}しなければならない{場合|ばあい}がわかります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'stöd'], factSources=[
   ('Skollagen beslutas av riksdagen och gäller för både kommunala och enskilda huvudmän; läroplanerna beslutas av regeringen.', 'Skollagen (2010:800); Skolverket (skolverket.se)', 'årligen'),
   ('Ämnet svenska som andraspråk ger samma behörighet som svenska; modersmålsundervisning ges när språket används dagligen i hemmet, i regel om minst fem elever önskar den; studiehandledning på modersmålet ges vid behov.', 'Skollagen (2010:800) 10 kap. 7 §; skolförordningen (2011:185) 5 kap.', 'årligen'),
   ('Ett barn tas emot i anpassad grundskola bara med vårdnadshavarnas medgivande.', 'Skollagen (2010:800) 7 kap.', 'årligen'),
   ('Skolpersonal är skyldig att genast anmäla till socialtjänsten om de får veta eller misstänker att ett barn far illa.', 'Socialtjänstlagen (2025:400)', 'årligen')])
