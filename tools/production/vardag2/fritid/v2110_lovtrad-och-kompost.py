import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.gräsklipp.1', examples=[
    {'sv': 'Han lade gräsklippet runt tomatplantorna.', 'ja': '{彼|かれ}は{刈|か}った{芝|しば}をトマトの{苗|なえ}のまわりに{敷|し}きました。'},
    {'sv': 'För mycket gräsklipp på en gång gör komposten blöt, och då börjar den lukta illa.', 'ja': '{刈|か}った{芝|しば}を{一度|いちど}にたくさん{入|い}れると、{堆肥|たいひ}がべちゃべちゃになって、{嫌|いや}なにおいがし{始|はじ}めます。'}])
fix('s.täckodling.1', explanation={'sv': 'Täckodling betyder att jorden aldrig får ligga bar. Man lägger ett lager av gräsklipp, löv eller halm runt växterna. Täcket gör att jorden håller sig fuktig, stoppar ogräs och blir långsamt till ny jord. Metoden har blivit mycket populär i svenska trädgårdar.',
    'ja': 'マルチングとは、{土|つち}をむき{出|だ}しにしないことです。{植物|しょくぶつ}のまわりに{刈|か}った{芝|しば}や{落|お}ち{葉|ば}、わらを{敷|し}きます。そうすると{土|つち}が{湿|しめ}ったままになり、{雑草|ざっそう}が{生|は}えにくくなり、{覆|おお}いはゆっくりと{新|あたら}しい{土|つち}になります。この{方法|ほうほう}はスウェーデンの{庭|にわ}でとても{人気|にんき}が{出|で}ています。'})
fix('s.kärna.1', defSv='Den del av jordklotet som ligger längst in, i mitten.',
    defJa='{地球|ちきゅう}のいちばん{内側|うちがわ}、{中心|ちゅうしん}の{部分|ぶぶん}。')
fix('s.alm.1', defSv='Ett stort lövträd med löv som har en lång spets. Många almar i Sverige har dött av en sjukdom.',
    defJa='{葉|は}の{先|さき}が{長|なが}くとがった{大|おお}きな{広葉樹|こうようじゅ}。スウェーデンでは{多|おお}くのニレが{病気|びょうき}で{枯|か}れた。')

reading = ('Ett år med lövträden', [
 'Yuki bor i Uppsala och tar ofta en promenad i parken nära sitt hus. Hennes granne Lars vet mycket om träd. En dag i maj går de dit tillsammans. – Titta, björkarna har fått små nya löv, säger Lars.',
 'Lars visar Yuki olika lövträd. Lönnen har stora löv med flera spetsar, och på aspen rör sig löven så fort det blåser lite. – Den stora almen där borta är sjuk, säger Lars. Många almar i Sverige har dött av en sjukdom.',
 'I september går de samma väg igen. Lönnarna har fått röda och orange höstfärger, och rönnen är full av röda bär. – Fåglarna äter dem på vintern, säger Lars.',
 'Efter promenaden följer Yuki med Lars hem. I hans trädgård finns en stor komposthög. Där lägger han löv, gräsklipp och matavfall, och efter ett år eller två har det blivit fin jord. Han äter ett äpple och slänger kärnhuset med kärnorna på komposten.',
 '– Gräsklipp lägger jag också runt grönsakerna, säger Lars. Det kallas täckodling. Då håller jorden sig fuktig, och jag behöver nästan aldrig vattna. Yuki bestämmer sig för att prova det på sin balkong.',
 ], [
  ch('q1', 'detail', 'Vad har hänt med björkarna i maj?', ['De har fått små nya löv', 'Löven har blivit gula', 'De har inga löv', 'De har fått röda bär'],
     '– Titta, björkarna har fått små nya löv, säger Lars.', '5{月|がつ}には、シラカバに{小|ちい}さな{新|あたら}しい{葉|は}が{出|で}ています。'),
  ch('q2', 'detail', 'Varför finns det färre almar i Sverige nu?', ['Många har dött av en sjukdom', 'Fåglarna äter deras löv', 'De växer bara i parker', 'Det har varit för kallt'],
     'Många almar i Sverige har dött av en sjukdom.', 'スウェーデンでは、{多|おお}くのニレが{病気|びょうき}で{枯|か}れました。'),
  ch('q3', 'usage', 'Vad lägger Lars på komposthögen?', ['Löv, gräsklipp och matavfall', 'Plast och papper', 'Stenar och sand', 'Bara äpplen'],
     'Där lägger han löv, gräsklipp och matavfall, och efter ett år eller två har det blivit fin jord.', 'ラーシュは{落|お}ち{葉|ば}、{刈|か}った{芝|しば}、{生|なま}ごみを{堆肥|たいひ}の{山|やま}に{入|い}れます。'),
  tf('q4', 'detail', 'I september är rönnen full av röda bär.', True,
     'Lönnarna har fått röda och orange höstfärger, och rönnen är full av röda bär.', '9{月|がつ}には、ナナカマドに{赤|あか}い{実|み}がたくさんなっています。'),
  tf('q5', 'inference', 'Tack vare täckodlingen måste Lars vattna ofta.', False,
     'Då håller jorden sig fuktig, och jag behöver nästan aldrig vattna.', 'マルチングのおかげで{土|つち}が{湿|しめ}っているので、ほとんど{水|みず}やりがいりません。'),
 ])
conv = ('Ni pratar om träd, trädgårdar och om att ta hand om matavfall.',
 ['Vilket träd tycker du mest om? Varför?', 'Vilka träd är vanliga i Japan och i Sverige?', 'Har du en komposthög eller sorterar du matavfall?', 'Vad tycker du om idén med täckodling?'])
v2(110, 'lovtrad-och-kompost', 'Lövträd och kompost', '{広葉樹|こうようじゅ}と{堆肥|たいひ}',
   'Lär dig känna igen vanliga svenska lövträd och berätta hur man gör ny jord av löv, gräs och matavfall.',
   'スウェーデンのよくある{広葉樹|こうようじゅ}を{見分|みわ}け、{落|お}ち{葉|ば}や{芝|しば}、{生|なま}ごみから{新|あたら}しい{土|つち}を{作|つく}る{方法|ほうほう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'trädgård', 'natur'])
