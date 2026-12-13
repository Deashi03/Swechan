import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kulle.1', defSv='Ett lågt och runt berg i landskapet, mycket lägre än ett vanligt berg.',
    defJa='{景色|けしき}の{中|なか}にある、ふつうの{山|やま}よりずっと{低|ひく}くて{丸|まる}みのある{小|ちい}さな{山|やま}。')
fix('s.brant.1', examples=[
    {'sv': 'Stigen ner till sjön är smal och brant.', 'ja': '{湖|みずうみ}へ{下|お}りる{小道|こみち}は{細|ほそ}くて{急|きゅう}です。'},
    {'sv': 'Backen upp till kyrkan är mycket brant.', 'ja': '{教会|きょうかい}へ{上|のぼ}る{坂|さか}はとても{急|きゅう}です。'}],
    explanation={
    'sv': 'Brant beskriver en backe, ett berg eller en trappa som lutar mycket, så att det är svårt att gå upp eller ner. Man talar om en brant backe, ett brant berg eller en brant klippa. En brant backe är jobbig att cykla uppför.',
    'ja': '「brant」は、{坂|さか}、{山|やま}、{階段|かいだん}などがとても{傾|かたむ}いていて、{上|のぼ}り{下|お}りが{大変|たいへん}なようすを{表|あらわ}します。「en brant backe（{急|きゅう}な{坂|さか}）」「en brant klippa（{険|けわ}しい{崖|がけ}）」のように{使|つか}います。{急|きゅう}な{坂|さか}を{自転車|じてんしゃ}で{上|のぼ}るのは{大変|たいへん}です。'})
fix('s.dalbotten.1', defSv='Det lägsta stället mellan två berg, där det ofta rinner en å.',
    defJa='{二|ふた}つの{山|やま}の{間|あいだ}のいちばん{低|ひく}いところ。{小|ちい}さな{川|かわ}が{流|なが}れていることが{多|おお}い。')
fix('s.ravin.1', defSv='Ett djupt och smalt ställe i marken, med branta sidor och ofta en liten å i botten.',
    defJa='{両側|りょうがわ}が{険|けわ}しい、{深|ふか}くて{狭|せま}い{谷|たに}。{底|そこ}に{小|ちい}さな{川|かわ}が{流|なが}れていることが{多|おお}い。',
    examples=[
    {'sv': 'En gammal bro går över ravinen.', 'ja': '{古|ふる}い{橋|はし}が{峡谷|きょうこく}にかかっています。'},
    {'sv': 'Vattnet har grävt ut flera djupa raviner i skogen.', 'ja': '{水|みず}が{森|もり}の{中|なか}にいくつもの{深|ふか}い{峡谷|きょうこく}を{削|けず}ってきました。'}],
    explanation={
    'sv': 'En ravin är djup och smal, med sidor som går brant nedåt. Ofta har vatten under mycket lång tid grävt ut ravinen. Om det är brett mellan bergen och sidorna inte är så branta, kallar man det inte ravin.',
    'ja': '「ravin」は、{深|ふか}くて{狭|せま}く、{両側|りょうがわ}が{急|きゅう}に{下|さ}がっている{谷|たに}です。{長|なが}い{時間|じかん}をかけて{水|みず}が{削|けず}ってできたものが{多|おお}いです。{山|やま}と{山|やま}の{間|あいだ}が{広|ひろ}く、{斜面|しゃめん}もそれほど{急|きゅう}でなければ、「ravin」とは{言|い}いません。'})
reading = ('Från kulle till fjäll', [
 'Yuki är en student från Japan. Hon har bott i Skåne i ett år. Där är landskapet mest platt, med några låga kullar. – Det här är inte berg, skrattade Yuki första gången hon gick upp på en höjd nära staden.',
 'I juli åkte hon norrut med sin vän Nils till Abisko i Lappland. De bodde i en liten stuga vid foten av ett berg. Första dagen gick de till en ravin. Där har vatten under lång tid grävt sig djupt ner i berget. På dalbottnen rann vattnet snabbt och vitt.',
 'Nästa dag gick de uppåt. Stigen var brant och stenig, och Yuki fick ofta stanna och vila. Längst ner växte det björkar, men högre upp tog träden slut. Där var fjället kalt, och bara gräs och små växter fanns kvar.',
 'Vid en stor klippa mötte de två bergsbestigare med rep. De skulle klättra uppför en bergvägg som var nästan lodrät. – Det vill jag aldrig prova, sa Yuki.',
 'På kvällen satt Yuki utanför stugan och tittade på utsikten. – Fuji är högre, men här är det mer tyst, sa hon. Hon tänkte att hon nog skulle komma tillbaka till fjällen igen.'],
 [ch('q1', 'detail', 'Hur ser landskapet ut där Yuki bor i Skåne?', ['Mest platt med några låga kullar', 'Fullt av höga berg', 'Kalt och stenigt', 'Brant med djupa raviner'],
     'Där är landskapet mest platt, med några låga kullar.', 'スコーネはほとんど{平|たい}らで、{低|ひく}い{丘|おか}がいくつかあるだけです。'),
  ch('q2', 'usage', 'Vad är en ravin?', ['En djup och smal plats med branta sidor', 'En låg och rund kulle', 'Ett högt och kalt fjäll', 'En stor sjö'],
     'Där har vatten under lång tid grävt sig djupt ner i berget.', '「ravin」は、{水|みず}が{長|なが}い{時間|じかん}をかけて{深|ふか}く{削|けず}った、{狭|せま}くて{険|けわ}しい{谷|たに}です。'),
  tf('q3', 'detail', 'Längst ner på berget växte det inga träd.', False,
     'Längst ner växte det björkar, men högre upp tog träden slut.', 'ふもとにはシラカバが{生|は}えていましたが、{上|うえ}のほうでは{木|き}がなくなりました。'),
  ch('q4', 'inference', 'Varför vill Yuki aldrig prova att klättra som bergsbestigarna?', ['Bergväggen är nästan lodrät', 'Hon har inget rep', 'Det är för kallt', 'Nils vill inte'],
     'De skulle klättra uppför en bergvägg som var nästan lodrät.', '{登山家|とざんか}たちが{登|のぼ}ろうとしていた{岩壁|がんぺき}は、ほとんど{垂直|すいちょく}だったからです。'),
  tf('q5', 'inference', 'Yuki tyckte om fjällen.', True,
     'Hon tänkte att hon nog skulle komma tillbaka till fjällen igen.', 'また{来|き}たいと{思|おも}ったので、{山|やま}が{気|き}に{入|い}ったのです。')])
conv = ('Ni pratar om berg, kullar och fjäll som ni har sett eller vill se.',
 ['Finns det berg eller kullar där du har bott?', 'Har du gått upp på ett högt berg? Hur var det?',
  'Skulle du vilja klättra på en lodrät bergvägg? Varför eller varför inte?', 'Vilket berg i världen skulle du helst vilja se?'])
vd(121, 'branta-berg-och-djupa-raviner', 'Branta berg och djupa raviner', '{険|けわ}しい{山|やま}と{深|ふか}い{谷|たに}',
   'Lär dig beskriva berg, kullar och raviner, säga hur brant eller stenigt det är och berätta om en vandring i fjällen.',
   '{山|やま}や{丘|おか}、{峡谷|きょうこく}のようすを{描写|びょうしゃ}し、どのくらい{急|きゅう}か、{石|いし}が{多|おお}いかを{言|い}い、{山歩|やまある}きの{話|はなし}ができるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'landskap'])
