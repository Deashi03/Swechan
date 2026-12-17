import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att beskriva en växt', [
 'När man vill ta reda på vad en växt heter, börjar man ofta med stjälken och bladen. En flora, en bok om växter, frågar till exempel om stjälken är örtartad eller vedartad. En örtartad stjälk är mjuk och grön, som hos en maskros eller en solros. Den dör ofta på hösten. En vedartad stjälk är hård som trä och lever kvar år efter år, som hos träd och buskar.',
 'Ett vanligt blad har två delar. Bladskaftet är den smala delen som håller fast bladet vid stjälken. Bladskivan är den breda, platta delen som tar emot ljuset. I bladskivan går bladnerverna, som för vatten och näring. Hos gräs går bladnerverna parallellt, medan de hos björken bildar ett nät.',
 'Bladkanten säger också mycket. Den kan vara hel och slät, eller ha små tänder som en såg. Lika viktig är bladställningen, alltså hur bladen sitter på stjälken. De kan sitta ett och ett på olika höjd, två och två mitt emot varandra eller flera i en ring runt stjälken.',
 'Vissa växter har ett sammansatt blad. Det består av flera små blad på samma bladskaft. Rönnen och klövern är två exempel. Många växter, som maskrosen, har en bladrosett: bladen sitter i en ring tätt mot marken och ser ut som en platt blomma. På så sätt får de mycket ljus och tar plats från andra växter.',
 'Hos ärtor har en del av bladet blivit ett klänge, och vindruvor har också klängen. Ett klänge är en tunn tråd som snurrar sig runt en pinne eller en annan växt. Med hjälp av klängena kan växten klättra uppåt mot ljuset utan att ha en stark stjälk.'],
 [ch('q1', 'detail', 'Vad händer ofta med en örtartad stjälk på hösten?', ['Den dör', 'Den blir hård som trä', 'Den växer snabbare', 'Den får nya blad'],
     'Den dör ofta på hösten.', '{草本|そうほん}の{茎|くき}は、{秋|あき}になると{枯|か}れることが{多|おお}いです。'),
  ch('q2', 'usage', 'Vilken del av bladet håller fast det vid stjälken?', ['Bladskaftet', 'Bladskivan', 'Bladnerven', 'Bladkanten'],
     'Bladskaftet är den smala delen som håller fast bladet vid stjälken.', '{葉柄|ようへい}は、{葉|は}を{茎|くき}につなぐ{細|ほそ}い{部分|ぶぶん}です。'),
  tf('q3', 'detail', 'Hos gräs bildar bladnerverna ett nät.', False,
     'Hos gräs går bladnerverna parallellt, medan de hos björken bildar ett nät.', 'イネ{科|か}の{草|くさ}では{葉脈|ようみゃく}が{平行|へいこう}に{走|はし}り、シラカバでは{網|あみ}の{目|め}のようになります。'),
  ch('q4', 'usage', 'Vilken växt har ett sammansatt blad, enligt texten?', ['Rönnen', 'Björken', 'Solrosen', 'Ärtan'],
     'Rönnen och klövern är två exempel.', 'ナナカマドとクローバーが{複葉|ふくよう}の{例|れい}です。'),
  tf('q5', 'inference', 'En växt med klängen behöver inte en stark stjälk för att komma upp mot ljuset.', True,
     'Med hjälp av klängena kan växten klättra uppåt mot ljuset utan att ha en stark stjälk.', '{巻|ま}きひげのおかげで、{強|つよ}い{茎|くき}がなくても{光|ひかり}に{向|む}かって{上|うえ}へのぼれます。')])
conv = ('Ni pratar om växter som ni har hemma eller ser ute.',
 ['Vilka växter har du hemma? Hur ser deras blad ut?', 'Kan du några namn på växter på både svenska och japanska?',
  'Har du använt en flora eller en app för att ta reda på vad en växt heter?', 'Vilken växt tycker du har de vackraste bladen?'])
fd(521, 'stjalkar-och-blad', 'Stjälkar och blad', '{茎|くき}と{葉|は}',
   'Lär dig beskriva en växts stjälk och blad med rätt ord, så att du kan jämföra växter och ta reda på vad de heter.',
   '{植物|しょくぶつ}の{茎|くき}と{葉|は}を{正|ただ}しい{言葉|ことば}で{説明|せつめい}し、{植物|しょくぶつ}を{比|くら}べたり{名前|なまえ}を{調|しら}べたりできるようになります。',
   'B2', reading, conv, tags=['biologi', 'växter'])
