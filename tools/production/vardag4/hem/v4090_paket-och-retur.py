import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Kaffemaskinen', [
 'Lisa bor i Göteborg och har beställt en ny kaffemaskin på nätet. I appen står det ”Beräknad leverans: torsdag”. Hon är glad, för hon har saknat riktigt kaffe hela veckan.',
 'På torsdag morgon får hon ett sms: ”Ditt paket är ute för leverans.” Hon stannar hemma hela dagen, men ingen kommer. På kvällen kommer en avisering i stället: paketet ligger i en butik nära hennes hus. Företaget brukar avisera med sms, så hon har koden i mobilen.',
 'Hon hämtar paketet, och i appen står det nu ”Levererad”. Hemma öppnar hon kartongen. Maskinen är fin, men den är mycket större än hon trodde. Den får inte plats under skåpen i köket.',
 'I boken till maskinen läser hon att man inte behöver ta bort kalk så ofta om man har mjukt vatten. – Det har vi här, tänker Lisa. Men det hjälper inte när maskinen inte får plats.',
 'Butiken har fri retur, så Lisa bestämmer sig för att skicka tillbaka maskinen. Den är oanvänd och i nyskick. Hon lägger den i originalförpackningen igen, skriver ut en etikett och lämnar paketet i samma butik. Sedan beställer hon en mindre modell.'],
 [ch('q1', 'usage', 'Vad betyder ”Beräknad leverans: torsdag”?', ['Paketet kommer troligen på torsdag.', 'Paketet kom på torsdag.', 'Paketet måste hämtas på torsdag.', 'Paketet skickas tillbaka på torsdag.'],
     'I appen står det ”Beräknad leverans: torsdag”.', '「beräknad」は{予定|よてい}・{見込|みこ}みという{意味|いみ}なので、{木曜日|もくようび}に{届|とど}く{予定|よてい}です。'),
  tf('q2', 'detail', 'Paketet kommer hem till Lisa på torsdag.', False,
     'På kvällen kommer en avisering i stället: paketet ligger i en butik nära hennes hus.', '{家|いえ}には{届|とど}かず、{近|ちか}くの{店|みせ}で{受|う}け{取|と}る{通知|つうち}が{来|き}ました。'),
  ch('q3', 'detail', 'Vad är problemet med maskinen?', ['Den är för stor för köket.', 'Den är trasig.', 'Den gör dåligt kaffe.', 'Den har fel färg.'],
     'Den får inte plats under skåpen i köket.', 'マシンが{大|おお}きすぎて、{台所|だいどころ}の{棚|たな}の{下|した}に{入|はい}りません。'),
  tf('q4', 'inference', 'Lisa behöver inte betala för att skicka tillbaka maskinen.', True,
     'Butiken har fri retur, så Lisa bestämmer sig för att skicka tillbaka maskinen.', '{返品|へんぴん}{無料|むりょう}なので、{送|おく}り{返|かえ}すのにお{金|かね}はかかりません。'),
  ch('q5', 'inference', 'Varför kan Lisa skicka tillbaka maskinen utan problem?', ['Den är oanvänd och ligger i originalförpackningen.', 'Den är billig.', 'Hon har köpt den i en butik.', 'Hon har mjukt vatten.'],
     'Den är oanvänd och i nyskick.', '{未使用|みしよう}で{新品|しんぴん}{同様|どうよう}、{元|もと}の{箱|はこ}に{入|い}っているので、{問題|もんだい}なく{返品|へんぴん}できます。')])
conv = ('Ni pratar om att beställa på nätet och skicka tillbaka varor.',
 ['Hur ofta beställer du saker på nätet?', 'Vill du helst få paketet hem eller hämta det själv?',
  'Har du skickat tillbaka något? Varför?', 'Hur fungerar paket och retur i Japan?'])
v4(90, 'paket-och-retur', 'Paket och retur', '{荷物|にもつ}と{返品|へんぴん}',
   'Lär dig följa ett paket, förstå meddelanden om leveransen och skicka tillbaka en vara.',
   '{荷物|にもつ}の{配送|はいそう}{状況|じょうきょう}を{確認|かくにん}し、{配達|はいたつ}のお{知|し}らせを{理解|りかい}して、{商品|しょうひん}を{返品|へんぴん}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'post', 'handla'])
