import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ett brev till Kyoto', [
 'Eva har en gammal vän i Kyoto som heter Naoko. De träffades när de studerade i Lund för många år sedan. Nu fyller Naoko femtio, och Eva vill skicka ett riktigt brev i stället för ett mejl.',
 'Hon köper fint brevpapper med blommor och skriver två sidor för hand. Hon lägger också i en liten bok om Skåne. Eftersom boken kan gå sönder väljer hon ett vadderat kuvert i stället för ett vanligt kuvert.',
 'Hon förseglar kuvertet med lite extra tejp, så att det inte öppnas på vägen. Sedan skriver hon Naokos adress mitt på och sin egen adress på baksidan.',
 'Hemma har hon ett frimärksark som hon köpte förra året, men hon vet inte om de räcker. Portot till Japan är högre än för brev inom Sverige, och ett tjockt kuvert kostar mer. Hon frågar i butiken där hon lämnar post. – Du behöver tre frimärken, säger mannen i kassan.',
 'Eva klistrar på frimärkena uppe till höger på kuvertet. På bordet hemma ligger ett fönsterkuvert från banken som hon inte har öppnat. – Det kan vänta, tänker hon. I dag är det roligare att skicka post än att få den.',
 ], [
  ch('q1', 'inference', 'Varför väljer Eva ett vadderat kuvert?', ['Boken kan gå sönder.', 'Det är billigare.', 'Hon har inga andra kuvert.', 'Naoko vill ha det.'],
     'Eftersom boken kan gå sönder väljer hon ett vadderat kuvert i stället för ett vanligt kuvert.', '{本|ほん}が{傷|いた}まないように、クッション{封筒|ふうとう}を{選|えら}びます。'),
  ch('q2', 'detail', 'Hur förseglar Eva kuvertet?', ['Med lite extra tejp', 'Med ett frimärke', 'Hon gör det inte.', 'Med lim'],
     'Hon förseglar kuvertet med lite extra tejp, så att det inte öppnas på vägen.', 'エヴァは{途中|とちゅう}で{開|あ}かないように、テープを{多|おお}めに{使|つか}って{封|ふう}をします。'),
  tf('q3', 'detail', 'Det kostar lika mycket att skicka brevet till Japan som inom Sverige.', False,
     'Portot till Japan är högre än för brev inom Sverige, och ett tjockt kuvert kostar mer.', '{日本|にほん}{宛|あ}ての{郵便|ゆうびん}{料金|りょうきん}は、スウェーデン{国内|こくない}より{高|たか}いです。'),
  ch('q4', 'usage', 'Var sätter Eva frimärkena?', ['Uppe till höger', 'Mitt på kuvertet', 'På baksidan', 'Nere till vänster'],
     'Eva klistrar på frimärkena uppe till höger på kuvertet.', 'エヴァは{切手|きって}を{封筒|ふうとう}の{右上|みぎうえ}に{貼|は}ります。'),
  tf('q5', 'inference', 'Fönsterkuvertet från banken är inte viktigt för Eva i dag.', True,
     '– Det kan vänta, tänker hon.', 'エヴァは{銀行|ぎんこう}からの{窓|まど}つき{封筒|ふうとう}を、{今日|きょう}は{開|あ}けなくていいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att skriva och skicka brev.',
 ['När skrev du ett brev för hand senast?', 'Vad skickar du hellre: ett brev, ett kort eller ett mejl? Varför?', 'Var sätter man frimärket i Japan?', 'Vad får du mest av i brevlådan i dag?'])
v3(272, 'kuvert-och-frimarken', 'Kuvert och frimärken', '{封筒|ふうとう}と{切手|きって}',
   'Lär dig berätta hur du gör i ordning och skickar ett brev, och fråga vad det kostar.',
   '{手紙|てがみ}を{準備|じゅんび}して{送|おく}る{手順|てじゅん}を{話|はな}し、{料金|りょうきん}をたずねられるようになります。',
   'B1', reading, conv, tags=['vardag', 'post', 'brev'])
