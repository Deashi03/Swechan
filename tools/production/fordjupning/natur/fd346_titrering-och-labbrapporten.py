import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur sur är en citron?', [
 'En citron har en frisk arom och en sur smak. Men hur mycket syra innehåller saften egentligen? Det kan man ta reda på genom att titrera. I en laboration får studenterna pröva metoden och sedan skriva en labbrapport.',
 'Först pressar de saften ur en citron och silar den genom en sil, så att kärnor och fruktkött försvinner. Sedan mäter de upp tio milliliter saft i en kolv, häller i lite vatten och några droppar av ett ämne som blir rosa när lösningen inte längre är sur. Kolven ställs på en magnetomrörare, som rör om vätskan hela tiden.',
 'Ovanför kolven sitter en byrett i ett stativ. Det är ett långt och smalt glasrör med en skala och en kran nedtill. Byretten är skör, så man måste vara försiktig när man fyller på den med en bas av känd styrka. Studenterna fyller byretten till noll och öppnar sedan kranen lite, så att basen droppar ner i kolven.',
 'Till en början händer ingenting. Men plötsligt blir hela lösningen rosa. Det är färgomslaget, och då stänger de kranen genast. Sedan läser de av hur mycket bas som har gått åt. Av det kan de räkna ut hur mycket syra det fanns i saften. Ett enda försök räcker inte. Studenterna upprepar titreringen tre gånger för att se att de får ungefär samma resultat varje gång.',
 'Till sist skriver de labbrapporten. Den har flera delar: syfte, utförande, resultat och slutsats. Under utförande beskriver de steg för steg hur de gjorde, så tydligt att någon annan kan göra exakt samma försök.'],
 [ch('q1', 'detail', 'Varför silar studenterna citronsaften?', ['För att få bort kärnor och fruktkött', 'För att göra saften sötare', 'För att få fram aromen', 'För att saften ska bli rosa'],
     'Först pressar de saften ur en citron och silar den genom en sil, så att kärnor och fruktkött försvinner.', 'レモン{汁|じる}をこし{器|き}でこして、{種|たね}や{果肉|かにく}を{取|と}り{除|のぞ}きます。'),
  ch('q2', 'usage', 'Vad gör magnetomröraren?', ['Den rör om vätskan hela tiden', 'Den mäter volymen', 'Den värmer saften', 'Den gör lösningen rosa'],
     'Kolven ställs på en magnetomrörare, som rör om vätskan hela tiden.', 'マグネチックスターラーは、{液体|えきたい}をずっとかき{混|ま}ぜます。'),
  tf('q3', 'detail', 'Studenterna fyller byretten till den högsta siffran på skalan.', False,
     'Studenterna fyller byretten till noll och öppnar sedan kranen lite, så att basen droppar ner i kolven.', 'ビュレットはゼロまで{満|み}たします。'),
  ch('q4', 'inference', 'Vad visar färgomslaget?', ['Att man ska sluta droppa', 'Att byretten är tom', 'Att saften har blivit för varm', 'Att man måste fylla på byretten'],
     'Det är färgomslaget, och då stänger de kranen genast.', '{色|いろ}が{変|か}わったら、すぐにコックを{閉|し}めます。'),
  tf('q5', 'detail', 'Utförandet ska vara så tydligt att någon annan kan göra samma försök.', True,
     'Under utförande beskriver de steg för steg hur de gjorde, så tydligt att någon annan kan göra exakt samma försök.', '「{手順|てじゅん}」は、ほかの{人|ひと}が{同|おな}じ{実験|じっけん}をできるくらいはっきり{書|か}きます。')])
conv = ('Ni pratar om laborationer och om att skriva labbrapporter.',
 ['Har du titrerat något i skolan eller på universitetet?', 'Vad tycker du är svårast att skriva i en labbrapport?',
  'Varför är det viktigt att upprepa ett försök flera gånger?', 'Vilken frukt tycker du har den bästa aromen?'])
fd(346, 'titrering-och-labbrapporten', 'Titrering och labbrapporten', '{滴定|てきてい}と{実験|じっけん}レポート',
   'Lär dig beskriva hur en titrering går till och hur man skriver en tydlig labbrapport om ett försök.',
   '{滴定|てきてい}がどのように{行|おこな}われるかを{説明|せつめい}し、{実験|じっけん}についてわかりやすい{実験|じっけん}レポートを{書|か}けるようになります。',
   'B2', reading, conv, tags=['kemi', 'laboratorium'])
