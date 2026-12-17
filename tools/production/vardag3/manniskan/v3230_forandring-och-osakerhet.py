import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ett år av förändringar', [
 'I januari fick Johan och hans kollegor veta att företaget skulle göra en omorganisation. Ingen visste vem som skulle få stanna. Framtiden kändes oviss, och många sov dåligt.',
 'I väntan på besked försökte Johan jobba som vanligt. Men han kände att han tappade kontrollen. Han kunde inte planera något, varken semestern eller ekonomin. – Jag står inför något stort, men jag vet inte vad, sa han till sin sambo Ida.',
 'I april kom beskedet. Johan fick behålla jobbet, men han skulle flytta till ett nytt kontor i en annan stad och få nya uppgifter. Under en övergångsperiod på tre månader jobbade han på båda kontoren.',
 'Det var en stor omställning. På det nya kontoret kände han sig vilsen de första veckorna. Han hittade inte ens kaffemaskinen. Samtidigt fick Ida och han veta att de skulle få barn.',
 '– Det här året har vänt upp och ner på hela vårt liv, säger Johan nu i december. Nytt jobb, ny stad och snart en bebis. Det har varit omvälvande, men jag tror att det blir bra.',
 ], [
  ch('q1', 'detail', 'Vad fick Johan veta i januari?', ['Att företaget skulle göra en omorganisation', 'Att han skulle få barn', 'Att han fick sparken', 'Att han skulle bli chef'],
     'I januari fick Johan och hans kollegor veta att företaget skulle göra en omorganisation.', '{会社|かいしゃ}が{組織再編|そしきさいへん}をすることを{知|し}らされました。'),
  ch('q2', 'usage', 'Vad betyder det att framtiden kändes oviss?', ['Man visste inte hur det skulle bli.', 'Alla var glada.', 'Det var bestämt vem som skulle stanna.', 'Framtiden var långt borta.'],
     'Ingen visste vem som skulle få stanna.', '「oviss」は、どうなるかわからないという{意味|いみ}です。{誰|だれ}が{残|のこ}れるか、{誰|だれ}にもわかりませんでした。'),
  tf('q3', 'detail', 'Johan förlorade sitt jobb i april.', False,
     'Johan fick behålla jobbet, men han skulle flytta till ett nytt kontor i en annan stad och få nya uppgifter.', 'ヨハンは{仕事|しごと}を{続|つづ}けられましたが、{別|べつ}の{町|まち}のオフィスに{移|うつ}りました。'),
  tf('q4', 'detail', 'Under en tid jobbade Johan på två kontor.', True,
     'Under en övergångsperiod på tre månader jobbade han på båda kontoren.', '3か{月|げつ}の{移行期間|いこうきかん}は、{両方|りょうほう}のオフィスで{働|はたら}きました。'),
  ch('q5', 'inference', 'Hur ser Johan på framtiden i december?', ['Han tror att det blir bra.', 'Han är mycket orolig.', 'Han vill flytta tillbaka.', 'Han vill byta jobb igen.'],
     'Det har varit omvälvande, men jag tror att det blir bra.', '{大変|たいへん}な{一年|いちねん}でしたが、うまくいくと{思|おも}っています。'),
 ])
conv = ('Ni pratar om förändringar och om att leva med osäkerhet.',
 ['Vilken förändring i ditt liv har varit mest omvälvande?', 'Hur gör du när framtiden känns oviss?', 'Har du varit med om en omorganisation på jobbet?', 'Vad hjälper när man känner sig vilsen på ett nytt ställe?'])
v3(230, 'forandring-och-osakerhet', 'Förändring och osäkerhet', '{変化|へんか}と{不安定|ふあんてい}さ',
   'Lär dig beskriva stora förändringar i livet och på jobbet, och berätta hur det känns att vänta och inte veta hur det ska bli.',
   '{人生|じんせい}や{職場|しょくば}での{大|おお}きな{変化|へんか}を{説明|せつめい}し、どうなるかわからないまま{待|ま}つ{気持|きも}ちを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['förändring', 'arbete', 'människan'])
