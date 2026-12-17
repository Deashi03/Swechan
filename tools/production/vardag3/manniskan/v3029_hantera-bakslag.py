import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ett svårt år', [
 'Saras kafé har varit öppet i ett halvår. Det har gått bra, men i oktober kommer ett stort bakslag: en läcka i köket gör att kaféet måste stänga i två månader.',
 'Det blir en tung period. Sara har redan haft flera motgångar, och nu känner hon att hon är nära en livskris. Det är kämpigt att gå upp på morgnarna.',
 'Hennes bror Emil säger: – Det är tufft nu, men du måste bita ihop. Ta en dag i taget. Sara försöker stå ut med ovissheten.',
 'Efter några veckor börjar hon orka vidare. Hon kan ta sig igenom den svåra tiden med hjälp av vänner och familj. I december öppnar kaféet igen. – Det värsta är över, säger hon.',
 'Sara har lärt sig att man kan komma igen efter ett bakslag. Hon vill hitta tillbaka till glädjen i jobbet. – Jag har blivit mer motståndskraftig, säger hon.'],
 [ch('q1', 'detail', 'Vad händer med kaféet i oktober?', ['En läcka i köket gör att det måste stänga', 'Det brinner', 'Personalen slutar', 'Det kommer för få kunder'],
     'Det har gått bra, men i oktober kommer ett stort bakslag: en läcka i köket gör att kaféet måste stänga i två månader.', '10{月|がつ}に{台所|だいどころ}で{水漏|みずも}れがあり、カフェは2か{月|げつ}{休業|きゅうぎょう}しなければなりません。'),
 ch('q2', 'usage', 'Vad menar Emil med att Sara måste bita ihop?', ['Hon måste vara stark och fortsätta fast det är svårt', 'Hon måste äta mindre', 'Hon måste vara tyst', 'Hon måste ge upp kaféet'],
     '– Det är tufft nu, men du måste bita ihop.', '「bita ihop」は「{歯|は}を{食|く}いしばる」、つまりつらくても{我慢|がまん}してがんばるという{意味|いみ}です。'),
 ch('q3', 'detail', 'Vad säger Emil att Sara ska göra?', ['Ta en dag i taget', 'Sälja kaféet', 'Flytta', 'Byta jobb'],
     'Ta en dag i taget.', 'エミルは、{先|さき}のことを{考|かんが}えすぎずに1{日|にち}ずつ{過|す}ごすように{言|い}います。'),
 ch('q4', 'detail', 'När öppnar kaféet igen?', ['I december', 'I oktober', 'I januari', 'På sommaren'],
     'I december öppnar kaféet igen.', 'カフェは12{月|がつ}にまた{開|ひら}きます。'),
 tf('q5', 'inference', 'Sara har blivit starkare efter bakslaget.', True,
     '– Jag har blivit mer motståndskraftig, säger hon.', 'サラは「{前|まえ}より{打|う}たれ{強|づよ}くなった」と{言|い}っています。')])
conv = ('Ni pratar om att hantera bakslag.',
 ['Har du haft ett stort bakslag i livet?', 'Vad hjälper dig att orka vidare när det är tufft?', 'Brukar du bita ihop eller prata om dina känslor?', 'Vad betyder det att ta en dag i taget?'])
v3(29, 'hantera-bakslag', 'Hantera bakslag', '{挫折|ざせつ}への{対処|たいしょ}',
   'Lär dig prata om svåra perioder och motgångar, och om hur man orkar vidare och hittar tillbaka.',
   'つらい{時期|じき}や{逆境|ぎゃっきょう}について、またどのように{前|まえ}に{進|すす}み、{元|もと}の{自分|じぶん}を{取|と}り{戻|もど}すかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['stress', 'bakslag'])
