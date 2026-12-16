import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från rekryt till överste', [
 'I en armé på 1600- och 1700-talet visste alla vem som fick ge order. Varje regemente leddes av en överste, som ofta var adelsman. Varje kompani hade en kapten, och närmast under honom stod en löjtnant, som tog över när kaptenen inte var där.',
 'Den lägsta officeren var fänriken. Ordet kommer av fana, och förr var det fänrikens uppgift att bära kompaniets fana i striden. Det var en stor ära, och fänriken var ofta mycket ung. Om han skötte sig bra kunde översten efter några år befordra honom till löjtnant eller kapten.',
 'Före 1700-talet fanns det inga fasta gradbeteckningar på kläderna. Officerarna visade sin grad på andra sätt, till exempel med ett fint band runt midjan. Varje ny soldat fick i stället en mundering av armén: rock, byxor, hatt, skor och en väska. Den skulle hålla i flera år.',
 'I striden var det svårt att höra en röst. Därför hade varje kompani en trumslagare. Olika rytmer på trumman betydde olika order, till exempel att soldaterna skulle samlas eller gå framåt. Trumslagarna var ofta bara tolv eller tretton år gamla.',
 'När soldaterna övade lärde de sig att lyda på kommando. När officeren ropade Giv akt! skulle alla stå helt raka och stilla. På 1600-talet bodde de flesta soldater hemma eller i tält, men under 1700- och 1800-talet blev det vanligt att de bodde i en kasern, där de också övade varje dag.',
 ], [
  ch('q1', 'detail', 'Vem ledde ett regemente?', ['En överste', 'En fänrik', 'En löjtnant', 'En trumslagare'],
     'Varje regemente leddes av en överste, som ofta var adelsman.', 'それぞれの{連隊|れんたい}は、たいてい{貴族|きぞく}である{大佐|たいさ}が{率|ひき}いていました。'),
  tf('q2', 'usage', 'Förr var det fänrikens uppgift att bära fanan.', True,
     'Ordet kommer av fana, och förr var det fänrikens uppgift att bära kompaniets fana i striden.', 'この{言葉|ことば}は「fana（{旗|はた}）」から{来|き}ていて、{昔|むかし}は{戦|たたか}いで{中隊|ちゅうたい}の{旗|はた}を{持|も}つのが{少尉|しょうい}の{役目|やくめ}でした。'),
  ch('q3', 'detail', 'Hur visade officerarna sin grad före 1700-talet?', ['Till exempel med ett fint band runt midjan', 'Med stjärnor på kragen', 'Med en egen trumma', 'Med en röd hatt'],
     'Officerarna visade sin grad på andra sätt, till exempel med ett fint band runt midjan.', '{将校|しょうこう}たちは、たとえば{腰|こし}に{立派|りっぱ}な{帯|おび}を{巻|ま}くなど、ほかの{方法|ほうほう}で{階級|かいきゅう}を{示|しめ}しました。'),
  ch('q4', 'inference', 'Varför hade varje kompani en trumslagare?', ['Det var svårt att höra en röst i striden', 'Soldaterna ville ha musik', 'Trumman skrämde hästarna', 'Trumslagaren bar fanan'],
     'I striden var det svårt att höra en röst.', '{戦|たたか}いの{最中|さいちゅう}には、{人|ひと}の{声|こえ}を{聞|き}き{取|と}るのが{難|むずか}しかったのです。'),
  tf('q5', 'detail', 'På 1600-talet bodde de flesta soldater i en kasern.', False,
     'På 1600-talet bodde de flesta soldater hemma eller i tält, men under 1700- och 1800-talet blev det vanligt att de bodde i en kasern, där de också övade varje dag.', '1600{年代|ねんだい}には、ほとんどの{兵士|へいし}は{自宅|じたく}かテントで{暮|く}らしていましたが、1700{年代|ねんだい}から1800{年代|ねんだい}には{兵舎|へいしゃ}に{住|す}むことが{一般的|いっぱんてき}になりました。'),
 ])
conv = ('Ni pratar om hur livet var för soldater och officerare förr.',
 ['Varför tror du att fänrikarna ofta var så unga?', 'Vad tycker du om att barn arbetade som trumslagare?', 'Finns det ord i japanska för grader i armén som liknar de svenska?', 'Hur tror du att livet i en kasern var?'])
fd(419, 'officerare-grader-och-kommandon', 'Officerare, grader och kommandon', '{将校|しょうこう}、{階級|かいきゅう}、{号令|ごうれい}',
   'Lär dig vilka grader som fanns i en armé på 1600- och 1700-talet och hur man gav order i striden. Du kan också beskriva hur soldaterna bodde och vad de fick av armén.',
   '1600{年代|ねんだい}と1700{年代|ねんだい}の{軍隊|ぐんたい}にどんな{階級|かいきゅう}があり、{戦|たたか}いの{中|なか}でどのように{命令|めいれい}を{出|だ}したかを{学|まな}びます。また、{兵士|へいし}たちがどこに{住|す}み、{軍|ぐん}から{何|なに}を{受|う}け{取|と}ったかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'krig', '1600-talet'])
