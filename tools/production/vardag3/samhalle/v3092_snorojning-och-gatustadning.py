import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Vinter och vår på gatorna', [
 'I januari kommer det mycket snö i Sundsvall. Klockan fem på morgonen börjar snöröjningen. Plogbilarna plogar de stora gatorna först. När gatan är plogad kan bussarna köra igen.',
 'Längs gatorna blir snövallarna allt högre. Den som äger ett hus måste ofta skotta trottoaren utanför. Efter en natt med plusgrader blir det halka, och kommunen sandar trottoarerna och saltar de stora vägarna.',
 'Stora istappar hänger från taken. På en gata i centrum får man inte gå på trottoaren, eftersom det finns risk för takras.',
 'I april börjar gatustädningen. Sopmaskiner tar bort sanden från vintern. På hösten blåser lövblåsare bort löven i parkerna.',
 'Efter helgerna ligger det mycket skräp på torget, och papperskorgarna är fulla. – Det är tråkigt när folk skräpar ner, säger Lars, som jobbar med gatustädning. Nedskräpning kostar kommunen mycket pengar varje år. På fritiden går Lars gärna till simhallen med sin son. Sonen är tio år och har just vågat hoppa från det höga hopptornet.'],
 [ch('q1', 'detail', 'Vilka gator plogar man först?', ['De stora gatorna', 'Små gator vid husen', 'Gatorna i parken', 'Gatorna på torget'],
     'Plogbilarna plogar de stora gatorna först.', '{除雪車|じょせつしゃ}は{大|おお}きな{通|とお}りから{除雪|じょせつ}します。'),
  tf('q2', 'detail', 'Den som äger ett hus måste ofta skotta trottoaren utanför.', True,
     'Den som äger ett hus måste ofta skotta trottoaren utanför.', '{家|いえ}の{持|も}ち{主|ぬし}は、{前|まえ}の{歩道|ほどう}の{雪|ゆき}かきをしなければならないことが{多|おお}いです。'),
  ch('q3', 'usage', 'Varför får man inte gå på trottoaren på en gata i centrum?', ['Det finns risk för takras.', 'Sopmaskinen kör där.', 'Det ligger skräp där.', 'Trottoaren är plogad.'],
     'På en gata i centrum får man inte gå på trottoaren, eftersom det finns risk för takras.', '{屋根|やね}から{雪|ゆき}や{氷|こおり}が{落|お}ちてくるおそれがあるからです。'),
  ch('q4', 'detail', 'Vad gör sopmaskinerna i april?', ['Tar bort sanden från vintern', 'Saltar vägarna', 'Plogar snön', 'Blåser bort löven'],
     'Sopmaskiner tar bort sanden från vintern.', '{清掃車|せいそうしゃ}が{冬|ふゆ}の{砂|すな}を{取|と}り{除|のぞ}きます。'),
  tf('q5', 'inference', 'Lars tycker att det är bra att folk lämnar skräp på torget.', False,
     '– Det är tråkigt när folk skräpar ner, säger Lars, som jobbar med gatustädning.', 'ラーシュはポイ{捨|す}てを{残念|ざんねん}に{思|おも}っています。')])
conv = ('Ni pratar om vinter, snö och rena gator där ni bor.',
 ['Hur snabbt plogar man gatorna där du bor?', 'Har du skottat snö någon gång?',
  'Vad tycker du om lövblåsare?', 'Vad kan man göra mot nedskräpning?'])
v3(92, 'snorojning-och-gatustadning', 'Snöröjning och gatustädning', '{除雪|じょせつ}と{道路清掃|どうろせいそう}',
   'Lär dig prata om hur staden håller gatorna fria från snö och is på vintern och rena från sand, löv och skräp resten av året.',
   '{町|まち}が{冬|ふゆ}に{道路|どうろ}の{雪|ゆき}や{氷|こおり}をどのように{取|と}り{除|のぞ}き、ほかの{季節|きせつ}に{砂|すな}や{落|お}ち{葉|ば}、ごみをどのように{片付|かたづ}けているかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'samhällsservice', 'gator'])
