import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.myndig.1', explanation={
    'sv': 'I Sverige blir man myndig när man fyller 18. Då får man till exempel vara med och välja i val, skriva på avtal och gifta sig utan föräldrarnas lov. Föräldrarna bestämmer inte längre över en. I Japan blev man förr myndig vid tjugo, men sedan 2022 blir man myndig vid 18 år även där.',
    'ja': 'スウェーデンでは18{歳|さい}で{成人|せいじん}になります。{成人|せいじん}すると、たとえば{選挙|せんきょ}で{投票|とうひょう}したり、{契約|けいやく}を{結|むす}んだり、{親|おや}の{許可|きょか}なしに{結婚|けっこん}したりできます。{親|おや}がその{人|ひと}のことを{決|き}めることはもうありません。{日本|にほん}では{以前|いぜん}は20{歳|さい}で{成人|せいじん}でしたが、2022{年|ねん}からは{日本|にほん}でも18{歳|さい}で{成人|せいじん}になります。'},
    usageNote={'sv': 'Om en film bara är för personer över 15 år, gäller det bara den filmen. Myndig gäller många saker samtidigt. Den som blir myndig får också rösta för första gången vid nästa val.',
               'ja': 'ある{映画|えいが}が15{歳|さい}{以上|いじょう}だけのものなら、それはその{映画|えいが}だけの{話|はなし}です。「myndig」は{多|おお}くのことに{同時|どうじ}に{関係|かんけい}します。{成人|せいじん}した{人|ひと}は、{次|つぎ}の{選挙|せんきょ}で{初|はじ}めて{投票|とうひょう}できるようにもなります。'})
fix('s.invånare.1', examples=[{'sv': 'Sverige har mer än tio miljoner invånare.', 'ja': 'スウェーデンの{人口|じんこう}は1000{万人|まんにん}を{超|こ}えています。'}])
fix('s.ansöka.1', defSv='Skriva och fråga om att få något, till exempel ett jobb eller ett pass.',
    defJa='{仕事|しごと}やパスポートなどをもらえるように、{書|か}いて{頼|たの}む。',
    examples=[{'sv': 'Vi ansöker om att få bygga en balkong.', 'ja': 'バルコニーを{作|つく}ってよいかを{申請|しんせい}します。'}],
    frame={'subject': 'De', 'complement': 'om pass'})
fix('s.delta.1', usageNote={'sv': 'Man deltar i något: delta i ett möte, delta i valet.',
                            'ja': '「delta i ...（…に{参加|さんか}する）」の{形|かたち}で{使|つか}います。delta i ett möte（{会議|かいぎ}に{参加|さんか}する）、delta i valet（{選挙|せんきょ}に{参加|さんか}する）。'})
fix('s.utöva.2', defSv='Hålla på med något ofta, till exempel en sport, en religion eller ett yrke.')

