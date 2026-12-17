import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Bråk i gruppchatten', [
 'Föräldrarna i Mias klass har en gruppchatt. Där är det en oskriven regel att man inte skriver sent på kvällen, och de flesta följer den.',
 'En kväll blev det ändå bråk. Skolan hade ändrat tiden för en utflykt, och en pappa skrev i affekt att lärarna inte kunde planera. Tonläget blev snabbt hårt, och flera svarade med stora bokstäver.',
 'Aiko tänkte sig för innan hon svarade. Hon skrev att hon förstod att det var irriterande, men att det hör till god ton att prata med läraren först. Hon mjukade upp svaret med en glad emoji.',
 'Nästa dag skrev en mamma några ord om netikett i chatten: ”Var respektfulla mot varandra, och tänk på att lärarna också läser. Vuxna måste uppföra sig lika bra som de vill att barnen ska göra.”',
 'Sedan kom ett litet missförstånd. Aiko skickade ett röstmeddelande om att sju barn skulle följa med, men en pappa trodde att hon sa tjugo. – Sje-ljudet är svårt, sa Erik och skrattade när Aiko berättade. Nästa gång kan du skriva siffran.'],
 [ch('q1', 'detail', 'Vilken oskriven regel finns i gruppchatten?', ['Man skriver inte sent på kvällen.', 'Man skriver bara på svenska.', 'Man skickar inga röstmeddelanden.', 'Man svarar alltid inom en timme.'],
     'Där är det en oskriven regel att man inte skriver sent på kvällen, och de flesta följer den.', 'このグループチャットでは、{夜遅|よるおそ}くに{書|か}き{込|こ}まないのが{暗黙|あんもく}のルールです。'),
  tf('q2', 'inference', 'Pappan var lugn när han skrev om lärarna.', False,
     'Skolan hade ändrat tiden för en utflykt, och en pappa skrev i affekt att lärarna inte kunde planera.', 'その{父親|ちちおや}はかっとなって{書|か}いたので、{落|お}ち{着|つ}いてはいませんでした。'),
  ch('q3', 'usage', 'Hur mjukade Aiko upp sitt svar?', ['Med en glad emoji', 'Med stora bokstäver', 'Med ett röstmeddelande', 'Genom att inte svara'],
     'Hon mjukade upp svaret med en glad emoji.', 'アイコはうれしそうな{絵文字|えもじ}をつけて、{返事|へんじ}を{和|やわ}らげました。'),
  tf('q4', 'detail', 'En mamma påminde alla om att lärarna också läser chatten.', True,
     '”Var respektfulla mot varandra, och tänk på att lärarna också läser.', 'ある{母親|ははおや}が、{先生|せんせい}たちもチャットを{読|よ}んでいることを{思|おも}い{出|だ}させました。'),
  ch('q5', 'detail', 'Varför blev det ett missförstånd om antalet barn?', ['En pappa hörde tjugo i stället för sju.', 'Aiko skrev fel siffra.', 'Läraren ändrade antalet.', 'Erik glömde att berätta.'],
     'Aiko skickade ett röstmeddelande om att sju barn skulle följa med, men en pappa trodde att hon sa tjugo.', 'アイコは{音声|おんせい}メッセージで「sju（7）」と{言|い}いましたが、ある{父親|ちちおや}は「tjugo（20）」だと{思|おも}いました。')])
conv = ('Du pratar med en vän om hur man skriver i chattar och på nätet.',
 ['Vilka oskrivna regler finns i de chattar där du är med?', 'Har du skrivit något i affekt som du ångrade? Vad hände?',
  'Hur mjukar du upp ett meddelande som kan låta hårt?', 'Är det skillnad på netikett i Japan och i Sverige?'])
v4(83, 'netikett-och-ton-i-chatten', 'Netikett och ton i chatten', 'ネチケットとチャットでの{口調|くちょう}',
   'Lär dig skriva vänligt och lugnt i chattar och svara utan att göra en konflikt värre.',
   'チャットでやさしく{落|お}ち{着|つ}いて{書|か}き、{対立|たいりつ}を{悪化|あっか}させずに{返事|へんじ}ができるようになります。',
   'B2', reading, conv, tags=['samtal', 'chatt', 'netikett'])
