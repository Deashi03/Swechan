import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Det som isen lämnade kvar', [
 'Under de senaste miljoner åren har jorden haft många istider. Mellan dem har det kommit varmare perioder. En sådan mellanistid varar ofta i några tiotusen år. Vi lever själva i en mellanistid, som började när den senaste inlandsisen smälte för ungefär tolvtusen år sedan.',
 'Hur vet man hur klimatet var för länge sedan? En viktig källa är iskärnor. Forskare borrar upp långa, runda stavar av is ur inlandsisen på Antarktis eller Grönland. I isen finns små luftbubblor som har stängts in när snön blev till is. Luften i varje luftbubbla visar hur mycket koldioxid det fanns i atmosfären just då. De äldsta iskärnorna visar klimatet för mer än 800 000 år sedan.',
 'En inlandsis som rör sig kan föra med sig stenar, grus, sand och lera. När isen smälter blir allt detta liggande kvar som morän. Morän är den vanligaste jordarten i Sverige. Den är osorterad, vilket betyder att stora och små stenar ligger blandade. Stenarna i morän är ofta kantiga, eftersom de inte har rullat i vatten.',
 'Om isens kant står stilla länge, samlas mycket morän framför den. Då bildas en ändmorän, en lång och låg rygg i landskapet. Ändmoränerna visar alltså var kanten på isen har legat.',
 'Isen kunde också flytta riktigt stora stenblock. Ett flyttblock är ett block som isen har burit långt bort från den plats där det kommer ifrån. Förr trodde många att jättar hade kastat de stora stenarna. I dag kan geologerna ofta se vilket berg ett flyttblock kommer ifrån.'],
 [ch('q1', 'detail', 'Vad visar luften i en luftbubbla i en iskärna?', ['Hur mycket koldioxid det fanns i atmosfären', 'Hur gammal isen är', 'Hur tjock inlandsisen var', 'Hur mycket snö som föll varje år'],
     'Luften i varje luftbubbla visar hur mycket koldioxid det fanns i atmosfären just då.', 'それぞれの{気泡|きほう}の{空気|くうき}は、その{時代|じだい}に{大気|たいき}にどれだけ{二酸化炭素|にさんかたんそ}があったかを{示|しめ}します。'),
  tf('q2', 'detail', 'Vi lever i dag i en istid.', False,
     'Vi lever själva i en mellanistid, som började när den senaste inlandsisen smälte för ungefär tolvtusen år sedan.', 'わたしたちは{今|いま}、{間氷期|かんぴょうき}に{生|い}きています。'),
  ch('q3', 'usage', 'Vad betyder det att morän är osorterad?', ['Stora och små stenar ligger blandade', 'Alla stenar är lika stora', 'Stenarna är runda', 'Moränen ligger i lager'],
     'Den är osorterad, vilket betyder att stora och små stenar ligger blandade.', '{淘汰|とうた}されていないとは、{大|おお}きい{石|いし}と{小|ちい}さい{石|いし}が{混|ま}ざっていることです。'),
  tf('q4', 'inference', 'Stenarna i morän har inte rullat länge i vatten.', True,
     'Stenarna i morän är ofta kantiga, eftersom de inte har rullat i vatten.', '{氷堆石|ひょうたいせき}の{石|いし}は{水|みず}の{中|なか}を{転|ころ}がっていないので、{角|かど}ばっています。'),
  ch('q5', 'inference', 'Vad kan man lära sig av en ändmorän?', ['Var kanten på isen har legat', 'Hur gammal isen är', 'Vilket berg stenarna kommer från', 'Hur mycket koldioxid det fanns'],
     'Ändmoränerna visar alltså var kanten på isen har legat.', '{終堆石|しゅうたいせき}は、{氷|こおり}の{端|はし}がどこにあったかを{示|しめ}しています。')])
conv = ('Ni pratar om istiden och om spår av isen i landskapet.',
 ['Har du sett ett stort flyttblock i naturen? Var?', 'Vilka berättelser om stora stenar finns det i Japan?',
  'Tror du att det kommer en ny istid? Vad skulle hända då?', 'Varför är det viktigt att veta hur klimatet var för länge sedan?'])
fd(518, 'istider-moran-och-flyttblock', 'Istider, morän och flyttblock', '{氷河期|ひょうがき}、{氷堆石|ひょうたいせき}と{迷子石|まいごいし}',
   'Lär dig förklara hur forskare läser av klimatet i isen och beskriva vad inlandsisen lämnade kvar i det svenska landskapet.',
   '{研究者|けんきゅうしゃ}が{氷|こおり}から{昔|むかし}の{気候|きこう}をどう{読|よ}み{取|と}るかを{説明|せつめい}し、{大陸氷河|たいりくひょうが}がスウェーデンの{風景|ふうけい}に{何|なに}を{残|のこ}したかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'istid'])
