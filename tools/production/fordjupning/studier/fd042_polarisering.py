import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

reading = ('Vargen som delade byn', [
 'I en liten by i Dalarna har frågan om vargen delat människorna i två läger. De som har får på sina gårdar är rädda för vargen. Andra vill skydda den. Debatten har blivit mer och mer polariserad.',
 'Polariseringen syns överallt: i lokaltidningen, på möten och på nätet. Byn är splittrad, och gamla vänner hälsar inte på varandra. Splittringen visar en större motsättning mellan stad och land.',
 'De mest extrema rösterna hörs mest. En del säger att alla som vill skydda vargen är dumma människor från staden. Andra säger att alla på landet hatar djur. Det skapar en känsla av vi och dom. Fördomar och misstro växer, och båda sidor bygger upp en fiendebild av den andra.',
 'Men Eva, som har får på sin gård, och Lisa, som bor i staden och älskar vargar, vill bygga broar. De är varandras motpoler i frågan, men de börjar träffas och prata. Snart hittar de en gemensam grund: båda vill att djuren på gårdarna ska vara säkra och att naturen ska må bra.',
 'Ingen av dem blir radikal. De möts på mitten i stället och föreslår bättre staket runt gårdarna. – Vi är inte överens om allt, men det är en början, säger Eva.',
 ], [
  ch('q1', 'detail', 'Vad har delat människorna i byn?', ['Frågan om vargen', 'En ny väg', 'Ett val', 'En skola som ska stänga'],
     'I en liten by i Dalarna har frågan om vargen delat människorna i två läger.', 'オオカミをめぐる{問題|もんだい}が、{村|むら}の{人々|ひとびと}を{二|ふた}つの{陣営|じんえい}に{分|わ}けました。'),
  ch('q2', 'usage', 'Vad betyder det att byn är splittrad?', ['Människorna i byn tycker olika och håller inte ihop', 'Byn har fått nya hus', 'Byn är mycket liten', 'Alla i byn tycker likadant'],
     'Byn är splittrad, och gamla vänner hälsar inte på varandra.', '{村人|むらびと}の{意見|いけん}が{分|わ}かれ、まとまっていないということです。'),
  ch('q3', 'detail', 'Vilken gemensam grund hittar Eva och Lisa?', ['Djuren ska vara säkra och naturen ska må bra', 'Vargen ska bort', 'Staden ska bestämma', 'Alla ska flytta till staden'],
     'Snart hittar de en gemensam grund: båda vill att djuren på gårdarna ska vara säkra och att naturen ska må bra.', '{家畜|かちく}の{安全|あんぜん}と{自然|しぜん}を{大切|たいせつ}にしたいという{点|てん}です。'),
  tf('q4', 'detail', 'Eva och Lisa tycker likadant om vargen från början.', False,
     'De är varandras motpoler i frågan, men de börjar träffas och prata.', '{二人|ふたり}は{最初|さいしょ}、{正反対|せいはんたい}の{意見|いけん}でした。'),
  tf('q5', 'inference', 'Eva och Lisa har inte löst alla problem.', True,
     '– Vi är inte överens om allt, men det är en början, säger Eva.', 'すべてに{合意|ごうい}したわけではなく、まだ{始|はじ}まりにすぎないと{言|い}っています。'),
 ])
conv = ('Ni pratar om polarisering och om hur man kan förstå varandra.',
 ['Finns det någon fråga i ditt land som har delat människor i två läger?', 'Varför hörs de mest extrema rösterna ofta mest?', 'Hur kan man bygga broar mellan människor som tycker olika?', 'Har du någon gång mötts på mitten med någon som tyckte helt annorlunda?'])
fd(42, 'polarisering', 'Polarisering', '{二極化|にきょくか}',
   'Lär dig tala om hur en fråga kan dela människor i två läger och om hur man kan bygga broar mellan dem.',
   '{一|ひと}つの{問題|もんだい}が{人々|ひとびと}を{二|ふた}つの{陣営|じんえい}に{分|わ}けてしまう{様子|ようす}と、その{間|あいだ}に{橋|はし}をかける{方法|ほうほう}について{話|はな}せるようになります。',
   'C1', reading, conv, tags=['debatt', 'samhälle', 'åsikter'])
