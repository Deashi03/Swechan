import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Till månen och längre bort', [
 'Det mesta vi vet om planeterna har vi lärt oss med hjälp av rymdsonder, farkoster utan människor som skickas ut i rymden. Vissa rymdsonder gör bara en förbiflygning. De flyger nära en planet, tar bilder och mäter, och fortsätter sedan vidare. Två amerikanska rymdsonder som skickades ut på 1970-talet flög förbi de stora yttre planeterna och är nu på väg ut ur solsystemet.',
 'En landare är en rymdsond som landar på ytan av en planet eller en måne. Det är mycket svårt, eftersom den måste bromsa och landa helt själv, långt från jorden. Flera länder har lyckats landa på månen och på Mars, och Japan landade en liten landare på månen 2024.',
 'Den mest kända resan är ändå den första månlandningen med människor 1969. Mellan 1969 och 1972 gick tolv astronauter på månen. Under de sista resorna körde de omkring i en liten månbil med batteri. På månen finns ingen vind och inget regn, så astronauternas fotavtryck i dammet finns troligen kvar än i dag.',
 'Den farligaste delen av resan var vägen hem. Vid återinträdet i jordens atmosfär åkte rymdkapseln så fort att luften runt den blev flera tusen grader varm. En tjock värmesköld på undersidan skyddade astronauterna. Till sist öppnades stora fallskärmar, och kapseln plaskade ner i Stilla havet, där ett fartyg väntade.',
 'I dag planerar flera länder nya bemannade resor till månen, och den här gången vill de stanna längre.'],
 [ch('q1', 'usage', 'Vad gör en rymdsond vid en förbiflygning?', ['Den flyger nära en planet och fortsätter sedan vidare', 'Den landar på planeten', 'Den tar astronauter till planeten', 'Den går runt jorden'],
     'De flyger nära en planet, tar bilder och mäter, och fortsätter sedan vidare.', '{惑星|わくせい}の{近|ちか}くを{飛|と}んで{写真|しゃしん}を{撮|と}り、{観測|かんそく}をして、そのまま{先|さき}へ{進|すす}みます。'),
  tf('q2', 'detail', 'Japan har landat en landare på månen.', True,
     'Flera länder har lyckats landa på månen och på Mars, och Japan landade en liten landare på månen 2024.', '{日本|にほん}は2024{年|ねん}に{小型|こがた}の{着陸機|ちゃくりくき}を{月|つき}に{着陸|ちゃくりく}させました。'),
  ch('q3', 'detail', 'Hur många astronauter gick på månen mellan 1969 och 1972?', ['Tolv', 'Två', 'Tjugo', 'Sex'],
     'Mellan 1969 och 1972 gick tolv astronauter på månen.', '1969{年|ねん}から1972{年|ねん}までに、12{人|にん}の{宇宙飛行士|うちゅうひこうし}が{月|つき}を{歩|ある}きました。'),
  tf('q4', 'inference', 'Astronauternas fotavtryck på månen har säkert blåst bort.', False,
     'På månen finns ingen vind och inget regn, så astronauternas fotavtryck i dammet finns troligen kvar än i dag.', '{月|つき}には{風|かぜ}も{雨|あめ}もないので、{足跡|あしあと}はおそらく{今|いま}も{残|のこ}っています。'),
  ch('q5', 'inference', 'Varför behövde rymdkapseln en värmesköld?', ['Luften runt den blev mycket varm vid återinträdet', 'Det var kallt på månen', 'Solen lyste för starkt', 'Havet var varmt'],
     'Vid återinträdet i jordens atmosfär åkte rymdkapseln så fort att luften runt den blev flera tusen grader varm.', '{大気圏|たいきけん}に{再突入|さいとつにゅう}するとき、カプセルはとても{速|はや}く、まわりの{空気|くうき}は{何千度|なんぜんど}にもなりました。')])
conv = ('Ni pratar om månlandningarna och om framtida resor i rymden.',
 ['Varför tror du att det dröjde så länge innan människor planerade att åka till månen igen?', 'Skulle du vilja åka till månen? Vad skulle du ta med dig?',
  'Är det bättre att skicka rymdsonder än människor? Varför?', 'Vilken planet eller måne skulle du helst vilja se på nära håll?'])
fd(535, 'rymdsonder-och-manlandningar', 'Rymdsonder och månlandningar', '{宇宙探査機|うちゅうたんさき}と{月面着陸|げつめんちゃくりく}',
   'Lär dig beskriva hur rymdsonder utforskar planeterna och berätta hur en resa till månen och tillbaka gick till.',
   '{宇宙探査機|うちゅうたんさき}がどのように{惑星|わくせい}を{調|しら}べるかを{説明|せつめい}し、{月|つき}への{往復|おうふく}の{旅|たび}がどのように{行|おこな}われたかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['rymdfart', 'månen'])
