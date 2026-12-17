import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Sara går igenom sina kostnader', [
 'I januari sätter sig Sara vid köksbordet för att se vad hon betalar för varje månad. – Det har blivit för mycket, säger hon till sin sambo Nils.',
 'Först tittar hon på sitt mobilabonnemang. Det är dyrt, och hon vill byta. Men abonnemanget har en bindningstid på tolv månader, och den går ut först i maj. – Då får jag vänta, suckar hon.',
 'Sedan kommer gymkortet. Hon har inte tränat sedan oktober. Som tur är betalar hon månadsvis, så hon kan säga upp det direkt. Hon går ur en bokklubb också, för hon läser nästan aldrig böckerna.',
 'Men en sak vill hon behålla. Sara blev medlem i en fotoklubb förra året, och där trivs hon mycket bra. Årsavgiften är inte hög, och med medlemskortet får hon lägre pris i en affär för kameror.',
 'Till sist ska Sara skicka ett brev till sin mormor med några foton från klubben. Hon lägger brevet på brevvågen. – Det har övervikt, säger Nils. Du behöver ett frimärke till. Sara skrattar. – Ser du, det kostar alltid lite mer än man tror.'],
 [ch('q1', 'detail', 'När går bindningstiden för mobilabonnemanget ut?', ['I maj', 'I januari', 'I oktober', 'Om tolv år'],
     'Men abonnemanget har en bindningstid på tolv månader, och den går ut först i maj.', '{契約|けいやく}の{縛|しば}りは5{月|がつ}に{終|お}わります。'),
  ch('q2', 'inference', 'Varför kan Sara säga upp gymkortet direkt?', ['Hon betalar månadsvis.', 'Hon har tränat mycket.', 'Gymmet har stängt.', 'Kortet har ingen årsavgift.'],
     'Som tur är betalar hon månadsvis, så hon kan säga upp det direkt.', '{月払|つきばら}いなので、すぐに{解約|かいやく}できます。'),
  ch('q3', 'usage', 'Vad betyder det att Sara ”går ur” bokklubben?', ['Hon slutar vara medlem.', 'Hon går ut ur huset.', 'Hon blir medlem.', 'Hon betalar årsavgiften.'],
     'Hon går ur en bokklubb också, för hon läser nästan aldrig böckerna.', '「gå ur」は{会員|かいいん}をやめるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Sara vill sluta i fotoklubben.', False,
     'Sara blev medlem i en fotoklubb förra året, och där trivs hon mycket bra.', 'サラは{写真|しゃしん}クラブが{気|き}に{入|い}っていて、やめたくありません。'),
  tf('q5', 'inference', 'Brevet väger mer än ett frimärke räcker till.', True,
     '– Det har övervikt, säger Nils.', '{手紙|てがみ}が{重量|じゅうりょう}オーバーなので、{切手|きって}がもう1{枚|まい}{必要|ひつよう}です。')])
conv = ('Ni pratar om abonnemang och om att vara medlem i en klubb.',
 ['Vilka abonnemang har du? Är de värda pengarna?', 'Har du varit med om en lång bindningstid? Vad tyckte du?', 'Är du medlem i någon klubb eller förening?', 'Skickar du fortfarande brev med posten? Till vem?'])
v3(175, 'abonnemang-och-medlemskap', 'Abonnemang och medlemskap', '{契約|けいやく}と{会員|かいいん}',
   'Lär dig prata om abonnemang och medlemskap, förstå villkor som bindningstid och avgifter och säga att du vill sluta eller börja som medlem.',
   '{契約|けいやく}や{会員|かいいん}について{話|はな}し、{契約期間|けいやくきかん}の{縛|しば}りや{料金|りょうきん}などの{条件|じょうけん}を{理解|りかい}して、{入会|にゅうかい}や{退会|たいかい}の{希望|きぼう}を{伝|つた}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'ekonomi', 'abonnemang'])
