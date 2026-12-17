import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att skilja ämnen åt', [
 'En stor del av arbetet i ett kemilaboratorium handlar om att skilja ämnen i en blandning från varandra. Vilken metod man väljer beror på hur ämnena skiljer sig åt: i storlek, i densitet eller i kokpunkt.',
 'Ett mycket enkelt sätt är att låta tiden arbeta. Om man låter vatten med sand stå stilla, sjunker sanden och bildar en bottensats. Sedan kan man dekantera vattnet, alltså försiktigt hälla över det klara vattnet till ett annat kärl. Det går fortare med en centrifug. Den snurrar provrör så snabbt att de tunga delarna trycks ner mot botten. På sjukhus skiljer man på det sättet blodkropparna från blodets vätska.',
 'Om man filtrerar en blandning, stannar de fasta kornen kvar i filtret. Den vätska som rinner igenom kallas filtrat. Två vätskor som inte blandar sig, som olja och vatten, kan man i stället skilja i en skiljetratt. Vattnet är tyngre och lägger sig i botten. När man öppnar kranen nedtill, rinner vattnet ut först.',
 'Färger i bläck kan man separera med kromatografi. Man gör en prick på ett filterpapper och ställer det i lite vatten. Vattnet sugs uppåt och tar med sig färgerna olika långt.',
 'Salt som har löst sig i vatten kan man varken filtrera eller dekantera bort. Då kan man destillera. Man värmer vattnet, så att det blir ånga. Ångan går genom en kylare, ett glasrör med kallt vatten runt om, och blir till vatten igen i ett annat kärl. Saltet blir kvar i kolven. Kolven och kylaren sitter fast i ett stativ. För att ta reda på hur stark en lösning är kan man också titrera den, alltså droppa i en annan lösning tills färgen ändras.'],
 [ch('q1', 'detail', 'Vad händer med sanden när vatten med sand står stilla?', ['Den sjunker och bildar en bottensats', 'Den löser sig i vattnet', 'Den flyter upp till ytan', 'Den blir till ånga'],
     'Om man låter vatten med sand stå stilla, sjunker sanden och bildar en bottensats.', '{砂|すな}は{沈|しず}んで、{底|そこ}に{沈殿物|ちんでんぶつ}ができます。'),
  ch('q2', 'usage', 'Vad betyder det att dekantera vattnet?', ['Att försiktigt hälla över det klara vattnet', 'Att värma vattnet', 'Att filtrera vattnet', 'Att snurra vattnet i en centrifug'],
     'Sedan kan man dekantera vattnet, alltså försiktigt hälla över det klara vattnet till ett annat kärl.', '「dekantera」は、{澄|す}んだ{水|みず}だけをそっと{別|べつ}の{容器|ようき}に{注|そそ}ぎ{移|うつ}すことです。'),
  tf('q3', 'detail', 'I en skiljetratt rinner oljan ut först.', False,
     'När man öppnar kranen nedtill, rinner vattnet ut först.', '{下|した}のコックを{開|あ}けると、{先|さき}に{水|みず}が{流|なが}れ{出|で}ます。'),
  ch('q4', 'inference', 'Varför måste man destillera för att få bort salt ur vatten?', ['Saltet har löst sig i vattnet', 'Saltet är för tungt', 'Saltkornen är för stora', 'Saltet flyter på ytan'],
     'Salt som har löst sig i vatten kan man varken filtrera eller dekantera bort. Då kan man destillera.', '{水|みず}に{溶|と}けた{塩|しお}は、{濾過|ろか}でも{上澄|うわず}みを{移|うつ}すことでも{取|と}り{除|のぞ}けないので、{蒸留|じょうりゅう}します。'),
  tf('q5', 'detail', 'I kylaren blir ångan till vatten igen.', True,
     'Ångan går genom en kylare, ett glasrör med kallt vatten runt om, och blir till vatten igen i ett annat kärl.', '{蒸気|じょうき}は{冷却器|れいきゃくき}を{通|とお}って、また{水|みず}になります。')])
conv = ('Ni pratar om hur man skiljer ämnen åt, i laboratoriet och i vardagen.',
 ['Vilka metoder för att skilja ämnen använder du i köket?', 'Har du gjort kromatografi med en penna någon gång?',
  'Vad tror du att man destillerar i Japan, till exempel när man gör shochu?', 'Vilken av metoderna i texten tycker du är mest intressant?'])
fd(343, 'filtrering-och-destillation', 'Filtrering och destillation', '{濾過|ろか}と{蒸留|じょうりゅう}',
   'Lär dig förklara olika metoder för att separera ämnen i en blandning och välja en metod efter hur ämnena skiljer sig åt.',
   '{混合物|こんごうぶつ}の{物質|ぶっしつ}を{分|わ}けるいろいろな{方法|ほうほう}を{説明|せつめい}し、{物質|ぶっしつ}の{違|ちが}いに{合|あ}わせて{方法|ほうほう}を{選|えら}べるようになります。',
   'B2', reading, conv, tags=['kemi', 'laboratorium'])
