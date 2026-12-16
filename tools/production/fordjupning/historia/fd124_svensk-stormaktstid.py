import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.regalskepp.1', defSv='Förr: ett av de största och finaste krigsskeppen som kungen hade.',
 defJa='{昔|むかし}、{王|おう}が{持|も}っていた{軍艦|ぐんかん}の{中|なか}でいちばん{大|おお}きくて{立派|りっぱ}なもの。')
fix('s.landvinning.2', examples=[
 {'sv': 'Den nya medicinen var en av vetenskapens stora landvinningar.', 'ja': 'その{新|あたら}しい{薬|くすり}は、{科学|かがく}の{大|おお}きな{進歩|しんぽ}の{一|ひと}つでした。'},
 {'sv': 'Forskarna har gjort nya landvinningar inom fysiken.', 'ja': '{研究者|けんきゅうしゃ}たちは{物理学|ぶつりがく}で{新|あたら}しい{成果|せいか}をあげました。'}])
fix('s.indelningsverk.1', explanation={'sv': 'Indelningsverket infördes av Karl XI på 1680-talet och fanns kvar i nästan två hundra år. I stället för att betala skatt för armén skulle bönderna i varje område hålla en soldat. Soldaten fick ett litet hus och lite mark att bo på och övade med andra soldater några veckor varje år. Man brukar säga indelningsverket i bestämd form.',
 'ja': '「indelningsverk」は、1680{年代|ねんだい}にカール11{世|せい}が{導入|どうにゅう}し、{約|やく}200{年|ねん}{続|つづ}いた{制度|せいど}です。{農民|のうみん}は{軍|ぐん}のために{税金|ぜいきん}を{払|はら}う{代|か}わりに、{地域|ちいき}ごとに{兵士|へいし}を{一人|ひとり}{養|やしな}いました。{兵士|へいし}は{住|す}むための{小|ちい}さな{家|いえ}と{少|すこ}しの{土地|とち}をもらい、{毎年|まいとし}{数週間|すうしゅうかん}、ほかの{兵士|へいし}たちと{一緒|いっしょ}に{訓練|くんれん}しました。ふつうは{定形|ていけい}で「indelningsverket」と{言|い}います。'})
reading = ('Ett litet land blir en stormakt', [
 'Under 1600-talet blev Sverige en stormakt i norra Europa. Tiden från 1611 till 1721 kallas stormaktstiden. Den började när Gustav II Adolf blev kung år 1611, bara sexton år gammal. Han var en skicklig fältherre, och han styrde landet tillsammans med rikskanslern Axel Oxenstierna.',
 'Krigen krävde många soldater och mycket pengar. Genom utskrivning måste bönderna ge unga män till armén, och många kom aldrig hem igen. År 1628 skulle det nya regalskeppet Vasa visa hela världen Sveriges makt. Men skeppet sjönk i Stockholm redan på sin första resa.',
 'År 1630 gick Sverige in i trettioåriga kriget i Tyskland. Två år senare stupade Gustav II Adolf i slaget vid Lützen. Hans dotter Kristina var bara ett barn, och därför styrde en förmyndarregering med Oxenstierna. Kriget slutade år 1648 med freden i Westfalen, och Sverige fick land i norra Tyskland, bland annat en del av Pommern. Kristina abdikerade år 1654 och flyttade senare till Rom.',
 'Sverige fortsatte att erövra land. Genom fredsavtalet i Roskilde år 1658 fick Sverige Skåne, Halland, Blekinge och Bohuslän från Danmark och Norge. Det var de viktigaste landvinningarna, och de nya provinserna är fortfarande en del av Sverige. Under Karl XI fick kungen envälde. Genom reduktionen tog staten tillbaka mycket jord från adeln, och med indelningsverket fick armén fasta soldater.',
 'Karl XII var i krig under nästan hela sin tid som kung. Hans armé led ett stort nederlag vid Poltava i dagens Ukraina år 1709, och kungen dog i Norge år 1718. När kriget slutade år 1721 hade Sverige förlorat många av sina områden på andra sidan Östersjön. Stormaktstiden var slut, och sedan kom frihetstiden, när riksdagen fick mer makt än kungen.',
 ], [
  ch('q1', 'detail', 'Hur gammal var Gustav II Adolf när han blev kung?', ['Sexton år', 'Sex år', 'Trettio år', 'Tjugo år'],
     'Den började när Gustav II Adolf blev kung år 1611, bara sexton år gammal.', '{王|おう}になったとき、16{歳|さい}でした。', correct=0),
  ch('q2', 'detail', 'Vad hände med regalskeppet Vasa?', ['Det sjönk på sin första resa', 'Det vann ett stort slag', 'Det seglade till Rom', 'Det fick fler kanoner'],
     'Men skeppet sjönk i Stockholm redan på sin första resa.', 'ヴァーサ{号|ごう}は{最初|さいしょ}の{航海|こうかい}で{沈|しず}みました。', correct=2),
  ch('q3', 'inference', 'Varför styrde en förmyndarregering efter år 1632?', ['Kristina var bara ett barn', 'Kristina hade abdikerat', 'Oxenstierna var kung', 'Kriget var slut'],
     'Hans dotter Kristina var bara ett barn, och därför styrde en förmyndarregering med Oxenstierna.', 'クリスティーナがまだ{子|こ}どもだったからです。', correct=2),
  tf('q4', 'detail', 'Skåne blev svenskt genom ett fredsavtal år 1658.', True,
     'Genom fredsavtalet i Roskilde år 1658 fick Sverige Skåne, Halland, Blekinge och Bohuslän från Danmark och Norge.', '1658{年|ねん}のロスキレ{条約|じょうやく}で、スウェーデンはスコーネを{得|え}ました。'),
  tf('q5', 'inference', 'Efter år 1721 var Sverige en ännu större stormakt än förut.', False,
     'När kriget slutade år 1721 hade Sverige förlorat många av sina områden på andra sidan Östersjön.', '1721{年|ねん}に{多|おお}くの{領土|りょうど}を{失|うしな}い、{大国時代|たいこくじだい}は{終|お}わりました。'),
 ])
conv = ('Ni pratar om stormaktstiden och om vad krigen betydde för vanliga människor.',
 ['Vad tror du att bönderna tyckte om utskrivningen?', 'Varför tror du att en drottning kunde vilja abdikera?', 'Var stormaktstiden en bra eller dålig tid för Sverige, tycker du?', 'Har ditt land haft en tid när det var en stormakt?'])
fd(124, 'svensk-stormaktstid', 'Svensk stormaktstid', 'スウェーデンの{大国時代|たいこくじだい}',
   'Lär dig hur Sverige blev en stormakt i norra Europa under 1600-talet och varför stormaktstiden tog slut år 1721. Du får veta vad krigen kostade, vilka områden Sverige vann och förlorade och hur kungen fick mer makt.',
   '1600{年代|ねんだい}にスウェーデンがどのように{北|きた}ヨーロッパの{大国|たいこく}になり、なぜ1721{年|ねん}に{大国時代|たいこくじだい}が{終|お}わったのかを{学|まな}びます。{戦争|せんそう}にどれだけの{犠牲|ぎせい}がかかったか、スウェーデンがどの{地域|ちいき}を{得|え}て、どの{地域|ちいき}を{失|うしな}ったか、そして{王|おう}がどのように{力|ちから}を{強|つよ}めたかがわかります。',
   'B2', reading, conv, tags=['historia', 'stormaktstiden', 'krig'])
