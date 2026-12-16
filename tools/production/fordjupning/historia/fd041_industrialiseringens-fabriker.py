import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.förman.1', explanation={'sv': 'En förman stod mellan arbetarna och fabriksägaren. Förmannen bestämde vem som skulle göra vad och kunde ge straff till den som kom sent. I dag kallas den som har den uppgiften oftast för chef.',
 'ja': '{職長|しょくちょう}は、{労働者|ろうどうしゃ}と{工場主|こうじょうぬし}の{間|あいだ}に{立|た}つ{人|ひと}でした。{誰|だれ}が{何|なに}をするかを{決|き}め、{遅|おく}れて{来|き}た{人|ひと}を{罰|ばっ}することもありました。{今|いま}では、この{役目|やくめ}の{人|ひと}はたいてい「chef（{上司|じょうし}）」と{呼|よ}ばれます。'})
reading = ('Anna i spinneriet', [
 'Industrialiseringen började i Storbritannien i slutet av 1700-talet. James Watt hade gjort ångmaskinen bättre, och nu kunde maskiner göra arbete som människor förut hade gjort för hand. Ångmaskinerna drevs med kol från gruvor.',
 'Till Sverige kom industrialiseringen senare, under 1800-talet. År 1870 flyttade Anna, tolv år gammal, från landet till Norrköping. Hon fick jobb på ett spinneri, där maskinerna gjorde tråd av bomull. Fabriksägaren blev rik, för fabriken tillverkade tusentals meter tråd varje dag.',
 'Det var massproduktion, och fabriksarbetarna var många. Arbetsdagen var tolv timmar lång, och maskinerna gick i skift dygnet runt. Förmannen var sträng. Om Anna kom sent fick hon mindre lön.',
 'Arbetsvillkoren var dåliga. Bullret från maskinerna var så starkt att arbetarna inte kunde höra varandra, och luften var full av damm. Barnarbete var vanligt, och olyckor med maskinerna hände ofta. Först 1881 blev det förbjudet för barn under tolv år att arbeta i fabriker.',
 'Samtidigt byggdes järnvägar genom hela landet. Ånglok drog tåg med varor och människor mellan städerna. Under de följande femtio åren förändrades Sverige mycket, och allt fler människor arbetade i fabriker och industrier i stället för i jordbruket.',
 ], [
  ch('q1', 'detail', 'Vad drev ångmaskinerna?', ['Kol', 'Vind', 'Vatten från floder', 'Människor'],
     'Ångmaskinerna drevs med kol från gruvor.', '{蒸気機関|じょうききかん}は{石炭|せきたん}で{動|うご}いていました。', correct=2),
  ch('q2', 'detail', 'Vad gjorde maskinerna i spinneriet?', ['Tråd av bomull', 'Ånglok', 'Bröd', 'Papper'],
     'Hon fick jobb på ett spinneri, där maskinerna gjorde tråd av bomull.', '{機械|きかい}は{綿|わた}から{糸|いと}を{作|つく}っていました。', correct=1),
  ch('q3', 'usage', 'Vad betyder det att maskinerna gick i skift dygnet runt?', ['Olika grupper arbetade så att maskinerna aldrig stannade', 'Maskinerna stod stilla på natten', 'Arbetarna fick ledigt varje dag', 'Maskinerna flyttades varje dag'],
     'Arbetsdagen var tolv timmar lång, och maskinerna gick i skift dygnet runt.', '{交代|こうたい}で{働|はたら}いたので、{機械|きかい}は{一日中|いちにちじゅう}{止|と}まりませんでした。', correct=1),
  tf('q4', 'detail', 'Barnarbete var förbjudet när Anna började i spinneriet.', False,
     'Först 1881 blev det förbjudet för barn under tolv år att arbeta i fabriker.', '{児童労働|じどうろうどう}が{禁止|きんし}されたのは1881{年|ねん}です。'),
  tf('q5', 'inference', 'Det var svårt att prata med varandra i fabriken.', True,
     'Bullret från maskinerna var så starkt att arbetarna inte kunde höra varandra, och luften var full av damm.', '{機械|きかい}の{騒音|そうおん}で、お{互|たが}いの{声|こえ}が{聞|き}こえませんでした。'),
 ])
conv = ('Ni pratar om industrialiseringen och om arbetet i fabrikerna.',
 ['Hur tror du att det kändes att arbeta i ett spinneri som barn?', 'Vad är bra och dåligt med massproduktion?', 'Vilka arbetsvillkor är viktigast för dig?', 'Har du eller någon du känner arbetat i skift?'])
fd(41, 'industrialiseringens-fabriker', 'Industrialiseringens fabriker', '{工業化|こうぎょうか}と{工場|こうじょう}',
   'Lär dig berätta om industrialiseringen, när ångmaskiner och fabriker förändrade arbetet, och om hur det var att arbeta i ett spinneri i Sverige på 1800-talet.',
   '{蒸気機関|じょうききかん}と{工場|こうじょう}が{働|はたら}き{方|かた}を{変|か}えた{工業化|こうぎょうか}について、また1800{年代|ねんだい}のスウェーデンの{紡績工場|ぼうせきこうじょう}で{働|はたら}くのがどのようなものだったかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'industrialisering'])
