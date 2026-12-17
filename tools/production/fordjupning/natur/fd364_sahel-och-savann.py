import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Mellan öknen och regnskogen', [
 'I norra Afrika ligger Sahara, världens största heta öken. Där råder ett ökenklimat, och det kan gå flera år mellan två regn. Söder om Sahara ligger Sahel, ett långt bälte av halvöken och torr slätt som går genom hela Afrika, från Atlanten i väster till Röda havet i öster. Ännu längre söderut tar savannen vid, ett stort område med gräs och några få träd.',
 'Sahel är nederbördsfattigt. Under torrtiden, som varar i åtta eller nio månader, regnar det nästan inte alls. Gräset blir gult, och många brunnar blir tomma. Sedan kommer regnen under några korta sommarmånader, och då blir landskapet plötsligt grönt.',
 'Många familjer i Sahel lever av sina djur. De flyttar med kor, getter och får för att hitta gräs och vatten. Men när befolkningen växer och djuren blir fler, finns det risk för överbetning. För många djur äter gräset på samma plats, och växterna hinner inte växa upp igen. Till slut blir marken bar, och vinden tar med sig den lösa jorden.',
 'Överbetning, torka och ett varmare klimat leder tillsammans till ökenspridning. Land som förut var grönt blir mer och mer likt en öken. För att stoppa ökenspridningen har flera länder i Sahel sedan 2007 planterat träd i ett långt bälte genom Afrika. Projektet kallas den gröna muren.',
 'I städerna i Sahel är marknaden en viktig plats. Vid matstånden lagar man mat på öppen eld, och gatuförsäljare går omkring och säljer frukt, vatten och nötter till dem som går förbi.'],
 [ch('q1', 'detail', 'Var ligger Sahel?', ['Söder om Sahara', 'Norr om Sahara', 'Mitt i Sahara', 'Vid Medelhavet'],
     'Söder om Sahara ligger Sahel, ett långt bälte av halvöken och torr slätt som går genom hela Afrika, från Atlanten i väster till Röda havet i öster.', 'サヘルはサハラ{砂漠|さばく}の{南|みなみ}にあります。'),
  tf('q2', 'detail', 'Torrtiden i Sahel är kort.', False,
     'Under torrtiden, som varar i åtta eller nio månader, regnar det nästan inte alls.', 'サヘルの{乾季|かんき}は8〜9か{月|げつ}も{続|つづ}きます。'),
  ch('q3', 'usage', 'Vad är överbetning?', ['När för många djur äter gräset på samma plats', 'När det regnar för mycket', 'När man planterar för många träd', 'När djuren flyttar för långt'],
     'För många djur äter gräset på samma plats, och växterna hinner inte växa upp igen.', '{同|おな}じ{場所|ばしょ}で{多|おお}すぎる{動物|どうぶつ}が{草|くさ}を{食|た}べ、{植物|しょくぶつ}が{生|は}え{直|なお}す{時間|じかん}がないことです。'),
  ch('q4', 'inference', 'Varför planterar länderna i Sahel träd?', ['För att stoppa ökenspridningen', 'För att djuren ska få mat', 'För att bygga hus', 'För att få mer skugga i städerna'],
     'För att stoppa ökenspridningen har flera länder i Sahel sedan 2007 planterat träd i ett långt bälte genom Afrika.', '{砂漠化|さばくか}を{止|と}めるために、サヘルのいくつかの{国|くに}が、2007{年|ねん}からアフリカを{横切|よこぎ}る{帯|おび}のように{木|き}を{植|う}えてきました。'),
  tf('q5', 'detail', 'Gatuförsäljarna på marknaden säljer bland annat vatten.', True,
     'Vid matstånden lagar man mat på öppen eld, och gatuförsäljare går omkring och säljer frukt, vatten och nötter till dem som går förbi.', '{物売|ものう}りは、くだもの、{水|みず}、ナッツなどを{売|う}っています。')])
conv = ('Ni pratar om torra områden och om hur man kan stoppa ökenspridning.',
 ['Har du varit i ett område med ökenklimat eller savann? Hur var det?', 'Vad tycker du om idén med den gröna muren?',
  'Brukar du köpa mat vid matstånd eller av gatuförsäljare? Var?', 'Vad tror du är svårast med att leva i ett nederbördsfattigt land?'])
fd(364, 'sahel-och-savann', 'Sahel och savann', 'サヘルとサバンナ',
   'Lär dig beskriva naturen och klimatet söder om Sahara och förklara hur ökenspridning uppstår och vad man gör för att stoppa den.',
   'サハラ{砂漠|さばく}の{南|みなみ}の{自然|しぜん}と{気候|きこう}を{説明|せつめい}し、{砂漠化|さばくか}がどのように{起|お}こり、それを{止|と}めるために{何|なに}をしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'Afrika', 'klimat'])
