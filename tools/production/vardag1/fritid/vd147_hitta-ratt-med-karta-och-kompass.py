import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kompassros.1', explanation={
    'sv': 'En kompassros är en rund figur med spetsar som pekar åt olika väderstreck: norr, söder, öster och väster, och ofta också åt riktningarna mellan dem. Den finns på kartor och kompasser. Förr målade man stora, vackra kompassrosor på gamla sjökort.',
    'ja': '「kompassros」は、{北|きた}・{南|みなみ}・{東|ひがし}・{西|にし}、そしてたいていはその{間|あいだ}の{方角|ほうがく}も{指|さ}す、{先|さき}のとがった{丸|まる}い{図形|ずけい}です。{地図|ちず}やコンパスに{描|か}かれています。{昔|むかし}の{海図|かいず}には、{大|おお}きくて{美|うつく}しい{方位図|ほういず}がよく{描|か}かれていました。'})
reading = ('En tur i skogen med kompass', [
 'Kenji och Anna ska gå en tur i skogen utanför Umeå. Anna har en karta och en kompass i ryggsäcken. – Mobilen kan sluta fungera i skogen, säger hon. Därför är det bra att kunna orientera sig utan den.',
 'Innan de går tittar de på kartan tillsammans. I hörnet finns en kompassros som visar alla väderstreck. Kenji har tagit en bild av kartan med mobilen. Han förstorar bilden för att se de små vägarna i skogen.',
 'Anna lägger kompassen på kartan. – Vänta tills kompassnålen står still, säger hon. Den röda delen pekar mot norr. Vi ska gå österut först, och sedan mot söder till sjön.',
 'Det blåser en kall nordlig vind, så de är glada att de har mössor. Vid sjön är det lugnare. – Om vinden var sydlig skulle det vara varmare, säger Anna.',
 'På eftermiddagen går de västerut, tillbaka mot bilen. Solen står lågt och lyser dem i ögonen. – Solen går ner i väster, säger Kenji. Då vet jag åt vilket håll vi går, även utan kompass!'],
 [ch('q1', 'detail', 'Vad finns i hörnet av kartan?', ['En kompassros', 'En kompass', 'En bild av sjön', 'En röd pil'],
     'I hörnet finns en kompassros som visar alla väderstreck.', '{地図|ちず}の{隅|すみ}には、すべての{方角|ほうがく}を{示|しめ}す{方位図|ほういず}があります。'),
  ch('q2', 'usage', 'Varför förstorar Kenji bilden av kartan?', ['För att se de små vägarna', 'För att skicka den till Anna', 'För att hitta sjön på mobilen', 'För att mobilen inte fungerar'],
     'Han förstorar bilden för att se de små vägarna i skogen.', '{森|もり}の{細|ほそ}い{道|みち}が{見|み}えるように、{写真|しゃしん}を{拡大|かくだい}しています。'),
  tf('q3', 'detail', 'Den röda delen av kompassnålen pekar mot söder.', False,
     'Den röda delen pekar mot norr.', '{針|はり}の{赤|あか}い{方|ほう}は{北|きた}を{指|さ}します。'),
  ch('q4', 'inference', 'Varför är Kenji och Anna glada att de har mössor?', ['Vinden kommer från norr och är kall', 'Det regnar mycket', 'Solen lyser dem i ögonen', 'Det är varmt vid sjön'],
     'Det blåser en kall nordlig vind, så de är glada att de har mössor.', '{北|きた}から{冷|つめ}たい{風|かぜ}が{吹|ふ}いているので、{帽子|ぼうし}があってよかったと{思|おも}っています。'),
  tf('q5', 'inference', 'På eftermiddagen kan Kenji se åt vilket håll de går, utan kompass.', True,
     'Då vet jag åt vilket håll vi går, även utan kompass!', '{太陽|たいよう}は{西|にし}に{沈|しず}むので、ケンジはコンパスがなくても{方角|ほうがく}がわかります。')])
conv = ('Ni pratar om att hitta rätt, i skogen och i en stad.',
 ['Har du använt en kompass någon gång? Var?', 'Hur orienterar du dig i en ny stad?',
  'Vilka väderstreck använder man på japanska när man förklarar vägen?', 'Har du gått vilse någon gång? Hur hittade du rätt igen?'])
vd(147, 'hitta-ratt-med-karta-och-kompass', 'Hitta rätt med karta och kompass', '{地図|ちず}とコンパスで{道|みち}を{見|み}つける',
   'Lär dig att använda karta och kompass, säga åt vilket håll man går och berätta varifrån vinden kommer.',
   '{地図|ちず}とコンパスを{使|つか}い、どの{方角|ほうがく}へ{行|い}くかを{言|い}い、{風|かぜ}がどこから{吹|ふ}いてくるかを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['natur', 'kartor', 'friluftsliv'])
