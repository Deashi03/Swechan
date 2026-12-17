import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ett brev till Osaka', [
 'Elin har en penvän i Osaka som heter Saki. De har skrivit brev till varandra i tre år. I dag vill Elin skicka ett paket med en bok och några kort.',
 'Hon skriver adressen med stora bokstäver och sätter sin returadress på baksidan. – Då kommer det tillbaka till mig om något går fel, tänker hon.',
 'Det finns inte längre något postkontor i hennes del av stan, så hon går till ett ombud i en matbutik. Hon väljer flygpost. Viktiga papper skickar hon som rekommenderat brev, men en bok behöver inte så mycket.',
 'Två veckor senare skriver Saki att paketet inte har kommit. Elin ser att det har kommit till fel adress, ett annat hus på samma gata. Hon ringer butiken där hon köpte boken, och de lovar att skicka ett nytt.',
 'Det nya paketet kommer fram. Saki får ett meddelande och hämtar det hos ett ombud, eftersom liggetiden bara är några dagar. Några veckor senare kommer brevbäraren till Elin med ett tjockt brev från Osaka.',
 ], [
  ch('q1', 'detail', 'Hur skriver Elin adressen?', ['Med stora bokstäver', 'Med små bokstäver', 'På japanska', 'På baksidan'],
     'Hon skriver adressen med stora bokstäver och sätter sin returadress på baksidan.', 'エリンは{住所|じゅうしょ}を{大文字|おおもじ}で{書|か}き、{裏|うら}に{返送|へんそう}{先|さき}を{書|か}きます。'),
  ch('q2', 'usage', 'Varför skriver Elin en returadress?', ['Paketet ska komma tillbaka till henne om något går fel.', 'Saki ska kunna svara.', 'Ombudet vill ha den.', 'Det blir billigare.'],
     '– Då kommer det tillbaka till mig om något går fel, tänker hon.', '{何|なに}か{問題|もんだい}があったときに{荷物|にもつ}が{自分|じぶん}に{戻|もど}ってくるように、{返送|へんそう}{先|さき}を{書|か}きます。'),
  tf('q3', 'detail', 'Elin skickar boken som rekommenderat brev.', False,
     'Viktiga papper skickar hon som rekommenderat brev, men en bok behöver inte så mycket.', '{書留|かきとめ}で{送|おく}るのは{大切|たいせつ}な{書類|しょるい}です。{本|ほん}は{航空便|こうくうびん}で{送|おく}ります。'),
  ch('q4', 'detail', 'Vad gör butiken när det första paketet inte kommer fram?', ['De skickar ett nytt.', 'De ger pengarna tillbaka.', 'De ringer Saki.', 'De hämtar paketet själva.'],
     'Hon ringer butiken där hon köpte boken, och de lovar att skicka ett nytt.', '{店|みせ}は{新|あたら}しいものを{送|おく}ると{約束|やくそく}します。'),
  tf('q5', 'inference', 'Saki måste hämta det nya paketet ganska snart.', True,
     'Saki får ett meddelande och hämtar det hos ett ombud, eftersom liggetiden bara är några dagar.', '{保管|ほかん}{期間|きかん}が{数日|すうじつ}しかないので、サキは{早|はや}めに{受|う}け{取|と}る{必要|ひつよう}があります。'),
 ])
conv = ('Ni pratar om att skicka brev och paket.',
 ['Har du haft en penvän? Var bodde hen?', 'När skickade du ett brev senast? Till vem?', 'Har ett paket till dig någon gång kommit till fel adress? Vad hände?', 'Hur hämtar man paket i Japan och i Sverige?'])
v3(191, 'brev-och-paket-som-kommer-fram', 'Brev och paket som kommer fram', '{届|とど}く{手紙|てがみ}と{荷物|にもつ}',
   'Lär dig berätta hur du skickar ett brev eller paket utomlands och vad du gör när det inte kommer fram.',
   '{外国|がいこく}へ{手紙|てがみ}や{荷物|にもつ}を{送|おく}る{方法|ほうほう}と、{届|とど}かなかったときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'post', 'paket'])
