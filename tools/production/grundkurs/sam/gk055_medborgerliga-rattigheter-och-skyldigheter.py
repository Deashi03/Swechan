import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.maktmissbruk.1', explanation={
    'sv': 'Maktmissbruk betyder att den som har makt använder den på ett sätt som inte är tillåtet eller som är orättvist, till exempel för att hjälpa sina vänner eller skada sina fiender. Maktfördelning och fria tidningar gör det svårare att använda makten på fel sätt.',
    'ja': '「maktmissbruk」は、{権力|けんりょく}を{持|も}つ{人|ひと}が、{友人|ゆうじん}を{助|たす}けたり{敵|てき}を{傷|きず}つけたりするなど、{許|ゆる}されない{方法|ほうほう}や{不公平|ふこうへい}な{方法|ほうほう}で{権力|けんりょく}を{使|つか}うことです。{権力分立|けんりょくぶんりつ}や{自由|じゆう}な{新聞|しんぶん}があると、{権力|けんりょく}を{間違|まちが}った{方法|ほうほう}で{使|つか}いにくくなります。'})
fix('s.rättighet.1', usageNote={
    'sv': 'En kund har många rättigheter enligt lagen. Att få rätt är något annat: det betyder att någon bestämmer att det man sa var rätt.',
    'ja': 'お{客|きゃく}さんには{法律|ほうりつ}で{多|おお}くの{権利|けんり}があります。få rätt は{別|べつ}のことで、{自分|じぶん}の{言|い}い{分|ぶん}が{正|ただ}しいと{認|みと}められることです。'})
fix('s.grundläggande.1', explanation={
    'sv': 'Grundläggande betyder att något är en grund för annat, så att man inte klarar sig utan det. Man talar om grundläggande rättigheter eller grundläggande kunskaper.',
    'ja': '「grundläggande」は、ほかのものの{土台|どだい}になっていて、それなしではやっていけないという{意味|いみ}です。「grundläggande rättigheter（{基本的人権|きほんてきじんけん}）」「grundläggande kunskaper（{基礎知識|きそちしき}）」のように{使|つか}います。'})
fix('s.yttrandefrihet.1', explanation={
    'sv': 'Yttrandefrihet betyder att man får säga vad man tycker fritt, när man talar, när man skriver och på internet, också om makthavarna inte tycker om det. Den skyddas i Sveriges grundlag. Men det finns saker som lagen inte tillåter, till exempel att säga att man ska skada någon. Yttrandefrihet betyder inte heller att andra måste hålla med.',
    'ja': '「yttrandefrihet」は、{権力者|けんりょくしゃ}が{気|き}に{入|い}らなくても、{話|はな}すこと、{書|か}くこと、インターネットなどで{自由|じゆう}に{思|おも}ったことを{言|い}えることです。スウェーデンの{基本法|きほんほう}で{守|まも}られています。ただし、だれかを{傷|きず}つけると{言|い}うことなど、{法律|ほうりつ}が{許|ゆる}さないこともあります。また、ほかの{人|ひと}が{賛成|さんせい}しなければならないという{意味|いみ}でもありません。'})

fix('s.maktmissbruk.1', examples=[
 {'sv': 'Maktfördelning gör det svårare med maktmissbruk.', 'ja': '{権力分立|けんりょくぶんりつ}によって、{権力|けんりょく}の{乱用|らんよう}が{起|お}こりにくくなります。'},
 {'sv': 'Ledaren fick hård kritik för maktmissbruk.', 'ja': 'その{指導者|しどうしゃ}は{権力|けんりょく}の{乱用|らんよう}で{厳|きび}しく{批判|ひはん}されました。'}])
fix('s.yttrandefrihet.1', examples=[
 {'sv': 'I en demokrati är yttrandefriheten mycket viktig.', 'ja': '{民主主義|みんしゅしゅぎ}では、{表現|ひょうげん}の{自由|じゆう}がとても{大切|たいせつ}です。'},
 {'sv': 'Tack vare yttrandefriheten kan alla säga vad de tycker om makthavarna.', 'ja': '{表現|ひょうげん}の{自由|じゆう}があるので、だれでも{権力者|けんりょくしゃ}について{思|おも}ったことを{言|い}えます。'}])
