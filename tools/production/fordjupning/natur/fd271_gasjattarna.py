import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En resa ut i solsystemet', [
 'Av de fyra inre planeterna ligger Mars längst från solen. Ytan ser röd, kall och livlös ut. Men forskarna vill veta om det har funnits liv där för länge sedan, när planeten hade vatten. Därför skickar man robotar som kör runt på ytan och tar jordprov. Proven undersöks med instrument i roboten, och vissa ska en dag tas hem till jorden.',
 'Utanför Mars ligger de fyra yttre planeterna: Jupiter, Saturnus, Uranus och Neptunus. De är mycket större än jorden och har ingen fast yta att landa på. Jupiter och Saturnus är gasjättar. De består mest av väte och helium, och längre in blir gasen så tät att den blir flytande.',
 'På gasjättarna är vädret våldsamt. På Jupiter finns en storm som är större än hela jorden och som har pågått i minst 150 år. Den kallas den stora röda fläcken. En orkan på jorden är farlig, men den varar oftast bara i några dagar eller veckor.',
 'Saturnus är känd för sina ringar. De ser fasta ut i en kikare, men de består av miljarder bitar av is och sten som går runt planeten. Även de andra yttre planeterna har ringar, men de är svåra att se. Uranus och Neptunus är isjättar. De är mindre än gasjättarna och innehåller mer vatten och metan. Det är metan som gör att de ser blå ut.',
 'Längst ut, i solsystemets utkant, finns tusentals mindre himlakroppar av is och sten. Den mest kända är Pluto. Förr räknades Pluto som den nionde planeten, men sedan 2006 kallas den dvärgplanet. Den är rund, men för liten för att räknas som en riktig planet.'],
 [ch('q1', 'detail', 'Varför tar robotarna jordprov på Mars?', ['För att ta reda på om det har funnits liv där', 'För att hitta platser att bygga hus på', 'För att mäta stormarna', 'För att hitta nya månar'],
     'Men forskarna vill veta om det har funnits liv där för länge sedan, när planeten hade vatten.', '{研究者|けんきゅうしゃ}は、{火星|かせい}に{水|みず}があった{昔|むかし}に{生命|せいめい}がいたかどうかを{知|し}りたいのです。'),
  tf('q2', 'detail', 'Man kan landa på ytan av en gasjätte.', False,
     'De är mycket större än jorden och har ingen fast yta att landa på.', '{外側|そとがわ}の{惑星|わくせい}には、{着陸|ちゃくりく}できる{固|かた}い{表面|ひょうめん}がありません。'),
  ch('q3', 'inference', 'Hur skiljer sig stormen på Jupiter från en orkan på jorden?', ['Den har pågått mycket längre', 'Den är mycket mindre', 'Den består av is', 'Den syns bara i kikare'],
     'På Jupiter finns en storm som är större än hela jorden och som har pågått i minst 150 år.', '{木星|もくせい}の{嵐|あらし}は{地球|ちきゅう}より{大|おお}きく、150{年|ねん}{以上|いじょう}{続|つづ}いています。{地球|ちきゅう}のハリケーンは{数日|すうじつ}から{数週間|すうしゅうかん}です。'),
  ch('q4', 'usage', 'Vad består Saturnus ringar av?', ['Bitar av is och sten', 'Väte och helium', 'Metan och vatten', 'Fast is i en enda skiva'],
     'De ser fasta ut i en kikare, men de består av miljarder bitar av is och sten som går runt planeten.', '{土星|どせい}の{環|わ}は、{何十億|なんじゅうおく}もの{氷|こおり}や{石|いし}のかけらでできています。'),
  tf('q5', 'detail', 'Pluto räknas i dag som en dvärgplanet.', True,
     'Förr räknades Pluto som den nionde planeten, men sedan 2006 kallas den dvärgplanet.', '{冥王星|めいおうせい}は2006{年|ねん}から{準惑星|じゅんわくせい}とされています。')])
conv = ('Ni pratar om planeterna och om att utforska rymden.',
 ['Vilken planet skulle du helst vilja se på nära håll? Varför?', 'Tror du att det har funnits liv på Mars?',
  'Har du sett Saturnus eller Jupiter i en kikare?', 'Tycker du att det var rätt att Pluto inte längre räknas som en planet?'])
fd(271, 'gasjattarna', 'Gasjättarna', '{巨大|きょだい}ガス{惑星|わくせい}',
   'Lär dig beskriva planeterna från Mars och utåt, förklara skillnaden mellan gasjättar, isjättar och dvärgplaneter och berätta hur man undersöker dem.',
   '{火星|かせい}から{外側|そとがわ}の{惑星|わくせい}について{説明|せつめい}し、{巨大|きょだい}ガス{惑星|わくせい}、{巨大氷惑星|きょだいこおりわくせい}、{準惑星|じゅんわくせい}の{違|ちが}いと、それらをどう{調|しら}べるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['astronomi', 'planeter'])
