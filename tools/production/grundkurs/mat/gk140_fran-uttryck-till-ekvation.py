import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# andra betydelser: utan paraply, nackdelarna
fix('s.slå-ihop.2', defSv='Stänga eller vika ihop något, till exempel en bok eller en karta.',
    defJa='{本|ほん}や{地図|ちず}などを{閉|と}じたり、たたんだりする。')
fix('s.ta-ut-varandra.2', examples=[
    {'sv': 'Syran och basen tar ut varandra.', 'ja': '{酸|さん}と{塩基|えんき}が{打|う}ち{消|け}し{合|あ}います。'},
    {'sv': 'Det goda och det dåliga i beslutet tog ut varandra.', 'ja': 'その{決定|けってい}のよい{点|てん}と{悪|わる}い{点|てん}が{打|う}ち{消|け}し{合|あ}いました。'}])
reading = ('Från uttryck till ekvation', [
 'Innan man kan lösa en ekvation, måste man ofta göra uttrycken enklare. Det första steget är att slå ihop termer av samma slag. I 5x + 3 + 2x kan man slå ihop 5x och 2x, så att uttrycket blir 7x + 3. Det kan också hända att två termer tar ut varandra. I 4y + 6 − 4y blir 4y − 4y = 0, och kvar blir bara 6.',
 'Om det står ett tal framför en parentes, kan man multiplicera in det. Då räknar man talet gånger varje term inom parentesen: 2(x + 5) = 2x + 10. Om det står minus framför parentesen, måste alla termer byta tecken: −(x − 3) = −x + 3.',
 'Att bryta ut är motsatsen. Då letar man efter en gemensam faktor, alltså något som alla termer kan delas med. I 6x + 9 är 3 en gemensam faktor, eftersom 6x = 3 · 2x och 9 = 3 · 3. Därför är 6x + 9 = 3(2x + 3). Om man multiplicerar in 3 igen, kommer man tillbaka till 6x + 9.',
 'En ekvation har ett likhetstecken. Det som står till vänster kallas vänsterled, och det som står till höger kallas högerled. Vänsterledet och högerledet är alltid lika mycket värda. Titta på ekvationen 2(x + 5) = 26. Först ska man multiplicera in 2, så att man får 2x + 10 = 26. Sedan tar man bort 10 på båda sidor om likhetstecknet: 2x = 16. Till sist delar man båda sidor med 2: x = 8.',
 'Man kan alltid kontrollera svaret. Sätt in x = 8 i vänsterledet: 2(8 + 5) = 2 · 13 = 26. Det är samma tal som i högerledet, så ekvationen är rätt löst.'],
 [ch('q1', 'inference', 'Vad blir 3x + 4 + 5x när man slår ihop termerna?', ['8x + 4', '12x', '8x', '3x + 9'],
     'I 5x + 3 + 2x kan man slå ihop 5x och 2x, så att uttrycket blir 7x + 3.', '3xと5xをまとめると8xになり、4はそのまま{残|のこ}ります。'),
  tf('q2', 'detail', 'Om det står minus framför en parentes, byter bara den första termen tecken.', False,
     'Om det står minus framför parentesen, måste alla termer byta tecken: −(x − 3) = −x + 3.', 'かっこの{前|まえ}にマイナスがあると、{中|なか}のすべての{項|こう}の{符号|ふごう}が{変|か}わります。'),
  ch('q3', 'inference', 'Vilken gemensam faktor kan man bryta ut ur 5x + 15?', ['5', '15', 'x', '3'],
     'Då letar man efter en gemensam faktor, alltså något som alla termer kan delas med.', '5xも15も5で{割|わ}れるので、5をくくり{出|だ}せます：5(x + 3)。'),
  ch('q4', 'usage', 'Vilket ord passar? ”I ekvationen x + 2 = 9 är 9 …”', ['högerledet', 'vänsterledet', 'den gemensamma faktorn', 'parentesen'],
     'Det som står till vänster kallas vänsterled, och det som står till höger kallas högerled.', '9は{等号|とうごう}の{右|みぎ}にあるので{右辺|うへん}です。'),
  ch('q5', 'detail', 'Hur kontrollerar man svaret x = 8 i texten?', ['Man sätter in 8 i vänsterledet', 'Man bryter ut en faktor', 'Man byter tecken på alla termer', 'Man slår ihop vänsterledet och högerledet'],
     'Sätt in x = 8 i vänsterledet: 2(8 + 5) = 2 · 13 = 26.', '{左辺|さへん}にx = 8を{代入|だいにゅう}して、{右辺|うへん}と{同|おな}じ26になるかを{確|たし}かめます。')])
conv = ('Ni pratar om hur man löser uppgifter steg för steg.',
 ['Hur kontrollerar du att ett svar är rätt, i matematik eller i andra ämnen?', 'Vilket fel gör du oftast när du räknar med parenteser?',
  'Vilka saker i vardagen tar ut varandra, till exempel något gott och något dåligt?', 'Tycker du om att lösa ekvationer? Varför eller varför inte?'])
gk(140, 'fran-uttryck-till-ekvation', 'Från uttryck till ekvation', '{式|しき}から{方程式|ほうていしき}へ',
   'Lär dig göra uttryck enklare med parenteser och gemensamma faktorer, och använd det för att lösa och kontrollera en enkel ekvation.',
   'かっこや{共通因数|きょうつういんすう}を{使|つか}って{式|しき}を{簡単|かんたん}にし、それを{使|つか}って{簡単|かんたん}な{方程式|ほうていしき}を{解|と}き、{答|こた}えを{確|たし}かめられるようになります。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
