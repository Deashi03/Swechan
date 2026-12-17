import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.slå-till.2', defSv='Om en maskin slår till, börjar den arbeta av sig själv, till exempel när det blir för kallt.')
fix('s.kundvagn.1', examples=[{'sv': 'Vi tar en kundvagn när vi kommer in i butiken.', 'ja': '{店|みせ}に{入|はい}るときにカートを{取|と}ります。'}])
reading = ('Köttet som luktade illa', [
 'Hiroshi handlar på lördag. Han tar en kundvagn och går först till kaffet. Det är på extrapris, så han slår till och tar fyra. – Man måste passa på, tänker han.',
 'Sedan går han till färskvarorna och tar kött och fisk. Till sist tar han kylvarorna: mjölk, ost och smör. I kassan säger kassören hej och frågar hur han har det.',
 'Hemma lägger Hiroshi kylvarorna i kylen direkt. Men när han öppnar köttet luktar det illa, fast datumet är bra.',
 'Han åker tillbaka till butiken med köttet. Kassören tittar på det och ringer efter butikschefen.',
 '– Det är klart att vi tar tillbaka det, säger butikschefen. Vill du ha nytt kött eller pengarna tillbaka? Hiroshi vill ha pengarna tillbaka. – Vi ska kontakta företaget som säljer köttet till oss, säger hon.'],
 [ch('q1', 'detail', 'Varför tar Hiroshi fyra kaffe?', ['Det är på extrapris.', 'Han dricker mycket kaffe.', 'Han ska ha fest.', 'Kassören säger det.'],
     'Det är på extrapris, så han slår till och tar fyra.', 'コーヒーが{特売|とくばい}{中|ちゅう}なので、すぐに{決|き}めて4つ{買|か}います。'),
  ch('q2', 'usage', 'Hiroshi tänker att man måste passa på. Vad menar han?', ['Han ska köpa nu, när det är billigt.', 'Han ska vänta till nästa vecka.', 'Han ska fråga kassören.', 'Han ska lämna tillbaka kaffet.'],
     'Man måste passa på, tänker han.', '{安|やす}いうちに、この{機会|きかい}に{買|か}っておこうと{思|おも}っています。'),
  tf('q3', 'detail', 'Hiroshi lägger kylvarorna i kylen direkt.', True,
     'Hemma lägger Hiroshi kylvarorna i kylen direkt.', '{家|いえ}に{着|つ}くと、すぐに{要冷蔵|ようれいぞう}{食品|しょくひん}を{冷蔵庫|れいぞうこ}に{入|い}れます。'),
  ch('q4', 'detail', 'Vad väljer Hiroshi i butiken?', ['Pengarna tillbaka', 'Nytt kött', 'Fisk i stället', 'Mer kaffe'],
     'Hiroshi vill ha pengarna tillbaka.', 'ヒロシは{返金|へんきん}を{選|えら}びます。'),
  tf('q5', 'inference', 'Butikschefen tycker att det var Hiroshis fel att köttet luktade illa.', False,
     'Vi ska kontakta företaget som säljer köttet till oss, säger hon.', '{店長|てんちょう}はすぐに{肉|にく}を{引|ひ}き{取|と}り、{肉|にく}を{売|う}る{会社|かいしゃ}に{連絡|れんらく}すると{言|い}っているので、ヒロシのせいだとは{思|おも}っていません。')])
conv = ('Ni pratar om att handla mat och om vad man gör när en vara inte är bra.',
 ['Köper du mer av en vara när den är billig?', 'Har du lämnat tillbaka en vara i en butik? Vad hände?',
  'Vill du hellre ha pengarna tillbaka eller en ny vara?', 'Hur är det att lämna tillbaka saker i Japan?'])
vd(66, 'lamna-tillbaka-en-vara', 'Lämna tillbaka en vara', '{商品|しょうひん}を{返|かえ}す',
   'Lär dig handla mat i en butik och säga vad du vill när en vara är dålig och du lämnar tillbaka den.',
   'スーパーで{買|か}い{物|もの}をし、{商品|しょうひん}が{悪|わる}くて{返|かえ}すときに、どうしてほしいかを{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['handla', 'mat'])
