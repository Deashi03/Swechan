import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.brädda.1', defSv='Släppa ut avloppsvatten i en sjö eller ett vattendrag utan att det har blivit rent, när ledningarna eller reningsverket inte kan ta emot allt.')
reading = ('När vatten hamnar på fel ställe', [
 'Vatten i ledningar gör stor nytta, men när det hamnar på fel ställe kan det bli dyrt. Vatten som läcker ut och avlopp som får stopp är bland de vanligaste skadorna i svenska hem.',
 'I köket börjar många stopp med fett. När man häller ut fett från stekpannan i diskhon blir det hårt när det kommer ut i det kalla röret. Med tiden bildas en fettpropp som stoppar avloppet. Om man inte kan rensa det själv får man beställa en spolbil, som sprutar in vatten med mycket högt tryck och spolar röret rent. Det är bättre att torka ur pannan med papper.',
 'En läcka märks inte alltid direkt. Ofta är det först när en fuktfläck syns i taket under badrummet som man förstår att något är fel. Därför lägger många en läckagevakt på golvet under diskmaskinen och tvättmaskinen. Om den blir blöt piper den, och en del modeller stänger själva av vattnet.',
 'Ute i staden kan det bli ett rörbrott, när en gammal huvudledning spricker under gatan. Vattnet kan då komma upp genom vägbanan, och hela kvarteret kan bli utan vatten i flera timmar. Ibland skadas ledningar också vid ett vägbygge, när en grävmaskin träffar ett rör. Om vattnet är borta länge ställer kommunen ut behållare med nödvatten, där man kan hämta dricksvatten i egna flaskor.',
 'Vid kraftiga regn kan avloppsledningarna bli så fulla att reningsverket inte kan ta emot allt. Då kan man bli tvungen att brädda, alltså släppa ut avloppsvatten direkt i en sjö. Det görs för att vattnet inte ska komma upp i källarna, men efteråt kan det bli förbjudet att bada.'],
 [ch('q1', 'detail', 'Vad gör en spolbil?', ['Sprutar in vatten med högt tryck och spolar röret rent', 'Delar ut nödvatten', 'Lagar vägbanan', 'Piper när golvet blir blött'],
     'Om man inte kan rensa det själv får man beställa en spolbil, som sprutar in vatten med mycket högt tryck och spolar röret rent.', '{自分|じぶん}で{掃除|そうじ}できないときは、{高圧洗浄車|こうあつせんじょうしゃ}を{呼|よ}びます。{高圧洗浄車|こうあつせんじょうしゃ}はとても{高|たか}い{圧力|あつりょく}で{水|みず}を{吹|ふ}きこみ、{管|かん}をきれいに{洗|あら}い{流|なが}します。'),
  tf('q2', 'detail', 'En läcka märks alltid direkt.', False,
     'En läcka märks inte alltid direkt.', '{水|みず}もれは、いつもすぐに{気|き}づくとはかぎりません。'),
  ch('q3', 'usage', 'Var lägger man ofta en läckagevakt?', ['Under diskmaskinen och tvättmaskinen', 'I diskhon', 'På vägbanan', 'I huvudledningen'],
     'Därför lägger många en läckagevakt på golvet under diskmaskinen och tvättmaskinen.', 'そのため、{多|おお}くの{人|ひと}が{食器洗|しょっきあら}い{機|き}や{洗濯機|せんたくき}の{下|した}の{床|ゆか}に{漏水|ろうすい}センサーを{置|お}いています。'),
  ch('q4', 'inference', 'Hur kan man undvika en fettpropp?', ['Torka ur stekpannan med papper', 'Hälla fettet i diskhon', 'Beställa nödvatten', 'Spola golvet i garaget'],
     'Det är bättre att torka ur pannan med papper.', 'フライパンは{紙|かみ}でふき{取|と}るほうがいいです。'),
  tf('q5', 'inference', 'När man bräddar skyddar man källarna, men sjön blir smutsigare.', True,
     'Det görs för att vattnet inte ska komma upp i källarna, men efteråt kan det bli förbjudet att bada.', 'それは{水|みず}が{地下室|ちかしつ}に{上|あ}がってこないようにするためですが、そのあと{泳|およ}ぐことが{禁止|きんし}されることがあります。')])
conv = ('Ni pratar om vattenskador och vad man kan göra för att undvika dem.',
 ['Har du haft en läcka eller ett stopp hemma? Vad gjorde du?', 'Vad gör du med fettet efter att du har stekt något?',
  'Skulle du köpa en läckagevakt? Varför eller varför inte?', 'Hur skulle du klara dig om kranvattnet var borta i två dagar?'])
fd(288, 'lackor-och-stopp', 'Läckor och stopp', '{水|みず}もれと{詰|つ}まり',
   'Lär dig förklara vad som orsakar läckor och stopp, hur man upptäcker dem och vad som händer när vattnet försvinner.',
   '{水|みず}もれや{詰|つ}まりの{原因|げんいん}、それに{気|き}づく{方法|ほうほう}、そして{水|みず}が{止|と}まったときに{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])