reading = ('Frihet och ansvar', [
 'I en demokrati har alla medborgare både rättigheter och skyldigheter. Man talar om medborgerliga rättigheter, till exempel rätten att rösta. De mest grundläggande rättigheterna står i grundlagen, så att de är svåra att ta bort.',
 'En sådan rättighet är yttrandefrihet: alla får säga och skriva vad de tycker, också om makthavarna inte tycker om det. En annan är tryckfrihet. Den betyder att man får ge ut tidningar och böcker utan censur. Sverige fick en lag om tryckfrihet redan 1766, och den räknas som den första i världen.',
 'Tryckfriheten gör att tidningarna kan granska dem som har makt. Om en politiker använder sin makt för att hjälpa sina vänner, kallas det maktmissbruk. När tidningarna skriver om det, måste den som är ansvarig förklara vad som har hänt.',
 'Alla har också skyldigheter. Den viktigaste är att följa lagen. Barn måste gå i skolan i tio år. Den som bor i Sverige och är mellan 16 och 70 år kan behöva hjälpa till om det blir krig.',
 'Rättigheter och skyldigheter hör ihop. Om man vill leva i ett fritt land, måste man också ta ansvar för att landet fungerar, till exempel genom att rösta och följa lagen.'],
 [tf('q1', 'detail', 'Sveriges lag om tryckfrihet kom 1866.', False,
     'Sverige fick en lag om tryckfrihet redan 1766, och den räknas som den första i världen.', 'スウェーデンの{出版|しゅっぱん}の{自由|じゆう}に{関|かん}する{法律|ほうりつ}は1766{年|ねん}にできました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Rätten att säga och skriva vad man tycker kallas …”', ['yttrandefrihet', 'tryckfrihet', 'maktmissbruk', 'skyldighet'],
     'En sådan rättighet är yttrandefrihet: alla får säga och skriva vad de tycker, också om makthavarna inte tycker om det.', '{思|おも}ったことを{自由|じゆう}に{言|い}ったり{書|か}いたりする{権利|けんり}は「yttrandefrihet（{表現|ひょうげん}の{自由|じゆう}）」です。'),
  ch('q3', 'detail', 'Hur länge måste barn i Sverige gå i skolan?', ['Tio år', 'Sex år', 'Nio år', 'Tolv år'],
     'Barn måste gå i skolan i tio år.', '{子|こ}どもは10{年間|ねんかん}{学校|がっこう}に{通|かよ}わなければなりません。'),
  ch('q4', 'inference', 'Varför står de mest grundläggande rättigheterna i grundlagen?', ['Så att de är svåra att ta bort', 'Så att alla barn kan läsa dem', 'Så att de kan ändras snabbt', 'Så att tidningarna kan skriva om dem'],
     'De mest grundläggande rättigheterna står i grundlagen, så att de är svåra att ta bort.', '{基本法|きほんほう}に{書|か}かれていると、なくすのが{難|むずか}しいからです。'),
  tf('q5', 'inference', 'Tidningarna hjälper till att stoppa maktmissbruk.', True,
     'Tryckfriheten gör att tidningarna kan granska dem som har makt.', '{出版|しゅっぱん}の{自由|じゆう}があるので、{新聞|しんぶん}は{権力|けんりょく}を{持|も}つ{人|ひと}をよく{調|しら}べることができます。')])
conv = ('Ni pratar om vilka rättigheter och skyldigheter man har i ett land.',
 ['Vilken rättighet är viktigast för dig? Varför?', 'Vilka skyldigheter har man i Japan som man inte har i Sverige, eller tvärtom?',
  'Finns det något som man inte ska få säga, även när det finns yttrandefrihet?', 'Varför är det viktigt att tidningarna granskar makthavarna?'])
gk(55, 'medborgerliga-rattigheter-och-skyldigheter', 'Medborgerliga rättigheter och skyldigheter', '{市民|しみん}の{権利|けんり}と{義務|ぎむ}',
   'Lär dig vilka grundläggande friheter som skyddas i Sverige, hur fria tidningar kan stoppa maktmissbruk och vilka skyldigheter som hör till rättigheterna.',
   'スウェーデンで{守|まも}られている{基本的|きほんてき}な{自由|じゆう}、{自由|じゆう}な{新聞|しんぶん}が{権力|けんりょく}の{乱用|らんよう}をどう{止|と}めるか、そして{権利|けんり}とともにある{義務|ぎむ}について{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati', 'rättigheter'],
   factSources=[('Sveriges tryckfrihetsförordning från 1766 räknas som världens första lag om tryckfrihet.', 'Riksdagen (riksdagen.se), ”Tryckfrihetsförordningen 250 år”', 'aldrig'),
                ('Yttrandefrihet och tryckfrihet skyddas i Sveriges grundlagar.', 'Regeringsformen 2 kap. 1 §, tryckfrihetsförordningen och yttrandefrihetsgrundlagen (riksdagen.se)', 'årligen'),
                ('Skolplikten i Sverige är tioårig (förskoleklass och grundskola).', 'Skollagen (2010:800) 7 kap. (riksdagen.se), Skolverket', 'årligen'),
                ('Totalförsvarsplikt gäller för alla som bor i Sverige från 16 till 70 års ålder.', 'Lag (1994:1809) om totalförsvarsplikt 1 kap. 2 § (riksdagen.se)', 'årligen')])
