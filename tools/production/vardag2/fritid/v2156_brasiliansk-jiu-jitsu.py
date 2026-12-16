import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.markkamp.1', defSv='När två personer brottas med varandra liggande eller sittande på mattan.',
    defJa='{二人|ふたり}がマットの{上|うえ}で{寝|ね}たり{座|すわ}ったりした{状態|じょうたい}で{組|く}み{合|あ}うこと。')
fix('s.självförsvar.1', defSv='När man skyddar sig själv om någon försöker skada en.',
    defJa='{誰|だれ}かに{危害|きがい}を{加|くわ}えられそうになったときに、{自分|じぶん}の{身|み}を{守|まも}ること。')

reading = ('Johan på mattan', [
 'Johan är fyrtiofem år och har aldrig tränat någon kampsport. En vän tipsar om brasiliansk jiu-jitsu. – Det passar alla, även den som inte är så stark, säger vännen.',
 'Jiu-jitsu är nästan bara markkamp. Man börjar ofta på knä och försöker sedan komma ovanpå. Den som ligger ovanpå är ofta i överläge, och den som ligger under på rygg är i underläge. Men den som kan mycket kan vända på kampen även underifrån.',
 'Elin, som leder träningen, är liten, men Johan kommer inte upp när hon håller honom. – Jag använder min kroppsvikt och hävstång, inte min styrka, förklarar hon. Johan svettas och glömmer att andas.',
 'Säkerheten är viktig. Om ett lås på armen eller ett benlås gör ont, ska man ge upp genom att knacka med handen på motståndaren eller på mattan. Då släpper den andra direkt. Nybörjare övar lugnt och går aldrig in med full kraft.',
 'Efter ett halvår har Johan fått mer tålamod. Han vet att det tar många år att bli riktigt bra. Många tränar också jiu-jitsu som självförsvar. Sporten utvecklades i Brasilien, men den har sina rötter i Japan.',
 ], [
  ch('q1', 'detail', 'Vad säger vännen om jiu-jitsu?', ['Det passar alla, även den som inte är stark.', 'Det är bara för unga.', 'Man måste vara mycket stark.', 'Det är farligare än boxning.'],
     '– Det passar alla, även den som inte är så stark, säger vännen.', '{力|ちから}が{強|つよ}くない{人|ひと}にも{向|む}いている、と{言|い}っています。'),
  ch('q2', 'detail', 'Vem är oftast i överläge i jiu-jitsu?', ['Den som ligger ovanpå', 'Den som ligger på rygg', 'Den som är längst', 'Den som är äldst'],
     'Den som ligger ovanpå är ofta i överläge, och den som ligger under på rygg är i underläge.', '{上|うえ}にいる{人|ひと}が{優勢|ゆうせい}なことが{多|おお}いです。'),
  ch('q3', 'usage', 'Hur ger man upp i jiu-jitsu?', ['Man knackar med handen.', 'Man ropar på domaren.', 'Man ställer sig upp.', 'Man går av mattan.'],
     'Om ett lås på armen eller ett benlås gör ont, ska man ge upp genom att knacka med handen på motståndaren eller på mattan.', '{相手|あいて}かマットを{手|て}でたたいて、{降参|こうさん}の{合図|あいず}をします。'),
  tf('q4', 'detail', 'Elin använder mest sin styrka när hon håller Johan.', False,
     '– Jag använder min kroppsvikt och hävstång, inte min styrka, förklarar hon.', '{力|ちから}ではなく、{体重|たいじゅう}とてこを{使|つか}います。'),
  tf('q5', 'inference', 'Johan tror att man kan bli riktigt bra på jiu-jitsu på kort tid.', False,
     'Han vet att det tar många år att bli riktigt bra.', '{本当|ほんとう}にうまくなるには{何年|なんねん}もかかることを、ヨハンは{知|し}っています。'),
 ])
conv = ('Ni pratar om jiu-jitsu, självförsvar och om att börja med en ny sport som vuxen.',
 ['Vad tror du är svårast när man börjar med en kampsport som vuxen?', 'Tycker du att alla borde lära sig lite självförsvar? Varför?', 'Har du varit i överläge eller underläge i en match, ett spel eller en diskussion? Vad hände?', 'Vilken sport har krävt mest tålamod av dig?'])
v2(156, 'brasiliansk-jiu-jitsu', 'Brasiliansk jiu-jitsu', 'ブラジリアン{柔術|じゅうじゅつ}',
   'Lär dig berätta hur jiu-jitsu går till på mattan, vad det betyder att vara i överläge eller underläge och hur man ger upp på ett säkert sätt.',
   '{柔術|じゅうじゅつ}がマットの{上|うえ}でどう{行|おこな}われるか、{優勢|ゆうせい}や{劣勢|れっせい}とはどういうことか、{安全|あんぜん}に{降参|こうさん}するにはどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'kampsport', 'jiu-jitsu'])
