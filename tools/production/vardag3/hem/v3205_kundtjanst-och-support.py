import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.frankera.1', defSv='Sätta frimärke på ett brev eller på annat sätt betala för att skicka det.',
    defJa='{手紙|てがみ}に{切手|きって}を{貼|は}る、またはほかの{方法|ほうほう}で{送|おく}る{料金|りょうきん}を{払|はら}う。')

reading = ('Lars ringer kundtjänst', [
 'Lars får ett brev från elbolaget. Det är en påminnelse: han har inte betalat fakturan för förra månaden, och nu måste han också betala en påminnelseavgift. Men Lars vet att han har betalat.',
 'Han ringer kundtjänst. En röst ber honom göra ett knappval: ”Tryck 1 för faktura, tryck 2 för flytt.” Han trycker 1. ”Du har köplats nummer fjorton. Vänligen vänta.” Lars får vänta i telefon i nästan en halvtimme.',
 'Till sist svarar en kvinna som heter Ingrid. Hon tittar i systemet. – Du har betalat till rätt bankgiro, säger hon, men OCR-numret är fel. Därför vet vi inte att pengarna kommer från dig.',
 '– Kan du skicka en kopia av betalningen med posten? frågar Ingrid. Avgiften tar vi bort. När vi har fått brevet får du en kvittens i mejlen.',
 'Lars har inga frimärken hemma. Han köper en portokod i appen, skriver den på kuvertet och frankerar brevet på det sättet. Sedan lägger han det i en brevlåda på vägen till jobbet. Nästa gång ska han kontrollera numret två gånger.',
 ], [
  ch('q1', 'detail', 'Varför får Lars en påminnelseavgift?', ['Företaget tror att han inte har betalat.', 'Han har betalat för mycket.', 'Han har flyttat.', 'Han har ringt för sent.'],
     'Det är en påminnelse: han har inte betalat fakturan för förra månaden, och nu måste han också betala en påminnelseavgift.', '{電力会社|でんりょくがいしゃ}は、ラーシュがまだ{払|はら}っていないと{思|おも}っているので、{督促手数料|とくそくてすうりょう}を{請求|せいきゅう}しています。'),
  ch('q2', 'usage', 'Vad betyder ”Du har köplats nummer fjorton”?', ['Det är tretton personer före Lars i kön.', 'Lars ska trycka 14.', 'Lars får vänta fjorton minuter.', 'Det är fjorton personer efter Lars.'],
     '”Du har köplats nummer fjorton. Vänligen vänta.”', '14{番目|ばんめ}ということは、ラーシュの{前|まえ}に13{人|にん}が{待|ま}っているということです。'),
  tf('q3', 'detail', 'Lars har betalat till fel bankgiro.', False,
     '– Du har betalat till rätt bankgiro, säger hon, men OCR-numret är fel.', 'バンクジーロは{正|ただ}しかったのですが、OCR{番号|ばんごう}が{間違|まちが}っていました。'),
  tf('q4', 'detail', 'Lars får en kvittens när företaget har fått hans brev.', True,
     'När vi har fått brevet får du en kvittens i mejlen.', '{会社|かいしゃ}が{手紙|てがみ}を{受|う}け{取|と}ったら、メールで{受領|じゅりょう}{証明|しょうめい}が{届|とど}きます。'),
  ch('q5', 'inference', 'Hur betalar Lars för att skicka brevet?', ['Med en portokod från appen', 'Med frimärken', 'Med kontanter på posten', 'Han behöver inte betala.'],
     'Han köper en portokod i appen, skriver den på kuvertet och frankerar brevet på det sättet.', 'ラーシュはアプリで{料金|りょうきん}コードを{買|か}って{封筒|ふうとう}に{書|か}きます。'),
 ])
conv = ('Ni pratar om att ringa kundtjänst och betala räkningar.',
 ['Hur länge har du fått vänta i telefon som längst?', 'Tycker du om knappval, eller vill du hellre tala med en person direkt?', 'Hur betalar du fakturor: i appen, på papper eller på något annat sätt?', 'Hur skickar man brev i Japan och i Sverige?'])
v3(205, 'kundtjanst-och-support', 'Kundtjänst och support', 'カスタマーサービスとサポート',
   'Lär dig ringa kundtjänst, förstå vad den automatiska rösten säger och reda ut ett fel med en faktura.',
   'カスタマーサービスに{電話|でんわ}し、{自動|じどう}{音声|おんせい}の{案内|あんない}を{理解|りかい}して、{請求書|せいきゅうしょ}の{間違|まちが}いを{解決|かいけつ}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'kundtjänst', 'ekonomi'])
