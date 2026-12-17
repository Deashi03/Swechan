import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Var är paketet?', [
 'Erik har beställt en ny lampa. Leveranstiden skulle vara tre dagar, men nu har det dröjt två veckor. Spårningen har stått still i fem dagar.',
 'På butikens sida står det: ”Vi har tyvärr leveransproblem just nu.” Erik ringer och säger att han vill anmäla ett saknat paket. ”Det är försvunnet”, säger han.',
 'Butiken kontaktar fraktbolaget. Paketet har kommit bort. Kanske var det felsorterat och åkte till fel stad. ”Vi ska efterforska paketet”, säger de. Efterforskningen kan ta två veckor.',
 'Grannen säger: ”Jag fick en lapp om missad leverans förra veckan. Kanske var det ditt paket?” Men det var grannens eget.',
 'Till slut är det butiken som skickar ett nytt paket. Det kommer efter tre dagar. Men kartongen är skadad, och lampan har en transportskada.',
 'Och det första paketet? Det har försvunnit spårlöst. ”Paket är som katter”, säger Erik. ”De kommer när de vill.”'],
 [ch('q1', 'detail', 'Hur länge har Erik väntat?', ['Två veckor', 'Tre dagar', 'Fem dagar', 'En månad'],
     'Leveranstiden skulle vara tre dagar, men nu har det dröjt två veckor.', '{配達|はいたつ}までは3{日|か}のはずでしたが、もう2{週間|しゅうかん}も{待|ま}っています。'),
  ch('q2', 'usage', 'Vad betyder det att paketet har kommit bort?', ['Ingen vet var det är.', 'Det har kommit fram.', 'Det är på väg tillbaka till butiken.', 'Det är trasigt.'],
     'Paketet har kommit bort.', '「komma bort」は、どこにあるか{誰|だれ}にもわからなくなる、つまり{紛失|ふんしつ}するという{意味|いみ}です。'),
  tf('q3', 'detail', 'Grannens lapp gällde Eriks paket.', False,
     'Men det var grannens eget.', '{隣|となり}の{人|ひと}の{不在票|ふざいひょう}は、エリックのではなく{隣|となり}の{人|ひと}{自身|じしん}の{荷物|にもつ}のものでした。'),
  ch('q4', 'detail', 'Vad är fel med det nya paketet?', ['Lampan har en transportskada', 'Det är fel lampa', 'Det kom till fel adress', 'Det är tomt'],
     'Men kartongen är skadad, och lampan har en transportskada.', '{新|あたら}しい{荷物|にもつ}は{箱|はこ}がへこんでいて、ランプは{輸送中|ゆそうちゅう}に{壊|こわ}れていました。'),
  tf('q5', 'inference', 'Erik hittade det första paketet till slut.', False,
     'Det har försvunnit spårlöst.', '{最初|さいしょ}の{荷物|にもつ}は{跡形|あとかた}もなく{消|き}えてしまい、{見|み}つかりませんでした。')])
conv = ('Ni pratar om paket som är försenade eller har kommit bort: vad ni gör, vem ni kontaktar och hur länge ni väntar.',
 ['Har ett paket kommit bort för dig någon gång?', 'Vem kontaktar du först – butiken eller fraktbolaget?', 'Har du fått ett paket med en transportskada?', 'Kommer paket ofta bort i Japan?'])
v4(164, 'paketet-som-inte-kom', 'Paketet som inte kom', '{届|とど}かなかった{荷物|にもつ}',
   'Lär dig vad du kan säga och göra när ett paket är försenat, har kommit bort eller kommer fram trasigt.',
   '{荷物|にもつ}が{遅|おく}れたとき、なくなったとき、{壊|こわ}れて{届|とど}いたときに{言|い}えることとできることを{学|まな}びます。',
   'B1', reading, conv, tags=['post', 'problem'])
