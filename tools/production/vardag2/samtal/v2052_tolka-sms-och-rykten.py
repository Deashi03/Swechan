import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vad menade hon?', [
 'När man pratar med någon hör man tonfallet och ser ansiktet. I ett sms försvinner mycket av det, och det blir lätt fel.',
 'Aiko skrev till Sara: ”Jag kan inte komma på festen.” Sara svarade bara: ”Okej.” Var det ett korthugget svar? Fanns det en arg underton, eller hade Sara bara bråttom? Det var en tolkningsfråga.',
 'Sedan skrev Johan i gruppchatten: ”Bra jobbat, Aiko!” Hon hade glömt att boka bord. Aiko visste inte om han var arg eller snäll. Om han hade satt en glad gubbe efter, hade hon förstått att det var skämtsamt.',
 'Senare visade Johan en bild av Aikos meddelande för andra. Orden var tagna ur sitt sammanhang och lät mycket värre. Karin hörde om det från en kollega och berättade det för Aiko. – Men det är bara en andrahandsuppgift, sa Aiko. Jag vill se med egna ögon vad han har visat.',
 'Johan sa att han aldrig hade visat bilden. Karins kollega sa att han hade gjort det. Ingen kunde bevisa något, så det stod ord mot ord. Nu ringer Aiko hellre när något är viktigt.',
 ], [
  ch('q1', 'detail', 'Vad svarade Sara när Aiko inte kunde komma på festen?', ['”Okej.”', '”Vad synd!”', '”Varför inte?”', 'Hon svarade inte.'],
     'Sara svarade bara: ”Okej.”', 'サラは「オーケー」とだけ{返事|へんじ}しました。'),
  ch('q2', 'usage', 'Vad betyder det att Saras svar kanske var korthugget?', ['Det var mycket kort och kunde låta otrevligt.', 'Det var långt och snällt.', 'Det var skrivet med fel bokstäver.', 'Det kom mitt i natten.'],
     'Var det ett korthugget svar?', '「korthuggen」は、とても{短|みじか}くて、そっけなく{聞|き}こえる{返事|へんじ}のことです。'),
  ch('q3', 'inference', 'Hur hade Aiko kunnat förstå att Johan skämtade?', ['Om han hade satt en glad gubbe efter', 'Om han hade ringt', 'Om han hade skrivit längre', 'Om han hade skickat en bild'],
     'Om han hade satt en glad gubbe efter, hade hon förstått att det var skämtsamt.', 'スマイルマークがついていれば、{冗談|じょうだん}だとわかったはずです。'),
  tf('q4', 'detail', 'Aiko hade själv sett bilden som Johan visade.', False,
     '– Men det är bara en andrahandsuppgift, sa Aiko.', 'アイコはその{話|はな}しを{又聞|またぎ}きしただけで、{自分|じぶん}では{見|み}ていません。'),
  tf('q5', 'inference', 'Till sist vet ingen säkert vem som har rätt.', True,
     'Ingen kunde bevisa något, så det stod ord mot ord.', 'だれも{証明|しょうめい}できなかったので、{言|い}い{分|ぶん}が{食|く}い{違|ちが}ったままです。'),
 ])
conv = ('Ni pratar om missförstånd i sms och chattar och om hur man vet vad som är sant.',
 ['Har du någon gång missförstått ett sms? Vad hände?', 'Använder du en glad gubbe eller emoji för att visa att du skämtar?',
  'Litar du på andrahandsuppgifter, eller vill du se med egna ögon?', 'Vad gör man när det står ord mot ord?'])
v2(52, 'tolka-sms-och-rykten', 'Tolka sms och rykten', 'メッセージとうわさの{解釈|かいしゃく}',
   'Lär dig prata om hur meddelanden kan förstås på olika sätt och hur man avgör om något som man har hört är sant.',
   'メッセージがいろいろに{受|う}け{取|と}られることについて{話|はな}し、{聞|き}いたことが{本当|ほんとう}かどうかをどう{判断|はんだん}するかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['kommunikation', 'chatt', 'språk'])