reading = ('Lisa röstar för första gången', [
 'Lisa fyller 18 år i juni, och i september samma år är det val. Hon är svensk medborgare och blir myndig före valet, så hon är röstberättigad i alla val. Hon blir en av många väljare som röstar för första gången.',
 'Att alla vuxna medborgare får rösta kallas allmän rösträtt. Förr var det inte så. Länge fick bara män med pengar delta i valen. Det första valet med allmän rösträtt för både kvinnor och män var 1921. I dag kan alla vuxna svenska medborgare utöva sin rösträtt.',
 'Lisas vän Kenji kommer från Japan. Han har varit folkbokförd i Sverige i fem år. Att vara folkbokförd betyder att Skatteverket vet att man bor i Sverige och var man bor. Kenji kan inte rösta i valet till riksdagen, men han är röstberättigad i valen till kommun och region. Där får medborgare i andra länder rösta om de har varit folkbokförda i Sverige i tre år i följd.',
 'Kenji har tänkt på att ansöka om svenskt medborgarskap. Sverige tillåter dubbelt medborgarskap, men Japan gör det i regel inte för vuxna. Om Kenji blir svensk medborgare, kan han förlora sitt japanska medborgarskap. Därför har han inte bestämt sig än.',
 'Lisa tycker att det är viktigt att rösta. – Om fler väljare röstar, blir det lättare för invånarna att påverka, säger hon. Kenji håller med. Han ska rösta i valet till kommunen.'],
 [ch('q1', 'detail', 'Varför får Lisa rösta i alla val?', ['Hon är svensk medborgare och blir myndig före valet', 'Hon har bott i Sverige i fem år', 'Hon har ansökt om rösträtt', 'Hon är med i ett parti'],
     'Hon är svensk medborgare och blir myndig före valet, så hon är röstberättigad i alla val.', 'リサはスウェーデン{国民|こくみん}で、{選挙|せんきょ}の{前|まえ}に{成人|せいじん}するので、すべての{選挙|せんきょ}で{選挙権|せんきょけん}があります。'),
  tf('q2', 'detail', 'Kenji får rösta i valet till riksdagen.', False,
     'Kenji kan inte rösta i valet till riksdagen, men han är röstberättigad i valen till kommun och region.', 'ケンジは{国会|こっかい}の{選挙|せんきょ}では{投票|とうひょう}できませんが、{市町村|しちょうそん}と{地域|ちいき}の{選挙|せんきょ}では{選挙権|せんきょけん}があります。'),
  ch('q3', 'detail', 'Hur länge måste en japansk medborgare ha varit folkbokförd i Sverige för att få rösta i valen till kommun och region?', ['Tre år i följd', 'Ett år', 'Fem år i följd', 'Tio år'],
     'Där får medborgare i andra länder rösta om de har varit folkbokförda i Sverige i tre år i följd.', '{外国|がいこく}の{国民|こくみん}は、スウェーデンに3{年|ねん}{続|つづ}けて{住民登録|じゅうみんとうろく}されていれば{投票|とうひょう}できます。'),
  tf('q4', 'inference', 'Kenji har inte ansökt om svenskt medborgarskap än, eftersom han kanske förlorar det japanska.', True,
     'Om Kenji blir svensk medborgare, kan han förlora sitt japanska medborgarskap.', 'スウェーデン{国籍|こくせき}を{取|と}ると{日本|にほん}{国籍|こくせき}を{失|うしな}うかもしれないので、まだ{決|き}めていません。'),
  ch('q5', 'usage', 'Vilket ord passar? ”När man röstar, … man sin rösträtt.”', ['utövar', 'ansöker', 'deltar', 'väljer'],
     'I dag kan alla vuxna svenska medborgare utöva sin rösträtt.', '{選挙権|せんきょけん}を{使|つか}うことを「utöva sin rösträtt（{選挙権|せんきょけん}を{行使|こうし}する）」と{言|い}います。')])
conv = ('Ni pratar om att rösta och om vem som får rösta.',
 ['Har du röstat i ett val? Hur kändes det första gången?', 'Är 18 år en bra ålder för att bli myndig, tycker du?',
  'Vad är bra och dåligt med dubbelt medborgarskap?', 'Varför röstar inte alla som är röstberättigade, tror du?'])
gk(30, 'att-vara-valjare-i-sverige', 'Att vara väljare i Sverige', 'スウェーデンの{有権者|ゆうけんしゃ}になる',
   'Lär dig vem som får rösta i Sverige, vad som gäller för den som är medborgare i ett annat land och varför rösträtten är viktig.',
   'スウェーデンでだれが{投票|とうひょう}できるのか、{外国|がいこく}の{国籍|こくせき}を{持|も}つ{人|ひと}にはどんな{決|き}まりがあるのか、そして{選挙権|せんきょけん}がなぜ{大切|たいせつ}なのかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati', 'val'],
   factSources=[('Svenska medborgare som har fyllt 18 år senast på valdagen har rösträtt i riksdagsval.', 'Vallagen (2005:837) 4 kap. 2 § och Valmyndigheten (val.se)', 'årligen'),
                ('Medborgare i länder utanför EU, Island och Norge får rösta i val till kommun och region om de har varit folkbokförda i Sverige tre år i följd före valdagen.', 'Valmyndigheten, val.se: Vem får rösta?', 'årligen'),
                ('Det första riksdagsvalet med allmän rösträtt för kvinnor och män var 1921.', 'Riksdagen, ”Kvinnor får rösta” (riksdagen.se)', 'aldrig'),
                ('Sverige tillåter dubbelt medborgarskap sedan 2001.', 'Migrationsverket, migrationsverket.se: Dubbelt medborgarskap', 'årligen'),
                ('En japansk medborgare som frivilligt blir medborgare i ett annat land förlorar som regel sitt japanska medborgarskap.', 'Japans nationalitetslag, artikel 11 (moj.go.jp)', 'årligen'),
                ('Myndighetsåldern i Japan sänktes från 20 till 18 år den 1 april 2022.', 'Japans justitieministerium (moj.go.jp)', 'aldrig')])
