import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.eunuck.1', examples=[
    {'sv': 'Eunuckerna fick ibland stor makt vid hovet.', 'ja': '{宦官|かんがん}は、{時|とき}に{宮廷|きゅうてい}で{大|おお}きな{権力|けんりょく}を{持|も}ちました。'},
    {'sv': 'Flera eunucker hjälpte kejsaren att fatta viktiga beslut.', 'ja': '{何人|なんにん}もの{宦官|かんがん}が、{皇帝|こうてい}の{重要|じゅうよう}な{決定|けってい}を{助|たす}けました。'}])
fix('s.lerfigur.1', explanation={'sv': 'En lerfigur är en liten figur av lera som har bränts så att den blir hård. Från Jomonperioden har man hittat många lerfigurer, ofta med stora ögon. Ingen vet säkert vad de användes till, men många forskare tror att de hade med tro att göra, kanske med en önskan om många barn och god mat.',
    'ja': '「lerfigur」は、{粘土|ねんど}で{作|つく}って{焼|や}き{固|かた}めた{小|ちい}さな{人形|にんぎょう}です。{縄文時代|じょうもんじだい}のものとしては、{大|おお}きな{目|め}をした{土偶|どぐう}がたくさん{見|み}つかっています。{何|なに}に{使|つか}われたのかははっきりわかっていませんが、{信仰|しんこう}に{関係|かんけい}があり、たとえば{子|こ}どもや{食|た}べ{物|もの}に{恵|めぐ}まれることを{願|ねが}ったものだと{考|かんが}える{研究者|けんきゅうしゃ}が{多|おお}くいます。'})
reading = ('Kejsarens hov och Japans äldsta tider', [
 'I Kina styrdes landet i mer än 2 000 år av kejsare. Från 1400-talet till 1912 bodde kejsaren i Förbjudna staden i Peking, ett enormt palats med hundratals byggnader. Vanliga människor fick inte gå in där, och det är därför den fick sitt namn.',
 'Vid hovet arbetade tusentals människor. Många av dem var eunucker, män som hade opererats så att de inte kunde få barn. De ansågs säkra att ha nära kejsarens kvinnor, och ibland fick de stor makt. Landet styrdes av ämbetsmän. För att bli ämbetsman måste man klara en svår ämbetsexamen, där man skulle kunna Konfucius texter nästan utantill. Proven fanns i ungefär 1 300 år, ända till 1905.',
 'Nästan alla som styrde var män, men det fanns undantag. Wu Zetian på 600-talet är den enda kvinnan som har styrt Kina som kejsarinna i sitt eget namn.',
 'I Japan började historien på ett annat sätt. Under Jomonperioden, som började för mer än 10 000 år sedan, levde människor av jakt, fiske och växter. De gjorde krukor med ett snörmönster i leran, och de gjorde lerfigurer, ofta med stora ögon. Många bodde i grophus, där golvet var nedgrävt i marken.',
 'För omkring 2 500–3 000 år sedan kom risodling till Japan från Asiens fastland. Då började Yayoiperioden. Människorna bodde nu i byar nära fälten, och riset sparades i förrådshus som stod på höga stolpar, så att det skulle hålla sig torrt. Man började också använda metall och gjorde stora bronsklockor, som troligen användes vid fester och ceremonier.',
 ], [
  ch('q1', 'detail', 'Varför fick Förbjudna staden sitt namn?', ['Vanliga människor fick inte gå in där', 'Det var förbjudet att bygga där', 'Kejsaren förbjöd risodling', 'Där fanns inga eunucker'],
     'Vanliga människor fick inte gå in där, och det är därför den fick sitt namn.', '{一般|いっぱん}の{人々|ひとびと}は{中|なか}に{入|はい}ることができなかったからです。', correct=1),
  ch('q2', 'usage', 'Vad måste man göra för att bli ämbetsman i Kina?', ['Klara en svår ämbetsexamen', 'Vara eunuck', 'Bo i Förbjudna staden', 'Gifta sig med en kejsarinna'],
     'För att bli ämbetsman måste man klara en svår ämbetsexamen, där man skulle kunna Konfucius texter nästan utantill.', '{官僚|かんりょう}になるには、{難|むずか}しい{科挙|かきょ}に{合格|ごうかく}しなければなりませんでした。', correct=0),
  tf('q3', 'detail', 'Wu Zetian styrde Kina som kejsarinna i sitt eget namn.', True,
     'Wu Zetian på 600-talet är den enda kvinnan som har styrt Kina som kejsarinna i sitt eget namn.', '{武則天|ぶそくてん}は、{自分|じぶん}の{名|な}で{中国|ちゅうごく}を{治|おさ}めた{唯一|ゆいいつ}の{女帝|じょてい}です。'),
  tf('q4', 'detail', 'Människorna under Jomonperioden levde mest av risodling.', False,
     'Under Jomonperioden, som började för mer än 10 000 år sedan, levde människor av jakt, fiske och växter.', '{縄文時代|じょうもんじだい}の{人々|ひとびと}は、{狩|か}り、{漁|りょう}、{植物|しょくぶつ}によって{暮|く}らしていました。'),
  ch('q5', 'inference', 'Varför stod förrådshusen på höga stolpar?', ['Så att riset skulle hålla sig torrt', 'Så att man kunde se havet', 'Så att kejsaren kunde bo där', 'Så att bronsklockorna hördes'],
     'Människorna bodde nu i byar nära fälten, och riset sparades i förrådshus som stod på höga stolpar, så att det skulle hålla sig torrt.', '{米|こめ}を{乾|かわ}いた{状態|じょうたい}に{保|たも}つためです。', correct=2),
 ])
conv = ('Ni jämför Kinas kejsarhov med Japans äldsta historia.',
 ['Vad vet du om Jomon- och Yayoiperioden från skolan i Japan?', 'Vad tycker du om tanken att man måste klara ett prov för att arbeta för staten?', 'Varför tror du att så få kvinnor har styrt länder genom historien?', 'Vilken plats från Japans äldsta tider skulle du vilja visa en svensk vän?'])
fd(216, 'kejsarens-kina-och-det-tidiga-japan', 'Kejsarens Kina och det tidiga Japan', '{皇帝|こうてい}の{中国|ちゅうごく}と{古代|こだい}の{日本|にほん}',
   'Lär dig hur kejsarens hov i Kina fungerade och vem som styrde landet. Du kan också på svenska berätta om hur människor levde i Japan under Jomon- och Yayoiperioden och vad risodlingen förändrade.',
   '{中国|ちゅうごく}の{皇帝|こうてい}の{宮廷|きゅうてい}がどのようなしくみで、{誰|だれ}が{国|くに}を{治|おさ}めていたかを{学|まな}びます。また、{縄文時代|じょうもんじだい}と{弥生時代|やよいじだい}の{日本|にほん}の{人々|ひとびと}の{暮|く}らしや、{稲作|いなさく}が{何|なに}を{変|か}えたかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'Kina', 'Japan'])
