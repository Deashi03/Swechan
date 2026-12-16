import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En resa till jordens mitt', [
 'Om man skär rakt genom jordklotet, ser man att det består av flera skikt, ungefär som en lök. I skolböcker finns därför ofta ett tvärsnitt av jorden, där man ser alla skikten på en gång.',
 'Längst ut ligger jordskorpan. Den är mycket tunn jämfört med resten av jorden, ungefär som skalet på ett äpple. Det finns två sorters jordskorpa. Den kontinentala jordskorpan finns under länderna och är oftast 30–50 kilometer tjock. Den oceaniska jordskorpan finns under haven. Den är bara 5–10 kilometer tjock men tyngre än den kontinentala.',
 'Ingen människa har sett jordens inre. Det djupaste borrhålet som man har gjort finns på Kolahalvön i Ryssland. Det är drygt tolv kilometer djupt, men det har ändå inte gått igenom jordskorpan. Allt vi vet om jordens inre har vi fått veta på andra sätt, framför allt genom att studera hur vågor från jordbävningar rör sig genom jorden.',
 'Under jordskorpan ligger manteln, som är ungefär 2 900 kilometer tjock. Den består av het sten. Stenen är fast, men den rör sig ändå mycket långsamt. I manteln finns konvektionsströmmar: het sten stiger uppåt, kyls av och sjunker sedan ner igen. Det är de strömmarna som får jordskorpans plattor att röra sig några centimeter varje år.',
 'Längst in ligger jordens kärna, som mest består av järn. Den har två delar. I den yttre kärnan är det så hett att järnet har smält. När det flytande järnet rör sig, blir jorden en stor magnet. Den inre kärnan är omkring 5 000 grader varm, men den är ändå fast, eftersom trycket där är så enormt.'],
 [ch('q1', 'usage', 'Vad visar ett tvärsnitt av jorden?', ['Hur jorden ser ut inuti', 'Hur jorden ser ut från rymden', 'Var länderna ligger', 'Hur djupt haven är'],
     'I skolböcker finns därför ofta ett tvärsnitt av jorden, där man ser alla skikten på en gång.', '{地球|ちきゅう}の{断面図|だんめんず}では、すべての{層|そう}を{一度|いちど}に{見|み}ることができます。'),
  tf('q2', 'detail', 'Den oceaniska jordskorpan är tjockare än den kontinentala.', False,
     'Den är bara 5–10 kilometer tjock men tyngre än den kontinentala.', '{海洋地殻|かいようちかく}の{厚|あつ}さは5〜10キロメートルしかなく、{大陸地殻|たいりくちかく}より{薄|うす}いです。'),
  ch('q3', 'inference', 'Hur vet forskarna hur jordens inre ser ut?', ['De studerar vågor från jordbävningar', 'De har borrat ner till kärnan', 'De har rest dit', 'De har tagit prov på manteln i borrhål'],
     'Allt vi vet om jordens inre har vi fått veta på andra sätt, framför allt genom att studera hur vågor från jordbävningar rör sig genom jorden.', '{地震|じしん}の{波|なみ}が{地球|ちきゅう}の{中|なか}をどう{伝|つた}わるかを{調|しら}べてわかりました。'),
  ch('q4', 'detail', 'Vad får jordskorpans plattor att röra sig?', ['Konvektionsströmmar i manteln', 'Järnet i den inre kärnan', 'Vågor i haven', 'Borrhål i jordskorpan'],
     'Det är de strömmarna som får jordskorpans plattor att röra sig några centimeter varje år.', 'マントルの{対流|たいりゅう}が、{地殻|ちかく}のプレートを{毎年|まいとし}{数|すう}センチメートル{動|うご}かしています。'),
  tf('q5', 'detail', 'Järnet i den yttre kärnan är flytande.', True,
     'I den yttre kärnan är det så hett att järnet har smält.', '{外核|がいかく}はとても{熱|あつ}いので、{鉄|てつ}が{溶|と}けています。')])
conv = ('Ni pratar om hur jorden är byggd och om jordbävningar.',
 ['Vad tror du att man skulle se om man kunde resa till jordens inre?', 'Japan har många jordbävningar. Varför är det så, tror du?',
  'Har du sett en konvektionsström i köket, till exempel i en kastrull med soppa?', 'Vilket av jordens skikt tycker du är mest intressant? Varför?'])
fd(367, 'manteln-och-karnan', 'Manteln och kärnan', 'マントルと{核|かく}',
   'Lär dig beskriva hur jorden är byggd, från jordskorpan till kärnan, och förklara hur forskarna vet hur det ser ut därinne.',
   '{地殻|ちかく}から{核|かく}まで、{地球|ちきゅう}がどのようにできているかを{説明|せつめい}し、{研究者|けんきゅうしゃ}が{内部|ないぶ}の{様子|ようす}をどうやって{知|し}ったかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geologi', 'jorden'])
