import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett mejl om städdag', [
 'Hej alla grannar! På lördag om två veckor har vi städdag på gården. Vi har valt den veckodagen eftersom de flesta är lediga då. Vi börjar klockan tio och håller på fram till ett.',
 'Dessförinnan ska alla ta bort sina saker från cykelrummet. Skriv gärna i förväg på listan i trappan vad du vill hjälpa till med.',
 'Vi grillar korv så fort arbetet är klart. Under tiden kan barnen leka på gården. Hälsningar, Lena i nummer 4',
 'Per läser mejlet samtidigt som han äter frukost. Han ringer Lena. – Jag kan inte komma klockan tio, jag jobbar fram till elva. – Ingen fara, säger Lena. Kom så fort du kan. Till dess klarar vi oss.',
 '– Ska jag köpa korv? frågar Per. – Nej, det gör jag innan dess, säger Lena. Men vänta, det ringer på dörren. Jag ringer dig strax igen!'],
 [ch('q1', 'detail', 'När håller städdagen på?', ['Från tio till ett', 'Från elva till ett', 'Hela dagen', 'Från tio till tolv'],
     'Vi börjar klockan tio och håller på fram till ett.', '10{時|じ}に{始|はじ}めて、1{時|じ}まで{続|つづ}けます。'),
  tf('q2', 'detail', 'Man ska ta bort sina saker från cykelrummet efter städdagen.', False,
     'Dessförinnan ska alla ta bort sina saker från cykelrummet.', '{掃除|そうじ}の{日|ひ}の{前|まえ}に、{自転車置|じてんしゃお}き{場|ば}から{自分|じぶん}の{物|もの}をどけなければなりません。'),
  ch('q3', 'usage', 'Lena skriver ”dessförinnan”. Vilket uttryck betyder ungefär samma sak?', ['Innan dess', 'Till dess', 'Under tiden', 'Strax'],
     'Dessförinnan ska alla ta bort sina saker från cykelrummet.', '「dessförinnan」は「innan dess」（それより{前|まえ}に）の{改|あらた}まった{言|い}い{方|かた}です。'),
  tf('q4', 'inference', 'Per kommer till städdagen senare än de andra.', True,
     '– Jag kan inte komma klockan tio, jag jobbar fram till elva.', 'ペールは11{時|じ}まで{仕事|しごと}なので、ほかの{人|ひと}より{遅|おそ}く{来|き}ます。'),
  ch('q5', 'detail', 'Vad kan barnen göra medan de vuxna städar?', ['Leka på gården', 'Grilla korv', 'Städa cykelrummet', 'Handla'],
     'Under tiden kan barnen leka på gården.', 'その{間|あいだ}、{子|こ}どもたちは{中庭|なかにわ}で{遊|あそ}べます。')])
conv = ('Ni pratar om hur man planerar en dag med grannar eller vänner och säger när saker ska hända.',
 ['Vilken veckodag tycker du bäst om? Varför?', 'Vad gör du i förväg när du ska ha gäster?',
  'Kan du göra två saker samtidigt, till exempel laga mat och prata i telefon?', 'Har ni städdag eller något liknande där du bor?'])
vd(107, 'saga-nar-nagot-ska-handa', 'Säga när något ska hända', '{物事|ものごと}が{起|お}こる{時|とき}を{言|い}う',
   'Lär dig säga vad som händer före, efter och samtidigt som något annat, och planera en dag med andra.',
   'あることの{前|まえ}、{後|あと}、{同時|どうじ}に{何|なに}が{起|お}こるかを{言|い}い、ほかの{人|ひと}と{一日|いちにち}の{予定|よてい}を{立|た}てられるようになります。',
   'B1', reading, conv, tags=['tid', 'planering', 'grannar'])
