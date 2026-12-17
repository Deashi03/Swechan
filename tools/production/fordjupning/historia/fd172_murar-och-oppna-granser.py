import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.passunion.1', explanation={'sv': 'Den nordiska passunionen kom till på 1950-talet. Den gör att medborgare i de nordiska länderna kan resa till ett annat nordiskt land utan pass. Det var en av de första gångerna i världen som länder tog bort kontrollen vid sina gränser. Senare gjorde många länder i Europa samma sak.',
    'ja': '{北欧旅券同盟|ほくおうりょけんどうめい}は1950{年代|ねんだい}にできました。これによって、{北欧|ほくおう}{諸国|しょこく}の{国民|こくみん}は、パスポートなしでほかの{北欧|ほくおう}の{国|くに}へ{行|い}けるようになりました。{国|くに}どうしが{国境|こっきょう}での{審査|しんさ}をなくした、{世界|せかい}でもっとも{早|はや}い{例|れい}の{一|ひと}つです。のちに、ヨーロッパの{多|おお}くの{国|くに}も{同|おな}じことをしました。'})
reading = ('Murar och öppna gränser', [
 'Länder har i alla tider försökt skydda sig mot fiender. Ett av de mest kända är Kinesiska muren i norra Kina. Den byggdes och byggdes om under många hundra år, och det mesta av den mur som står i dag är från 1400- och 1500-talet. Med jämna mellanrum stod det vakttorn på muren. Därifrån kunde soldaterna se fiender långt bort och varna de andra med eld och rök.',
 'De kinesiska kejsarna styrde med himmelens mandat. Det betydde att himlen gav kejsaren rätten att styra, men bara så länge han styrde väl. Om det kom svält eller uppror kunde folket tro att kejsaren hade förlorat mandatet. Då var det rätt att störta honom, och en ny dynasti kunde ta över.',
 'Den förste kejsaren som enade Kina dog år 210 före vår tideräkning. I hans grav står terrakottaarmén, tusentals soldater av bränd lera. I Kina uppfann man också krut, kanske redan på 800-talet. Först använde man det vid fester, men senare blev det ett vapen som förändrade krigen i hela världen.',
 'I Norden valde man på 1900-talet en annan väg. I stället för murar kom samarbete. Genom passunionen på 1950-talet kunde man resa mellan de nordiska länderna utan pass. Samtidigt förde Sverige en neutralitetspolitik: landet ville stå utanför krig och militära allianser, även under kalla kriget.',
 'Men länderna har inte alltid valt samma sak. Efter ett stort oljefynd i Nordsjön år 1969 blev Norge rikt. Därför behövde landet inte EU lika mycket, och i två folkomröstningar röstade en majoritet nej till EU-medlemskap. Sverige och Finland blev medlemmar i EU år 1995, och Danmark redan år 1973.',
 ], [
  ch('q1', 'detail', 'Vad gjorde soldaterna i vakttornen på Kinesiska muren?', ['De såg efter fiender och varnade de andra', 'De byggde nya murar', 'De tillverkade krut', 'De valde en ny kejsare'],
     'Därifrån kunde soldaterna se fiender långt bort och varna de andra med eld och rök.', '{見張|みは}り{塔|とう}から{遠|とお}くの{敵|てき}を{見|み}つけ、{火|ひ}と{煙|けむり}で{知|し}らせました。', correct=2),
  ch('q2', 'usage', 'När kunde en kejsare förlora himmelens mandat?', ['När det kom svält eller uppror', 'När han blev gammal', 'När han byggde en ny mur', 'När han reste till Norden'],
     'Om det kom svält eller uppror kunde folket tro att kejsaren hade förlorat mandatet.', '{飢饉|ききん}や{反乱|はんらん}が{起|お}こると、{皇帝|こうてい}は{天命|てんめい}を{失|うしな}ったと{考|かんが}えられました。', correct=0),
  tf('q3', 'detail', 'Krut användes först i krig och senare vid fester.', False,
     'Först använde man det vid fester, men senare blev det ett vapen som förändrade krigen i hela världen.', '{火薬|かやく}は、はじめはお{祭|まつ}りなどに{使|つか}われ、のちに{武器|ぶき}になりました。'),
  ch('q4', 'inference', 'Varför röstade många i Norge nej till EU-medlemskap?', ['Landet var rikt tack vare oljan', 'Landet hade en lång mur', 'Landet hade en kejsare', 'Landet var med i passunionen'],
     'Därför behövde landet inte EU lika mycket, och i två folkomröstningar röstade en majoritet nej till EU-medlemskap.', '{石油|せきゆ}で{豊|ゆた}かになったので、EUがそれほど{必要|ひつよう}ではありませんでした。', correct=3),
  tf('q5', 'inference', 'Under kalla kriget var Sverige med i en militär allians.', False,
     'Samtidigt förde Sverige en neutralitetspolitik: landet ville stå utanför krig och militära allianser, även under kalla kriget.', 'スウェーデンは{中立政策|ちゅうりつせいさく}をとり、{冷戦|れいせん}の{間|あいだ}も{軍事同盟|ぐんじどうめい}に{入|はい}りませんでした。'),
 ])
conv = ('Ni jämför hur länder har skyddat sig och samarbetat genom historien.',
 ['Är det bättre att skydda ett land med murar eller med samarbete?', 'Vad tycker du om tanken att folket har rätt att störta en dålig ledare?', 'Finns det öppna gränser mellan ditt land och andra länder?', 'Hur kan ett oljefynd förändra ett land, på gott och ont?'])
fd(172, 'murar-och-oppna-granser', 'Murar och öppna gränser', '{城壁|じょうへき}と{開|ひら}かれた{国境|こっきょう}',
   'Lär dig om hur kejsarna i Kina styrde och skyddade sitt land, och hur de nordiska länderna på 1900-talet valde samarbete och öppna gränser. Du kan jämföra olika sätt att skydda ett land och förklara varför grannländer ibland väljer olika vägar.',
   '{中国|ちゅうごく}の{皇帝|こうてい}たちがどのように{国|くに}を{治|おさ}め、{守|まも}ったか、そして1900{年代|ねんだい}の{北欧|ほくおう}{諸国|しょこく}が{協力|きょうりょく}と{開|ひら}かれた{国境|こっきょう}を{選|えら}んだことを{学|まな}びます。{国|くに}を{守|まも}るさまざまな{方法|ほうほう}を{比|くら}べ、{隣|となり}の{国|くに}どうしがときに{違|ちが}う{道|みち}を{選|えら}ぶ{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'Kina', 'Norden'])
