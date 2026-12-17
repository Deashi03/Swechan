import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Aiko ska prata på mötet', [
 'Aiko har arbetat på ett svenskt företag i två år. Nu har chefen bett henne att berätta om sitt projekt på ett stort möte. Aiko blir glad, men också nervös.',
 'På kvällen börjar hon tvivla på sig själv. – Min svenska är inte tillräckligt bra, säger hon till Erik. Alla kommer att höra mina fel. Hennes osäkerhet växer för varje timme.',
 'Erik lyssnar. – Du är alltid så självkritisk, säger han. Lite självkritik är bra, men du är för hård mot dig själv. Du duger precis som du är. Dina idéer är värdefulla för företaget.',
 'Aiko tänker på det han säger. Hennes självtvivel handlar inte om projektet. Hon vet att projektet är bra. Det handlar mer om hennes självkänsla: hon är rädd att andra ska tycka att hon är konstig.',
 'Nästa dag håller hon sitt tal. Hon pratar lugnt och tittar på kollegorna. Efteråt säger chefen att det var mycket intressant. På vägen hem känner sig Aiko mer självsäker. Nu förstår hon att det är viktigt att tro på sig själv.',
 ], [
  ch('q1', 'detail', 'Vad ska Aiko göra på mötet?', ['Berätta om sitt projekt', 'Skriva protokoll', 'Laga lunch', 'Lära kollegorna japanska'],
     'Nu har chefen bett henne att berätta om sitt projekt på ett stort möte.', '{上司|じょうし}はアイコに、{大|おお}きな{会議|かいぎ}で{自分|じぶん}のプロジェクトについて{話|はな}すように{頼|たの}みました。'),
  tf('q2', 'detail', 'Aiko är orolig för sin svenska.', True,
     '– Min svenska är inte tillräckligt bra, säger hon till Erik.', 'アイコは「{自分|じぶん}のスウェーデン{語|ご}は{十分|じゅうぶん}じゃない」と{言|い}っています。'),
  ch('q3', 'usage', 'Vad menar Erik när han säger ”Du duger precis som du är”?', ['Aiko är tillräckligt bra.', 'Aiko måste bli bättre.', 'Aiko ska inte prata på mötet.', 'Aiko ska byta jobb.'],
     'Du duger precis som du är.', 'エリックは、アイコはそのままで{十分|じゅうぶん}だと{言|い}っています。'),
  ch('q4', 'inference', 'Vad handlar Aikos självtvivel mest om?', ['Hur andra ser på henne', 'Om projektet är bra', 'Om chefen tycker om henne', 'Hur långt mötet är'],
     'Det handlar mer om hennes självkänsla: hon är rädd att andra ska tycka att hon är konstig.', 'アイコの{不安|ふあん}は、ほかの{人|ひと}に{変|へん}だと{思|おも}われることへの{恐|おそ}れから{来|き}ています。'),
  tf('q5', 'detail', 'Mötet går dåligt för Aiko.', False,
     'Efteråt säger chefen att det var mycket intressant.', '{会議|かいぎ}のあと、{上司|じょうし}は「とても{興味深|きょうみぶか}かった」と{言|い}いました。'),
 ])
conv = ('Ni pratar om självkänsla och om att tro på sig själv.',
 ['När tvivlar du på dig själv?', 'Är du självkritisk? Är det bra eller dåligt?', 'Hur kan man få bättre självkänsla?', 'Vad säger du till en vän som inte tror på sig själv?'])
v2(78, 'sjalvkansla-och-sjalvtvivel', 'Självkänsla och självtvivel', '{自己肯定感|じここうていかん}と{自己不信|じこふしん}',
   'Lär dig prata om när du känner dig osäker, om att vara hård mot dig själv och om att tro på dig själv.',
   '{自信|じしん}が{持|も}てないとき、{自分|じぶん}に{厳|きび}しくしてしまうこと、そして{自分|じぶん}を{信|しん}じることについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'arbete'])
