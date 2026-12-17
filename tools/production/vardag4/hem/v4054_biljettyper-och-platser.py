import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Två biljetter till Malmö', [
 'Naoko ska åka tåg från Stockholm till Malmö för att träffa sin syster Saki, som har en liten son. Hon köper sin tågbiljett i en app i mobilen. Resan tar flera timmar, så hon vill ha en bra plats.',
 'Först tittar hon på första klass. Där är stolarna större och man får kaffe, men biljetten är mycket dyrare. Hon väljer andra klass i stället. I appen kan hon också välja mellan fönsterplats och gångplats. Hon tar en fönsterplats, för hon vill se ut.',
 'Naoko ska läsa och arbeta under resan, så hon väljer en plats i en vagn som är tyst avdelning. Där får man inte prata i telefon, och alla försöker vara tysta.',
 'På hemvägen åker Saki och hennes son med henne till Stockholm. Då köper Naoko platsbiljetter i familjeavdelningen. Där är det okej om barnen pratar och leker lite.',
 'På perrongen tittar Naoko på biljetten i mobilen. Där står vagnsnummer 5 och platsnummer 34. Hon går längs tåget tills hon ser en stor femma på vagnen, och sätter sig på sin plats vid fönstret.'],
 [ch('q1', 'detail', 'Varför väljer Naoko inte första klass?', ['Biljetten är mycket dyrare.', 'Det finns inget kaffe där.', 'Stolarna är små.', 'Det är för mycket ljud där.'],
     'Där är stolarna större och man får kaffe, men biljetten är mycket dyrare.', 'ファーストクラスはずっと{高|たか}いので、{普通車|ふつうしゃ}を{選|えら}びます。'),
  tf('q2', 'detail', 'Naoko sitter vid gången.', False,
     'Hon tar en fönsterplats, för hon vill se ut.', '{外|そと}を{見|み}たいので、{窓側|まどがわ}の{席|せき}を{選|えら}びます。'),
  ch('q3', 'usage', 'Vad får man inte göra i tyst avdelning?', ['Prata i telefon', 'Läsa en bok', 'Arbeta med datorn', 'Dricka kaffe'],
     'Där får man inte prata i telefon, och alla försöker vara tysta.', '{静粛|せいしゅく}{車両|しゃりょう}では、{電話|でんわ}で{話|はな}してはいけません。'),
  ch('q4', 'inference', 'Varför åker de i familjeavdelningen på hemvägen?', ['Sakis son är med.', 'Det är billigare.', 'Det finns fler fönsterplatser där.', 'Naoko ska sova.'],
     'Där är det okej om barnen pratar och leker lite.', 'サキの{息子|むすこ}が{一緒|いっしょ}なので、{子|こ}どもが{少|すこ}し{騒|さわ}いでもいいファミリー{車両|しゃりょう}にします。'),
  tf('q5', 'detail', 'Naoko hittar sin vagn med hjälp av vagnsnumret.', True,
     'Hon går längs tåget tills hon ser en stor femma på vagnen, och sätter sig på sin plats vid fönstret.', '{車両|しゃりょう}{番号|ばんごう}の5を{見|み}つけて、{自分|じぶん}の{席|せき}に{座|すわ}ります。')])
conv = ('Ni pratar om att köpa tågbiljetter och välja plats.',
 ['Sitter du helst vid fönstret eller vid gången? Varför?', 'Har du åkt första klass någon gång?',
  'Vad tycker du om tyst avdelning på tåget?', 'Hur köper man tågbiljetter i Japan?'])
v4(54, 'biljettyper-och-platser', 'Biljettyper och platser', '{切符|きっぷ}の{種類|しゅるい}と{座席|ざせき}',
   'Lär dig köpa en tågbiljett, välja plats och hitta rätt vagn och plats på tåget.',
   '{列車|れっしゃ}の{切符|きっぷ}を{買|か}い、{座席|ざせき}を{選|えら}んで、{正|ただ}しい{車両|しゃりょう}と{席|せき}を{見|み}つけられるようになります。',
   'A2', reading, conv, tags=['vardag', 'resa', 'tåg'])
