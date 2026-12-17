import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Var är paketet?', [
 'Kenji har beställt japanskt te och kakor från en butik på nätet. Han får ett mejl: ”Din försändelse har skickats.” I mejlet finns ett spårningsnummer och en spårningslänk.',
 'Kenji vill spåra paketet. Han klickar på länken. Spårningen visar att paketet är på väg. Statusen säger ”Under transport”.',
 'Nästa dag har paketet kommit till en sorteringsterminal i Göteborg. Enligt spårningen ska det komma fram på torsdag.',
 'Men på onsdag och torsdag kommer ingen uppdatering. Kenji tittar i appen hela tiden. – Det tar så lång tid! säger han till sin kollega Sara.',
 'På fredag morgon kommer ett sms: ”Ditt paket kommer i dag.” Klockan tre står paketet utanför dörren.',
 'Kenji öppnar det direkt och tar en kaka. Sara läser näringsvärdet på paketet. – Mycket socker, säger hon och skrattar. – Det är därför de är så goda, svarar Kenji.'],
 [ch('q1', 'detail', 'Vad finns i mejlet?', ['Ett spårningsnummer och en spårningslänk', 'En faktura', 'En rabattkod', 'En bild på teet'],
     'I mejlet finns ett spårningsnummer och en spårningslänk.', 'メールには{追跡番号|ついせきばんごう}と{追跡|ついせき}リンクが{書|か}いてあります。'),
  ch('q2', 'detail', 'Var är paketet nästa dag?', ['I en sorteringsterminal', 'I brevlådan', 'I butiken', 'Hos grannen'],
     'Nästa dag har paketet kommit till en sorteringsterminal i Göteborg.', '{次|つぎ}の{日|ひ}、{荷物|にもつ}はヨーテボリの{仕分|しわ}けセンターに{着|つ}きました。'),
  ch('q3', 'usage', 'Vad betyder statusen ”Under transport”?', ['Paketet är på väg men har inte kommit fram.', 'Paketet har kommit fram.', 'Paketet har inte skickats än.', 'Paketet har gått sönder.'],
     'Spårningen visar att paketet är på väg.', '「under transport」は、{荷物|にもつ}が{運|はこ}ばれている{途中|とちゅう}で、まだ{届|とど}いていないという{意味|いみ}です。'),
  tf('q4', 'detail', 'Kenji får en uppdatering på onsdag.', False,
     'Men på onsdag och torsdag kommer ingen uppdatering.', '{水曜日|すいようび}と{木曜日|もくようび}には{更新|こうしん}がありません。'),
  tf('q5', 'inference', 'Paketet kom en dag senare än det skulle.', True,
     'På fredag morgon kommer ett sms: ”Ditt paket kommer i dag.”', '{木曜日|もくようび}に{届|とど}く{予定|よてい}でしたが、{金曜日|きんようび}に{届|とど}いたので、1{日|にち}{遅|おく}れました。')])
conv = ('Ni pratar om paket och spårning: om ni spårar era paket, vilka meddelanden ni får och hur det känns att vänta.',
 ['Spårar du dina paket? Hur ofta tittar du?', 'Får du meddelanden om paket med sms eller i en app?', 'Har ett paket någon gång stått still utan uppdatering länge?', 'Hur snabbt brukar paket komma i Japan?'])
v3(34, 'paket-och-sparning', 'Paket och spårning', '{荷物|にもつ}と{追跡|ついせき}',
   'Lär dig följa ett paket på vägen hem och förstå meddelandena från företaget som kör ut det.',
   '{荷物|にもつ}が{届|とど}くまでの{様子|ようす}を{追|お}いかけ、{配送|はいそう}{会社|がいしゃ}からのお{知|し}らせを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['handel', 'internet', 'post'])
