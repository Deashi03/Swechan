import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.meter-per-sekund.1', usageNote={'sv': 'Man skriver det kort m/s. En meter per sekund är 3,6 kilometer i timmen.',
                                       'ja': '{短|みじか}く「m/s」と{書|か}きます。{秒速|びょうそく}1メートルは{時速|じそく}3.6キロです。'})
fix('s.konstant-hastighet.1', examples=[{'sv': 'På den långa raka vägen håller bilen konstant hastighet.', 'ja': '{長|なが}いまっすぐな{道|みち}で、{車|くるま}は{一定|いってい}の{速度|そくど}を{保|たも}っています。'}],
    explanation={'sv': 'Vid konstant hastighet går något lika fort hela tiden och åt samma håll. Hastigheten ändras alltså inte alls, varken uppåt eller neråt. Om bilen byter riktning, är det inte längre konstant hastighet, eftersom riktningen ändras.',
                 'ja': '{一定|いってい}の{速度|そくど}のときは、ずっと{同|おな}じ{速|はや}さで{同|おな}じ{向|む}きに{進|すす}みます。つまり、{速度|そくど}は{上|あ}がりも{下|さ}がりもしません。{車|くるま}が{向|む}きを{変|か}えると、{向|む}きが{変|か}わるので、もう{一定|いってい}の{速度|そくど}ではありません。'})
fix('s.acceleration.1', examples=[
    {'sv': 'Den elektriska bilen har en hög acceleration.', 'ja': 'その{電気自動車|でんきじどうしゃ}は{加速度|かそくど}が{大|おお}きいです。'},
    {'sv': 'När tåget börjar köra, är accelerationen ungefär en meter per sekund i kvadrat.', 'ja': '{列車|れっしゃ}が{走|はし}り{始|はじ}めるとき、{加速度|かそくど}はおよそ{毎秒毎秒|まいびょうまいびょう}1メートルです。'}])
fix('s.retardation.1',
    examples=[{'sv': 'Bussens retardation var så stor att väskan föll ner.', 'ja': 'バスの{減速|げんそく}が{急|きゅう}だったので、かばんが{落|お}ちました。'},
              {'sv': 'När bussen stannar snabbt, är retardationen mycket stor.', 'ja': 'バスが{急|きゅう}に{止|と}まると、{減速|げんそく}がとても{大|おお}きくなります。'}],
    explanation={'sv': 'Retardation är motsatsen till acceleration: hastigheten minskar. Ordet används mest i fysik och i trafiken. I vardagen säger man oftare att bilen åker långsammare. Många fysiker säger också att retardation är en negativ acceleration.',
                 'ja': '「retardation」は「acceleration」の{反対|はんたい}で、{速度|そくど}が{小|ちい}さくなることです。おもに{物理|ぶつり}や{交通|こうつう}の{分野|ぶんや}で{使|つか}います。ふだんは「{車|くるま}がゆっくりになる」と{言|い}うことが{多|おお}いです。{物理|ぶつり}では、マイナスの{加速度|かそくど}とも{言|い}います。'})
fix('s.bromsa.1', defSv='Göra så att en bil eller en cykel åker långsammare eller stannar.',
    defJa='{車|くるま}や{自転車|じてんしゃ}の{速度|そくど}を{落|お}とす、または{止|と}める。')
fix('s.bromssträcka.1', defSv='Den sträcka som en bil eller en cykel rör sig från att man bromsar tills den står stilla.')
fix('s.fartkamera.1', defSv='En sak vid vägen som tar bilder på bilar som kör för fort.',
    defJa='{道路|どうろ}わきにあり、スピードを{出|だ}しすぎた{車|くるま}の{写真|しゃしん}をとるもの。')
