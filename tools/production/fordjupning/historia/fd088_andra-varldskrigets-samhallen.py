import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Sverige och kriget', [
 'Under 1930-talets kris stod många arbetslösa i kö vid soppkök. I flera länder växte fascismen. I Italien hade Mussolini kommit till makten redan 1922, och i Tyskland kom Hitler till makten 1933. Hans nazism byggde på antisemitism, alltså fördomar mot och hat mot judar.',
 'Den 1 september 1939 gick Tyskland in i Polen, och andra världskriget började. Den 9 april 1940 ockuperade Tyskland Danmark och Norge. I båda länderna bildades motståndsrörelser som i hemlighet arbetade mot Tyskland.',
 'Sverige höll fast vid sin neutralitet, men landet levde i beredskap. Många män fick lämna sina familjer och bli soldater, och det var ransonering på bland annat kaffe, socker och bensin. Många bilar körde på gengas i stället.',
 'På kvällarna var det mörkläggning i städerna, och man övade på flyglarm. Människor lärde sig att springa ner i skyddsrummet när larmet gick.',
 'Under kriget blev förföljelsen av judar och andra grupper allt värre. Många skickades till koncentrationsläger, och omkring sex miljoner judar dödades. Det var ett folkmord. År 1943 flydde de flesta judar i Danmark över Öresund till Sverige, där de fick stanna som flyktingar.',
 'I maj 1945 blev Danmark och Norge fria igen, och den 8 maj gav Tyskland upp. Men i Asien fortsatte kriget. I augusti använde USA ett nytt och fruktansvärt vapen mot Hiroshima och Nagasaki, och över hundratusen människor dog. Kort därefter gav Japan upp, och kriget var slut.',
 ], [
  ch('q1', 'detail', 'Vad hände den 9 april 1940?', ['Tyskland ockuperade Danmark och Norge', 'Kriget tog slut', 'Sverige gick in i kriget', 'Japan gav upp'],
     'Den 9 april 1940 ockuperade Tyskland Danmark och Norge.', 'ドイツがデンマークとノルウェーを{占領|せんりょう}しました。', correct=2),
  ch('q2', 'inference', 'Varför körde många bilar på gengas?', ['Det var ransonering på bensin', 'Gengas var billigare än el', 'Det var en ny mode', 'Bilarna var nya'],
     'Många bilar körde på gengas i stället.', 'ガソリンが{配給制|はいきゅうせい}だったからです。', correct=1),
  ch('q3', 'usage', 'Vad gjorde man när flyglarmet gick?', ['Man sprang ner i skyddsrummet', 'Man tände alla lampor', 'Man åkte till affären', 'Man gick och lade sig'],
     'Människor lärde sig att springa ner i skyddsrummet när larmet gick.', '{防空壕|ぼうくうごう}へ{走|はし}りました。', correct=0),
  tf('q4', 'detail', 'De flesta judar i Danmark flydde till Sverige år 1943.', True,
     'År 1943 flydde de flesta judar i Danmark över Öresund till Sverige, där de fick stanna som flyktingar.', 'デンマークのユダヤ{人|じん}の{大部分|だいぶぶん}がスウェーデンへ{逃|に}げました。'),
  tf('q5', 'detail', 'Kriget i Asien tog slut samtidigt som kriget i Europa.', False,
     'Men i Asien fortsatte kriget.', 'アジアでは{戦争|せんそう}が{続|つづ}き、{日本|にほん}の{降伏|こうふく}は8{月|がつ}でした。'),
 ])
conv = ('Ni pratar om hur andra världskriget märktes i Sverige och i grannländerna.',
 ['Hur tror du att det kändes att leva med mörkläggning och flyglarm?', 'Vet du var det närmaste skyddsrummet finns där du bor?', 'Varför är det viktigt att minnas folkmordet på judarna?', 'Vad tycker du om att Sverige var neutralt under kriget?'])
fd(88, 'andra-varldskrigets-samhallen', 'Andra världskrigets samhällen', '{第二次世界大戦期|だいにじせかいたいせんき}の{社会|しゃかい}',
   'Lär dig berätta om hur människor i Sverige och grannländerna levde under andra världskriget, om nazismens förföljelse av judar under Förintelsen och om hur kriget tog slut 1945.',
   '{第二次世界大戦中|だいにじせかいたいせんちゅう}にスウェーデンと{近隣|きんりん}の{国々|くにぐに}の{人々|ひとびと}がどのように{暮|く}らしていたか、ホロコーストでのナチズムによるユダヤ{人|じん}{迫害|はくがい}、そして1945{年|ねん}に{戦争|せんそう}がどのように{終|お}わったかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1900-talet', 'krig'])
