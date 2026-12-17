import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.spor.1', explanation={
 'sv': 'Sporer är svampens sätt att sprida sig, ungefär som frön hos växter. De är så små att man inte kan se en enda spor med ögat. Hos svamparna i skogen bildas sporerna på undersidan av hatten, och vinden bär dem långt bort.',
 'ja': '「spor（{胞子|ほうし}）」は、{植物|しょくぶつ}の{種|たね}のように、きのこが{増|ふ}えるためのものです。とても{小|ちい}さいので、{一|ひと}つだけでは{目|め}に{見|み}えません。{森|もり}のきのこでは、{胞子|ほうし}は{傘|かさ}の{裏側|うらがわ}でつくられ、{風|かぜ}に{乗|の}って{遠|とお}くまで{運|はこ}ばれます。'})
reading = ('Svampar och hur smitta sprids', [
 'En svamp i skogen är bara en liten del av hela svampen. Den största delen finns under marken. Där växer tusentals tunna svamptrådar, som tar upp näring ur jorden. Det man plockar är den del som sprider sporer. En spor är så liten att man inte kan se den med ögat, och vinden kan bära den mycket långt.',
 'Mögel är också svampar. Det mesta mögel vill man inte äta, men det finns undantag. I blåmögelost har man blandat in ett mögel som ger osten blå ränder och en stark smak.',
 'Vissa svampar kan växa på människor. Fotsvamp är vanligt mellan tårna. Huden blir vit och spricker, och det kliar. Om svampen kommer in i en nagel, kallas det nagelsvamp. Nageln blir då gul och tjock, och det kan ta mer än ett år att bli av med den. Även växter kan få svampsjukdomar. Mjöldagg gör att bladen på till exempel gurkor och rosor ser ut som om någon har strött mjöl på dem.',
 'Hur kommer en smitta från en person till en annan? Det kallas smittväg, och olika sjukdomar har olika smittvägar. Fotsvamp sprids ofta på våta golv, till exempel i duschen i en simhall. Förkylning och influensa sprids i stället ofta genom droppsmitta. När någon hostar eller nyser, kommer små droppar ut ur munnen och näsan, och andra kan andas in dem.',
 'Därför lär man barn i Sverige att hosta och nysa i armvecket och inte i handen. Om smittan hamnar i armvecket, kommer den inte vidare till dörrhandtag och andra saker som många tar i. Det är ett enkelt sätt att skydda andra.'],
 [ch('q1', 'detail', 'Var finns den största delen av en svamp i skogen?', ['Under marken', 'I hatten', 'I sporerna', 'På trädens blad'],
     'Den största delen finns under marken.', 'きのこのいちばん{大|おお}きな{部分|ぶぶん}は{地面|じめん}の{下|した}にあります。'),
  tf('q2', 'detail', 'Det går snabbt att bli av med nagelsvamp.', False,
     'Nageln blir då gul och tjock, och det kan ta mer än ett år att bli av med den.', '{爪水虫|つめみずむし}が{治|なお}るまでに1{年|ねん}{以上|いじょう}かかることがあります。'),
  ch('q3', 'usage', 'Vilket ord beskriver hur en sjukdom sprids?', ['Smittväg', 'Svamptråd', 'Armveck', 'Mjöldagg'],
     'Hur kommer en smitta från en person till en annan? Det kallas smittväg, och olika sjukdomar har olika smittvägar.', '{病気|びょうき}がどのように{人|ひと}から{人|ひと}へうつるかを「smittväg（{感染経路|かんせんけいろ}）」と{言|い}います。'),
  ch('q4', 'detail', 'Var sprids fotsvamp ofta?', ['På våta golv', 'Genom små droppar i luften', 'Genom mat', 'Från växter'],
     'Fotsvamp sprids ofta på våta golv, till exempel i duschen i en simhall.', '{水虫|みずむし}は、プールのシャワーなど{濡|ぬ}れた{床|ゆか}でよくうつります。'),
  tf('q5', 'inference', 'Den som hostar i armvecket gör det svårare för smittan att komma till dörrhandtag.', True,
     'Om smittan hamnar i armvecket, kommer den inte vidare till dörrhandtag och andra saker som många tar i.', '{肘|ひじ}の{内側|うちがわ}で{咳|せき}をすれば、ドアの{取|と}っ{手|て}などに{病原体|びょうげんたい}がつきにくくなります。')])
conv = ('Ni pratar om svampar, mögel och om hur man undviker att bli smittad.',
 ['Tycker du om blåmögelost eller annan mat med mögel? Varför?', 'Hur lär man barn i Japan att hosta och nysa?',
  'Vad gör du för att inte få fotsvamp i en simhall eller på ett varmt bad?', 'Vilka smittvägar tycker du är svårast att skydda sig mot?'])
fd(253, 'svampar-sporer-och-smittvagar', 'Svampar, sporer och smittvägar', '{菌類|きんるい}、{胞子|ほうし}、{感染経路|かんせんけいろ}',
   'Lär dig berätta hur svampar växer och sprider sig och vilka besvär de kan ge, och förklara hur smitta går från en person till en annan.',
   '{菌類|きんるい}がどのように{育|そだ}って{広|ひろ}がり、どんな{困|こま}ったことを{起|お}こすかを{話|はな}し、{病気|びょうき}が{人|ひと}から{人|ひと}へどううつるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'svampar', 'smitta'])
