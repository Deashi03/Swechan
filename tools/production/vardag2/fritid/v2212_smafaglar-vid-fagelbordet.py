import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Fåglarna vid fågelbordet', [
 'I slutet av januari räknar många svenskar småfåglarna vid sitt fågelbord. Lena bor i ett hus utanför Uppsala, och i år är hon med för första gången. Hon sätter sig vid köksfönstret med en kopp kaffe och ett papper.',
 'Först kommer talgoxarna. De är gula och svarta och äter gärna av fröna som hänger i trädet. Sedan kommer två blåmesar. De är mindre än talgoxarna och har blå hjässa. En grupp gråsparvar sitter på staketet och låter högt, och en bofink letar frön på marken.',
 'Plötsligt ser Lena något rött i snön: tre domherrar! Hanarna är röda på bröstet och magen. Under fågelbordet ligger några små fjädrar, och en rödhake hoppar runt på marken. Lena blir glad, för de flesta rödhakar flyger söderut på hösten.',
 'En stor svart fågel med gul näbb landar på staketet. Småfåglarna flyger snabbt upp i trädet och väntar tills den har flugit iväg.',
 'Efter en timme har Lena sett tio olika fåglar. Hon vet redan vad hon ska göra till våren: sätta upp ett litet hus för fåglar i björken. – Kanske flyttar en talgoxe in, säger hon till sin granne.',
 ], [
  ch('q1', 'detail', 'Var sitter gråsparvarna?', ['På staketet', 'Under fågelbordet', 'På taket', 'I snön'],
     'En grupp gråsparvar sitter på staketet och låter högt, och en bofink letar frön på marken.', 'イエスズメの{群|む}れは{柵|さく}にとまっています。'),
  ch('q2', 'detail', 'Hur ser Lena att det är domherrar?', ['De är röda på bröstet och magen.', 'De har blå hjässa.', 'De är helt svarta.', 'De har gul näbb.'],
     'Hanarna är röda på bröstet och magen.', 'オスの{胸|むね}とおなかが{赤|あか}いからです。'),
  ch('q3', 'inference', 'Varför blir Lena glad när hon ser rödhaken?', ['De flesta rödhakar flyger söderut på hösten.', 'Den är den största fågeln.', 'Den äter ur hennes hand.', 'Den sjunger på taket.'],
     'Lena blir glad, för de flesta rödhakar flyger söderut på hösten.', 'ほとんどのヨーロッパコマドリは{秋|あき}に{南|みなみ}へ{行|い}ってしまうので、{冬|ふゆ}に{見|み}られるのは{珍|めずら}しいからです。'),
  tf('q4', 'usage', 'Blåmesar är större än talgoxar.', False,
     'De är mindre än talgoxarna och har blå hjässa.', 'アオガラはシジュウカラより{小|ちい}さいです。'),
  tf('q5', 'detail', 'Lena vill ge fåglarna ett ställe att bo på till våren.', True,
     'Hon vet redan vad hon ska göra till våren: sätta upp ett litet hus för fåglar i björken.', '{春|はる}にシラカバの{木|き}に{巣箱|すばこ}をかけるつもりです。'),
 ])
conv = ('Ni pratar om fåglarna man ser i trädgårdar och parker.',
 ['Vilka fåglar ser du där du bor?', 'Har du ett fågelbord, eller skulle du vilja ha ett?', 'Vilken svensk småfågel tycker du är vackrast?', 'Vilka fåglar är vanliga i ditt hemland?'])
v2(212, 'smafaglar-vid-fagelbordet', 'Småfåglar vid fågelbordet', '{餌台|えさだい}の{小鳥|ことり}',
   'Lär dig känna igen och berätta om de vanligaste småfåglarna i svenska trädgårdar och hur de ser ut.',
   'スウェーデンの{庭|にわ}でよく{見|み}かける{小鳥|ことり}を{見分|みわ}け、その{姿|すがた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fåglar'],
   factSources=[('Naturskyddsföreningens och BirdLife Sveriges räkning Vinterfåglar inpå knuten görs i slutet av januari.', 'Naturskyddsföreningen och BirdLife Sverige, ”Vinterfåglar inpå knuten”', 'årligen'),
                ('De flesta svenska rödhakar flyttar söderut på hösten, men några stannar över vintern.', 'BirdLife Sverige, ”Rödhake”', 'aldrig'),
                ('Domherrehanen är röd på bröstet och magen.', 'Nationalencyklopedin, ”domherre”', 'aldrig')])
