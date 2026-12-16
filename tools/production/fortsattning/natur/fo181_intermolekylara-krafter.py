import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.lösningsmedel.1', examples=[
 {'sv': 'Han tog bort den gamla färgen med lösningsmedel.', 'ja': '{彼|かれ}は{古|ふる}いペンキを{溶剤|ようざい}で{落|お}としました。'},
 {'sv': 'Den nya färgen innehåller nästan inga lösningsmedel.', 'ja': '{新|あたら}しいペンキには、{溶剤|ようざい}がほとんど{含|ふく}まれていません。'}],
 explanation={'sv': 'Ett lösningsmedel är en vätska som löser upp andra ämnen. Man använder det till exempel för att ta bort färg eller lim. Många lösningsmedel brinner lätt och är farliga att andas in, och man får inte hälla ut dem i diskhon.',
  'ja': '「lösningsmedel」は、ほかの{物質|ぶっしつ}を{溶|と}かす{液体|えきたい}です。ペンキや{接着剤|せっちゃくざい}を{落|お}とすのに{使|つか}います。{多|おお}くの{溶剤|ようざい}は{燃|も}えやすく、{吸|す}い{込|こ}むと{危険|きけん}で、{流|なが}しに{捨|す}ててはいけません。'})
reading = ('Krafter mellan molekyler', [
 'Inuti en molekyl hålls atomerna ihop av starka bindningar. Men det finns också krafter mellan molekylerna. De kallas intermolekylära krafter, och de är mycket svagare. Ändå bestämmer de ett ämnes aggregationstillstånd vid en viss temperatur: om det är fast, flytande eller gas.',
 'En sorts kraft finns mellan alla molekyler, också opolära. Den kallas van der Waals-kraft. Den finns eftersom elektronerna hela tiden rör sig, så att en molekyl för ett ögonblick blir lite laddad. Ju större molekylerna är, desto starkare blir kraften. Därför är bensin, med ganska små molekyler, en vätska, medan smör, med mycket större molekyler, är fast i kylskåpet.',
 'Mellan polära molekyler är krafterna starkare, eftersom de positiva och negativa sidorna drar i varandra. Därför vill vattenmolekylerna hellre vara tillsammans med varandra än med opolära molekyler. Olja och vatten blandar sig alltså inte.',
 'Det förklarar också hur man tvättar bort fett. En fettfläck på en tröja går inte bort med bara vatten. Man kan använda ett lösningsmedel, men det är ofta farligt att andas in. Det är enklare med tvål. Tvålens molekyler har en polär och en opolär ände, så de kan hålla i både fett och vatten.',
 'Ämnen som är opolära kallas ofta fettlösliga, eftersom de löser sig i fett men inte i vatten. Vitamin D är ett exempel. Ett material med en yta av opolära ämnen blir vattenavstötande: vattnet bildar droppar och rinner av, som på en fågels fjädrar.'],
 [ch('q1', 'detail', 'Vad bestämmer de intermolekylära krafterna, enligt texten?', ['Ett ämnes aggregationstillstånd', 'Hur många atomer en molekyl har', 'Ett ämnes färg', 'Hur tung en atom är'],
     'Ändå bestämmer de ett ämnes aggregationstillstånd vid en viss temperatur: om det är fast, flytande eller gas.', '{分子間力|ぶんしかんりょく}は、ある{温度|おんど}で{物質|ぶっしつ}が{固体|こたい}、{液体|えきたい}、{気体|きたい}のどれになるかを{決|き}めます。'),
  tf('q2', 'usage', 'Van der Waals-krafter finns bara mellan polära molekyler.', False,
     'En sorts kraft finns mellan alla molekyler, också opolära.', 'ファンデルワールス{力|りょく}は、{無極性|むきょくせい}の{分子|ぶんし}も{含|ふく}めて、すべての{分子|ぶんし}の{間|あいだ}にはたらきます。'),
  ch('q3', 'detail', 'Varför kan tvål ta bort fett?', ['Molekylerna har en polär och en opolär ände', 'Tvål är en gas', 'Tvål är fettlöslig', 'Tvål är vattenavstötande'],
     'Tvålens molekyler har en polär och en opolär ände, så de kan hålla i både fett och vatten.', '{石|せっ}けんの{分子|ぶんし}には{極性|きょくせい}のある{端|はし}とない{端|はし}があるので、{油|あぶら}と{水|みず}の{両方|りょうほう}をつかめます。'),
  tf('q4', 'inference', 'En stor molekyl har oftast starkare van der Waals-krafter än en liten molekyl.', True,
     'Ju större molekylerna är, desto starkare blir kraften.', '{分子|ぶんし}が{大|おお}きいほど、ファンデルワールス{力|りょく}は{強|つよ}くなります。'),
  ch('q5', 'usage', 'Vad betyder det att en jacka är vattenavstötande?', ['Vattnet bildar droppar och rinner av', 'Jackan löser sig i vatten', 'Jackan suger upp vatten', 'Jackan är gjord av tvål'],
     'Ett material med en yta av opolära ämnen blir vattenavstötande: vattnet bildar droppar och rinner av, som på en fågels fjädrar.', '{水|みず}をはじく{素材|そざい}では、{水|みず}が{水滴|すいてき}になって{流|なが}れ{落|お}ちます。')])
conv = ('Ni pratar om fett, vatten och tvätt i vardagen.',
 ['Hur brukar du få bort en fettfläck?', 'Har du kläder eller skor som är vattenavstötande?',
  'Vilka vitaminer vet du är fettlösliga?', 'Vilka ämnen i hemmet kan byta aggregationstillstånd när det blir varmt eller kallt?'])
fo(181, 'intermolekylara-krafter', 'Intermolekylära krafter', '{分子間力|ぶんしかんりょく}',
   'Lär dig förklara vilka krafter som verkar mellan molekyler och hur de påverkar om ett ämne löser sig i vatten eller i fett.',
   '{分子|ぶんし}の{間|あいだ}にはたらく{力|ちから}について{説明|せつめい}し、それが{物質|ぶっしつ}が{水|みず}に{溶|と}けるか{油|あぶら}に{溶|と}けるかにどう{影響|えいきょう}するかがわかるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'molekyler'])
