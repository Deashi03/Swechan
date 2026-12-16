import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bergsman.1', explanation={'sv': 'En bergsman var en bonde i Bergslagen, ett område med mycket järn och koppar i berget. Bergsmännen hade en gård men arbetade också i gruvan och smälte järn. De var ofta rika och vana att bestämma själva, och de var viktiga i flera uppror under medeltiden.',
 'ja': '「bergsman」は、{山|やま}に{鉄|てつ}や{銅|どう}が{多|おお}いベリスラーゲン{地方|ちほう}の{農民|のうみん}でした。{農場|のうじょう}をもちながら、{鉱山|こうざん}で{働|はたら}き、{鉄|てつ}を{溶|と}かして{作|つく}りました。{豊|ゆた}かで、{自分|じぶん}たちのことは{自分|じぶん}たちで{決|き}めるのに{慣|な}れた{人|ひと}が{多|おお}く、{中世|ちゅうせい}のいくつもの{反乱|はんらん}で{大切|たいせつ}な{役割|やくわり}を{果|は}たしました。'})
fix('s.amnesti.1', defSv='När staten eller den som styr bestämmer att personer inte ska straffas för vissa brott.')
reading = ('Tre riken och en kung', [
 'År 1397 kröntes den unge Erik av Pommern i Kalmar. Han blev kung över Danmark, Norge och Sverige. Bakom unionen stod drottning Margareta, som var hans släkting och den som hade mest makt i Norden. Länderna skulle ha en gemensam unionskung men behålla sina egna lagar. Den här unionen kallas i dag Kalmarunionen.',
 'Många i Sverige blev snart missnöjda. Unionskungen bodde oftast i Danmark och styrde Sverige genom fogdar, och skatterna var höga. Kungens krig störde också handeln med hansestäderna, där bergsmännen sålde sitt järn. År 1434 började ett stort uppror i Bergslagen, och Engelbrekt Engelbrektsson blev dess ledare. Bondeupproret spred sig över landet, och bönderna tog många av fogdarnas borgar.',
 'Efter upproret var unionen svag. Under långa perioder hade Sverige ingen egen kung. I stället styrde en riksföreståndare tillsammans med riksrådet. Den mest kända är Sten Sture den äldre, som besegrade en armé från Danmark vid Brunkeberg i Stockholm år 1471.',
 'År 1520 erövrade Danmarks kung Kristian II Sverige. I november var det kröning i Stockholm, och Kristian lovade amnesti åt sina gamla fiender. Men bara några dagar efter kröningen lät han avrätta omkring 80 personer, bland dem två biskopar och många adelsmän. De dömdes som kättare. Det som hände kallas Stockholms blodbad.',
 'En ung adelsman, Gustav Eriksson, vars far hade dödats i blodbadet, samlade bönder och bergsmän i Dalarna. Hans befrielsekrig varade i två år, och hansestaden Lübeck hjälpte honom med pengar och skepp. Den 6 juni 1523 valdes han till kung i Strängnäs. Vi känner honom i dag som Gustav Vasa. Unionen var slut. Knappt hundra år senare började stormaktstiden, när kungen och fältherren Gustav II Adolf gjorde Sverige till en stormakt i norra Europa.',
 ], [
  ch('q1', 'detail', 'Var kröntes Erik av Pommern år 1397?', ['I Kalmar', 'I Stockholm', 'I Strängnäs', 'I Lübeck'],
     'År 1397 kröntes den unge Erik av Pommern i Kalmar.', 'エーリク・アヴ・ポンメルンはカルマルで{戴冠|たいかん}しました。', correct=3),
  ch('q2', 'inference', 'Varför var många i Sverige missnöjda med unionen?', ['Kungen bodde i Danmark och skatterna var höga', 'Kungen ville inte ha någon kyrka', 'Bergsmännen fick inte sälja järn till någon', 'Sverige fick ingen ärkebiskop'],
     'Unionskungen bodde oftast i Danmark och styrde Sverige genom fogdar, och skatterna var höga.', '{王|おう}がデンマークに{住|す}み、{税|ぜい}が{高|たか}かったからです。', correct=3),
  ch('q3', 'usage', 'Vad gjorde Kristian II efter att han hade lovat amnesti?', ['Han lät avrätta omkring 80 personer', 'Han lämnade Sverige', 'Han gav bergsmännen lägre skatt', 'Han valde en riksföreståndare'],
     'Men bara några dagar efter kröningen lät han avrätta omkring 80 personer, bland dem två biskopar och många adelsmän.', '{恩赦|おんしゃ}を{約束|やくそく}したのに、{約|やく}80{人|にん}を{処刑|しょけい}させました。', correct=1),
  tf('q4', 'detail', 'Hansestaden Lübeck hjälpte Gustav Eriksson i kriget.', True,
     'Hans befrielsekrig varade i två år, och hansestaden Lübeck hjälpte honom med pengar och skepp.', 'リューベックはお{金|かね}と{船|ふね}で{彼|かれ}を{助|たす}けました。'),
  tf('q5', 'inference', 'Under Kalmarunionen hade Sverige alltid en egen kung.', False,
     'Under långa perioder hade Sverige ingen egen kung.', '{長|なが}い{期間|きかん}、スウェーデンには{自分|じぶん}たちの{王|おう}がいませんでした。'),
 ])
conv = ('Ni pratar om Kalmarunionen och om varför den tog slut.',
 ['Vad är bra och dåligt med att flera länder har en gemensam kung?', 'Varför tror du att Kristian II först lovade amnesti?', 'Finns det ett befrielsekrig eller ett stort uppror i ditt lands historia?', 'Hur viktig är självständighet för ett land, tycker du?'])
fd(76, 'kalmarunionen', 'Kalmarunionen', 'カルマル{同盟|どうめい}',
   'Lär dig varför Danmark, Norge och Sverige fick en gemensam kung år 1397 och varför många i Sverige blev missnöjda med unionen. Du får också veta vad som hände vid Stockholms blodbad och hur Gustav Vasa blev kung.',
   '1397{年|ねん}にデンマーク、ノルウェー、スウェーデンがなぜ{共通|きょうつう}の{王|おう}をもつことになったのか、そしてなぜスウェーデンの{多|おお}くの{人|ひと}がこの{同盟|どうめい}に{不満|ふまん}をもったのかを{学|まな}びます。また、ストックホルムの{血浴|けつよく}で{何|なに}が{起|お}こったか、グスタフ・ヴァーサがどのように{王|おう}になったかもわかります。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'makt'])
