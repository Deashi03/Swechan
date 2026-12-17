import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.takfot.1', explanation={
 'sv': 'Takfoten skyddar väggen mot regn, eftersom vattnet droppar ner en bit ut från fasaden. Under takfoten bygger fåglar gärna bo. Ordet är bildat som om taket hade en fot. Takfoten är takets lägsta del, nocken dess högsta.',
 'ja': '{軒|のき}は、{雨水|あまみず}が{外壁|がいへき}から{少|すこ}し{離|はな}れたところに{落|お}ちるので、{壁|かべ}を{雨|あめ}から{守|まも}ります。{鳥|とり}はよく{軒|のき}の{下|した}に{巣|す}を{作|つく}ります。{屋根|やね}に「{足|あし}」があるかのように{作|つく}られた{言葉|ことば}です。{軒|のき}は{屋根|やね}のいちばん{低|ひく}い{部分|ぶぶん}、{棟|むね}はいちばん{高|たか}い{部分|ぶぶん}です。'})
fix('s.taklutning.1', explanation={
 'sv': 'Med brant taklutning glider snön av lättare, men det är svårare att gå på taket. Med låg taklutning måste taket klara mer snö. Vilket material man kan använda beror också på taklutningen: ett tak av tegel behöver en viss lutning, medan ett nästan platt tak ofta täcks med papp eller plåt.',
 'ja': '{勾配|こうばい}が{急|きゅう}だと{雪|ゆき}が{滑|すべ}り{落|お}ちやすいですが、{屋根|やね}の{上|うえ}を{歩|ある}くのは{難|むずか}しくなります。{勾配|こうばい}がゆるいと、{屋根|やね}はより{多|おお}くの{雪|ゆき}に{耐|た}えなければなりません。{使|つか}える{材料|ざいりょう}も{勾配|こうばい}で{決|き}まります。{瓦|かわら}{屋根|やね}にはある{程度|ていど}の{勾配|こうばい}が{必要|ひつよう}で、ほとんど{平|たい}らな{屋根|やね}にはルーフィングや{金属板|きんぞくばん}がよく{使|つか}われます。'})
reading = ('Från golvet upp till nocken', [
 'Taket är husets skydd mot regn och snö. I de flesta nya villor i Sverige bärs taket av takstolar. En takstol är en stor ram av trä, oftast formad som en triangel. Takstolarna görs färdiga i en fabrik och lyfts upp på väggarna med en kran. De står i rad med lika stort avstånd, och mellan dem finns vinden.',
 'Den översta linjen på taket kallas nocken. Där möts takets två sidor. Den nedre kanten heter takfoten. Takfoten går ut lite utanför väggen, så att regnet droppar ner en bit från fasaden och väggen håller sig torr. Husets höjd mäts ofta från marken upp till nocken.',
 'Hur brant taket är kallas taklutning. I områden med mycket snö är en brant taklutning en fördel, eftersom snön glider av lättare. Takpannor av tegel eller betong behöver en viss lutning för att vattnet ska rinna av. Ett nästan platt tak täcks i stället ofta med plåt.',
 'Många vill göra ett rum av vinden. Då måste man ta upp ett trapphål i golvet, och ofta är takstolarna i vägen. Man får inte såga i dem utan att fråga en konstruktör, eftersom de bär hela taket. Golvet på vinden kan också svikta om det inte är byggt för att man ska gå där.',
 'Ett nytt rum under taket ger också nya frågor. Stegljud från vinden kan höras i rummen under, så golvet behöver ett mjukt lager som tar upp ljudet. Många väljer golvvärme, eftersom det är svårt att få plats med vanliga element under ett lutande tak.'],
 [ch('q1', 'detail', 'Var möts takets två sidor?', ['Vid nocken', 'Vid takfoten', 'Vid trapphålet', 'Vid väggen'],
     'Där möts takets två sidor.', '{屋根|やね}の{二|ふた}つの{面|めん}は、いちばん{上|うえ}の{線|せん}である{棟|むね}で{合|あ}わさります。'),
  tf('q2', 'detail', 'Takstolar görs ofta färdiga i en fabrik.', True,
     'Takstolarna görs färdiga i en fabrik och lyfts upp på väggarna med en kran.', '{屋根|やね}トラスは{工場|こうじょう}で{作|つく}られ、クレーンで{壁|かべ}の{上|うえ}に{持|も}ち{上|あ}げられます。'),
  ch('q3', 'usage', 'Vilket ord passar? Golvet på vinden kan … om det inte är byggt för att man ska gå där.', ['svikta', 'droppa', 'glida', 'mötas'],
     'Golvet på vinden kan också svikta om det inte är byggt för att man ska gå där.', '「svikta」は、{人|ひと}が{歩|ある}くと{床|ゆか}などが{少|すこ}し{下|さ}がって{揺|ゆ}れることです。'),
  tf('q4', 'inference', 'I områden med mycket snö är det bäst med en låg taklutning.', False,
     'I områden med mycket snö är en brant taklutning en fördel, eftersom snön glider av lättare.', '{雪|ゆき}の{多|おお}い{地域|ちいき}では、{雪|ゆき}が{滑|すべ}り{落|お}ちやすい{急|きゅう}な{勾配|こうばい}のほうが{有利|ゆうり}です。'),
  ch('q5', 'inference', 'Varför behöver golvet på vinden ett mjukt lager?', ['Så att stegljud inte hörs lika mycket i rummen under', 'Så att golvvärmen blir varmare', 'Så att taket blir brantare', 'Så att takpannorna ligger kvar'],
     'Stegljud från vinden kan höras i rummen under, så golvet behöver ett mjukt lager som tar upp ljudet.', '{屋根裏|やねうら}の{足音|あしおと}が{下|した}の{部屋|へや}に{聞|き}こえるので、{音|おと}を{吸収|きゅうしゅう}する{柔|やわ}らかい{層|そう}が{必要|ひつよう}です。')])
conv = ('Ni pratar om tak och vindar i hus i Sverige och i Japan.',
 ['Hur ser taken ut på husen där du har bott?', 'Skulle du vilja bo i ett rum på en vind? Varför eller varför inte?',
  'Har du haft golvvärme? Vad tyckte du om det?', 'Hör du stegljud från grannar där du bor nu?'])
fd(12, 'fran-golv-till-nock', 'Från golv till nock', '{床|ゆか}から{棟|むね}まで',
   'Lär dig beskriva hur ett tak är byggt och vad delarna heter, och förklara vad man måste tänka på när man gör ett rum av vinden.',
   '{屋根|やね}がどのように{作|つく}られ、{各部分|かくぶぶん}を{何|なん}と{呼|よ}ぶかを{説明|せつめい}し、{屋根裏|やねうら}を{部屋|へや}にするときに{気|き}をつけることを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'tak'])
