import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Premiärkvällen', [
 'Det är premiär på stadsteatern, och föreställningen är slutsåld sedan länge. Yuki har fått två biljetter av Sara och tar med sig Kenji. Insläppet börjar klockan 18.30.',
 'De lämnar sina jackor i garderoben och köper ett programblad. I foajén står många människor och pratar. I programbladet står det att speltiden är två timmar och trettio minuter, med en paus.',
 'Yuki och Kenji sitter på parkett, på rad sex. Kenji tittar upp mot balkongen. Där sitter folk ända längst bak. – Salongen är helt fullsatt, viskar han.',
 'Bakom scenen är Sara nervös. Hon har spelat i många föreställningar, men en premiär är alltid speciell. När ridån går upp försvinner nervositeten.',
 'Efteråt berättar Sara att pjäsen spelas till och med maj. Det blir också några matinéer på söndagar och ett gästspel i Malmö. – Kom gärna på derniären också, säger hon. Den sista kvällen brukar bli väldigt fin.',
 ],
 [
  ch('q1', 'detail', 'När börjar insläppet?', ['Klockan 18.30', 'Klockan 19.00', 'Efter pausen', 'Klockan 17.00'],
     'Insläppet börjar klockan 18.30.', '{開場|かいじょう}は18{時|じ}30{分|ぷん}です。', correct=0),
  ch('q2', 'detail', 'Var lämnar Yuki och Kenji sina jackor?', ['I garderoben', 'I foajén', 'På parkett', 'I salongen'],
     'De lämnar sina jackor i garderoben och köper ett programblad.', 'クロークに{上着|うわぎ}を{預|あず}けます。', correct=0),
  ch('q3', 'usage', 'Vad betyder det att salongen är fullsatt?', ['Alla platser är upptagna', 'Det finns många tomma platser', 'Föreställningen är slut', 'Publiken går hem'],
     '– Salongen är helt fullsatt, viskar han.', 'すべての{席|せき}がうまっています。', correct=2),
  tf('q4', 'detail', 'Föreställningen är två timmar och trettio minuter lång.', True,
     'I programbladet står det att speltiden är två timmar och trettio minuter, med en paus.', '{上演時間|じょうえんじかん}は2{時間|じかん}30{分|ぷん}です。'),
  tf('q5', 'inference', 'Derniären är den första föreställningen.', False,
     '– Kom gärna på derniären också, säger hon. Den sista kvällen brukar bli väldigt fin.', 'derniär は{最後|さいご}の{公演|こうえん}です。'),
 ])
conv = ('Ni pratar om att gå på teater och om vad som händer en premiärkväll.',
 ['Sitter du hellre på parkett eller på balkongen? Varför?', 'Vad gör du i foajén före föreställningen?', 'När blir du nervös?', 'Går du hellre på matiné eller på en kvällsföreställning?'])
v4(125, 'premiar-och-forestallning', 'Premiär och föreställning', '{初日|しょにち}と{公演|こうえん}',
   'Hur ett teaterbesök går till från insläpp till sista applåd: var man lämnar jackan och väntar, vad som står i programbladet, var man kan sitta i salongen, hur man talar om att det är fullt eller slutsålt, och om olika föreställningar från premiär till derniär.',
   '{開場|かいじょう}から{最後|さいご}の{拍手|はくしゅ}まで、{観劇|かんげき}の{流|なが}れを{学|まな}びます：{上着|うわぎ}を{預|あず}けて{待|ま}つ{場所|ばしょ}、プログラムに{書|か}いてあること、{客席|きゃくせき}のどこに{座|すわ}れるか、{満席|まんせき}や{売|う}り{切|き}れの{言|い}い{方|かた}、そして{初日|しょにち}から{千秋楽|せんしゅうらく}までのいろいろな{公演|こうえん}についてです。',
   'B1', reading, conv, tags=['teater', 'kultur', 'fritid'])
