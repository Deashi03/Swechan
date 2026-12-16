import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Hur bra är modellen egentligen?', [
 'I dag bygger mycket av AI på djupinlärning, alltså neurala nätverk med många lager. En språkmodell som skriver text är ett exempel, och den är generativ: den skapar nytt innehåll i stället för att bara sortera det som redan finns. Men hur vet man att en modell är bra nog att använda?',
 'Ett vanligt mått är träffsäkerhet, alltså hur stor andel av svaren som är rätt. Det låter enkelt, men det kan lura. Tänk dig en bank som har en modell som ska hitta bedrägerier med bankkort. Nästan alla betalningar är korrekta. En modell som alltid svarar ”inget bedrägeri” har då en träffsäkerhet på över 99 procent, men den hittar inga bedrägerier alls.',
 'Därför tittar man också på felen. Ibland stoppar modellen en betalning som var helt korrekt. Ett sådant falsklarm är jobbigt för kunden, eftersom kortet slutar fungera. I statistiken kallas det ett falskt positivt svar.',
 'När modellen ska räkna ut ett tal, till exempel ett pris, talar man i stället om noggrannhet: hur nära svaret ligger det rätta värdet.',
 'Till sist vill banken veta varför modellen stoppade en betalning. Ett stort neuralt nätverk är ofta en svart låda: man ser vad som går in och vad som kommer ut, men inte vad som händer däremellan. Därför försöker man göra modellerna förklarbara, så att kunden kan få veta varför beslutet blev som det blev.'],
 [ch('q1', 'detail', 'Vad är träffsäkerhet?', ['Hur stor andel av svaren som är rätt', 'Hur snabb modellen är', 'Hur många lager modellen har', 'Hur mycket text modellen kan skriva'],
     'Ett vanligt mått är träffsäkerhet, alltså hur stor andel av svaren som är rätt.', '{正解率|せいかいりつ}とは、{答|こた}えのうち{正|ただ}しいものの{割合|わりあい}です。'),
  tf('q2', 'detail', 'En generativ modell skapar nytt innehåll.', True,
     'En språkmodell som skriver text är ett exempel, och den är generativ: den skapar nytt innehåll i stället för att bara sortera det som redan finns.', '{生成|せいせい}{型|がた}のモデルは{新|あたら}しい{内容|ないよう}を{作|つく}り{出|だ}します。'),
  ch('q3', 'usage', 'Vad kallas det när modellen stoppar en betalning som var korrekt?', ['Ett falsklarm', 'En svart låda', 'Djupinlärning', 'Noggrannhet'],
     'Ett sådant falsklarm är jobbigt för kunden, eftersom kortet slutar fungera.', '{正|ただ}しい{支払|しはら}いを{止|と}めてしまうのは{誤報|ごほう}です。'),
  tf('q4', 'inference', 'En modell med hög träffsäkerhet är alltid bra.', False,
     'En modell som alltid svarar ”inget bedrägeri” har då en träffsäkerhet på över 99 procent, men den hittar inga bedrägerier alls.', '{正解率|せいかいりつ}が{高|たか}くても、{詐欺|さぎ}を{一|ひと}つも{見|み}つけられないモデルもあります。'),
  ch('q5', 'inference', 'Varför vill banken att modellen ska vara förklarbar?', ['Kunden ska kunna få veta varför beslutet blev som det blev', 'Modellen ska bli snabbare', 'Modellen ska skriva texter', 'Banken vill ha fler falsklarm'],
     'Därför försöker man göra modellerna förklarbara, så att kunden kan få veta varför beslutet blev som det blev.', 'なぜその{決定|けってい}になったのかを{客|きゃく}が{知|し}ることができるようにするためです。')])
conv = ('Ni pratar om hur man kan lita på AI.',
 ['Har ditt kort någon gång stoppats fast du själv betalade? Vad hände?', 'Skulle du lita på ett beslut från en svart låda? Varför eller varför inte?',
  'Vad använder du generativ AI till, om du använder den?', 'Vad är viktigast för dig: att en modell har rätt eller att den kan förklara sina svar?'])
fo(255, 'modellutvardering', 'Modellutvärdering', 'モデルの{評価|ひょうか}',
   'Lär dig förklara hur man mäter hur bra en AI-modell är, varför ett enda mått kan lura och varför det är viktigt att kunna förklara modellens beslut.',
   'AIモデルのよさをどう{測|はか}るか、なぜ{一|ひと}つの{指標|しひょう}だけでは{誤解|ごかい}することがあるのか、そしてなぜモデルの{判断|はんだん}を{説明|せつめい}できることが{大切|たいせつ}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'ai'])