reading = ('Fortare och långsammare', [
 'Hastighet kan man mäta på olika sätt. I trafiken använder man kilometer i timmen, men i fysiken använder man oftast meter per sekund. En meter per sekund är 3,6 kilometer i timmen. Om en bil kör 36 kilometer i timmen, rör den sig alltså tio meter varje sekund.',
 'Om en bil kör lika fort hela tiden och åt samma håll, har den konstant hastighet. Men när bilen börjar köra, ökar hastigheten. Det kallas acceleration. Accelerationen visar hur mycket hastigheten ökar varje sekund.',
 'När hastigheten minskar, kallar man det retardation. I vardagen säger man att bilen saktar ner. Om man bromsar hårt, blir retardationen stor.',
 'Bromssträckan är den sträcka som bilen rör sig från att man bromsar tills den står stilla. Den blir mycket längre när bilen kör fort. Om hastigheten blir dubbelt så hög, blir bromssträckan ungefär fyra gånger så lång. På is och snö blir den ännu längre.',
 'Därför finns det en hastighetsgräns på alla vägar. Vid skolor är den ofta låg, eftersom barn kan springa ut på vägen. På vissa ställen står det en fartkamera. Den tar bilder på bilar som kör fortare än hastighetsgränsen.'],
 [ch('q1', 'detail', 'Hur många kilometer i timmen är en meter per sekund?', ['3,6', '10', '36', '1'],
     'En meter per sekund är 3,6 kilometer i timmen.', '{秒速|びょうそく}1メートルは{時速|じそく}3.6キロです。'),
  tf('q2', 'detail', 'När en bil börjar köra, har den konstant hastighet.', False,
     'Men när bilen börjar köra, ökar hastigheten.', '{車|くるま}が{走|はし}り{始|はじ}めると{速度|そくど}が{上|あ}がるので、{一定|いってい}の{速度|そくど}ではありません。'),
  ch('q3', 'detail', 'En bil kör dubbelt så fort som förut. Hur lång blir bromssträckan?', ['Ungefär fyra gånger så lång', 'Lika lång', 'Dubbelt så kort', 'Ungefär hälften så lång'],
     'Om hastigheten blir dubbelt så hög, blir bromssträckan ungefär fyra gånger så lång.', '{速度|そくど}が2{倍|ばい}になると、{制動距離|せいどうきょり}はおよそ4{倍|ばい}になります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Bilen står vid ett rött ljus. När det blir grönt, får den en stor …”', ['acceleration', 'retardation', 'bromssträcka', 'hastighetsgräns'],
     'Det kallas acceleration.', '{速度|そくど}が{上|あ}がることを「acceleration（{加速|かそく}）」と{言|い}います。'),
  tf('q5', 'inference', 'En bil som kör lika fort hela tiden på en rak väg har ingen acceleration.', True,
     'Om en bil kör lika fort hela tiden och åt samma håll, har den konstant hastighet.', 'ずっと{同|おな}じ{速|はや}さで{同|おな}じ{向|む}きに{走|はし}る{車|くるま}は{速度|そくど}が{変|か}わらないので、{加速度|かそくど}はありません。')])
conv = ('Ni pratar om fart och trafik där ni bor.',
 ['Vilken hastighetsgräns finns på gatan där du bor?', 'Vad tycker du om fartkameror?',
  'Varför blir bromssträckan längre när det är is på vägen?', 'Har du åkt något med stor acceleration, till exempel ett flygplan eller ett snabbt tåg?'])
gk(46, 'acceleration-och-bromsning', 'Acceleration och bromsning', '{加速|かそく}とブレーキ',
   'Lär dig beskriva hur hastigheten ökar och minskar, räkna mellan meter per sekund och kilometer i timmen, och förklara varför bromssträckan beror på farten.',
   '{速度|そくど}がどのように{上|あ}がったり{下|さ}がったりするかを{説明|せつめい}し、{秒速|びょうそく}と{時速|じそく}を{換算|かんさん}し、{制動距離|せいどうきょり}がなぜ{速|はや}さによって{変|か}わるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fysik', 'mekanik', 'trafik'])
