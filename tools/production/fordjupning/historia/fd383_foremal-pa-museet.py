import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad var det till för?', [
 'Hur vet man vad ett gammalt föremål användes till? Ibland är svaret lätt: en kniv var gjord för att skära med. Men många föremål har mer än en funktion, och då måste forskarna leta efter ledtrådar.',
 'Ett vardagsföremål skulle vara praktiskt. Forskare tittar på bruksspår i mikroskop. Små repor på en kniv eller en sten kan visa om den användes till kött, trä eller skinn. Andra föremål var lyxföremål. Ett svärd med guld visade att ägaren var rik och viktig, och vissa föremål lades i en sjö som en gåva till gudarna och användes aldrig.',
 'Föremålets ursprung är också viktigt. Var låg tillverkningsorten? Var det en importvara som kom längs en handelsväg? På en liten ö nära Stockholm hittade man på 1950-talet en liten Buddha av brons. Den gjordes troligen i norra Indien eller Pakistan för ungefär 1 500 år sedan.',
 'När ett föremål kommer till ett museum vill man också känna till dess proveniens: var det hittades och vilka ägare det har haft sedan dess. Om proveniensen är okänd kan föremålet vara en förfalskning eller ha kommit till museet på ett sätt som inte är tillåtet.',
 'Sedan ska föremålen visas för publiken. En ny utställning öppnar ofta med en vernissage, och ibland skickas den vidare som en vandringsutställning till museer i andra städer. Besökarna kan lyssna på en ljudguide som berättar om föremålen, och en museivakt ser till att ingen rör eller tar något.',
 ], [
  ch('q1', 'detail', 'Vad kan bruksspår visa?', ['Hur ett föremål har använts', 'Vad föremålet kostade', 'Vem som köpte föremålet', 'Vilken färg föremålet hade'],
     'Små repor på en kniv eller en sten kan visa om den användes till kött, trä eller skinn.', 'ナイフや{石|いし}の{小|ちい}さな{傷|きず}から、{肉|にく}、{木|き}、{皮|かわ}のどれに{使|つか}われたかがわかります。'),
  tf('q2', 'inference', 'Alla föremål som man hittar har använts i vardagen.', False,
     'Ett svärd med guld visade att ägaren var rik och viktig, och vissa föremål lades i en sjö som en gåva till gudarna och användes aldrig.', '{金|きん}の{剣|けん}は{持|も}ち{主|ぬし}が{豊|ゆた}かで{重要|じゅうよう}な{人|ひと}であることを{示|しめ}し、{神々|かみがみ}への{贈|おく}り{物|もの}として{湖|みずうみ}に{沈|しず}められ、{一度|いちど}も{使|つか}われなかった{物|もの}もありました。'),
  ch('q3', 'detail', 'Var gjordes troligen den lilla figuren av Buddha?', ['I norra Indien eller Pakistan', 'Nära Stockholm', 'I Japan', 'I Kina'],
     'Den gjordes troligen i norra Indien eller Pakistan för ungefär 1 500 år sedan.', 'それはおそらく{約|やく}1500{年前|ねんまえ}に、インド{北部|ほくぶ}かパキスタンで{作|つく}られました。'),
  ch('q4', 'usage', 'Vad betyder ett föremåls proveniens?', ['Var det hittades och vilka som har ägt det', 'Hur gammalt det är', 'Vad det är gjort av', 'Hur mycket det väger'],
     'När ett föremål kommer till ett museum vill man också känna till dess proveniens: var det hittades och vilka ägare det har haft sedan dess.', '{博物館|はくぶつかん}に{物|もの}が{来|く}るときには、その{来歴|らいれき}、つまりどこで{見|み}つかり、その{後|あと}だれが{持|も}っていたかを{知|し}りたいのです。'),
  tf('q5', 'usage', 'En vandringsutställning visas bara på ett enda museum.', False,
     'En ny utställning öppnar ofta med en vernissage, och ibland skickas den vidare som en vandringsutställning till museer i andra städer.', '{新|あたら}しい{展示|てんじ}はよくオープニングで{始|はじ}まり、ときには{巡回展|じゅんかいてん}としてほかの{町|まち}の{博物館|はくぶつかん}へ{送|おく}られます。'),
 ])
conv = ('Ni pratar om föremål från förr och om att besöka museer.',
 ['Vilket föremål från ett museum minns du bäst? Varför?', 'Lyssnar du på en ljudguide när du går på museum? Varför eller varför inte?', 'Vad tycker du att ett museum ska göra med föremål som har en okänd proveniens?', 'Vilka vardagsföremål från vår tid tror du hamnar på museum i framtiden?'])
fd(383, 'foremal-pa-museet', 'Föremål på museet', '{博物館|はくぶつかん}の{収蔵品|しゅうぞうひん}',
   'Lär dig hur forskare tar reda på vad ett föremål användes till och var det gjordes, och varför ett föremåls historia är viktig för ett museum. Du kan också berätta om vad man kan möta när man besöker en utställning.',
   '{研究者|けんきゅうしゃ}が、ある{物|もの}が{何|なに}に{使|つか}われ、どこで{作|つく}られたのかをどのように{調|しら}べるのか、そしてなぜ{物|もの}の{来歴|らいれき}が{博物館|はくぶつかん}にとって{大切|たいせつ}なのかを{学|まな}びます。また、{展示|てんじ}を{見|み}に{行|い}ったときに{出会|であ}うものについても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'arkeologi', 'museum'])
