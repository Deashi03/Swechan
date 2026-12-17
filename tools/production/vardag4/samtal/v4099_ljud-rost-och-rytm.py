import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Lektion i uttal', [
 'På onsdagar har Kenji uttal med läraren Elsa. I dag börjar hon med en fråga: – Varför säger man kyrka med ett tje-ljud, men katt med ett vanligt k?',
 'Ingen vet svaret. Elsa förklarar att det beror på vokalen efter. A, o, u och å är hårda vokaler, och då låter k som vanligt. E, i, y, ä och ö är mjuka vokaler, och då ändras ljudet ofta. Men det finns undantag, till exempel kille.',
 'Sedan får alla lägga handen på halsen. – Säg ett långt v, säger Elsa. Känner ni att det skakar? Det är stämbanden. V är ett tonande ljud. Säg nu ett långt f. F är tonlöst, och då känner ni ingenting.',
 'Efter det håller de för näsan och säger m. Ljudet stannar direkt, eftersom m är ett nasalt ljud. Kenji skrattar: – Det är som ん på japanska!',
 'I slutet pratar de om rytm. – På svenska är vissa stavelser betonade och andra obetonade, säger Elsa. Om man säger alla stavelser lika starkt blir rytmen fel. Kenji läser en text högt och försöker låta som en svensk.'],
 [ch('q1', 'detail', 'Vilket ljud börjar kyrka med?', ['Ett tje-ljud', 'Ett vanligt k', 'Ett nasalt ljud', 'Ett sje-ljud'],
     '– Varför säger man kyrka med ett tje-ljud, men katt med ett vanligt k?', '「kyrka」は「tj」の{音|おと}で{始|はじ}まります。'),
  ch('q2', 'usage', 'Varför låter k som vanligt i katt?', ['A är en hård vokal.', 'A är en mjuk vokal.', 'K är ett tonande ljud.', 'Ordet är obetonat.'],
     'A, o, u och å är hårda vokaler, och då låter k som vanligt.', 'a は{硬母音|こうぼいん}なので、その{前|まえ}の k はふつうの{音|おと}になります。'),
  tf('q3', 'detail', 'När man säger ett långt f skakar stämbanden.', False,
     'F är tonlöst, och då känner ni ingenting.', 'f は{無声音|むせいおん}なので、{声帯|せいたい}はふるえません。'),
  tf('q4', 'inference', 'Kenji tycker att m liknar ett ljud på japanska.', True,
     '– Det är som ん på japanska!', 'ケンジは、m が{日本語|にほんご}の「ん」に{似|に}ていると{感|かん}じています。'),
  ch('q5', 'detail', 'Vad händer om man säger alla stavelser lika starkt?', ['Rytmen blir fel.', 'Vokalerna blir mjuka.', 'Ljudet stannar.', 'Stämbanden skakar.'],
     'Om man säger alla stavelser lika starkt blir rytmen fel.', 'すべての{音節|おんせつ}を{同|おな}じ{強|つよ}さで{言|い}うと、リズムがおかしくなります。')])
conv = ('Du pratar med en vän om svenskt uttal.',
 ['Vilka svenska ljud är svårast för dig att säga?', 'Hur skiljer sig rytmen i svenska och japanska?',
  'Hur övar du på uttal hemma?', 'Vilka japanska ljud tror du är svåra för svenskar?'])
v4(99, 'ljud-rost-och-rytm', 'Ljud, röst och rytm', '{音|おと}、{声|こえ}とリズム',
   'Lär dig förstå och förklara hur svenska ljud bildas och varför rytmen i svenskan låter som den gör.',
   'スウェーデン{語|ご}の{音|おと}がどのように{作|つく}られるか、なぜスウェーデン{語|ご}のリズムがあのように{聞|き}こえるのかを{理解|りかい}し、{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samtal', 'uttal'])
