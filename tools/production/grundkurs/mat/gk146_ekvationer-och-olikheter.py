import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.i-båda-leden.1', explanation={
    'sv': 'Man löser en ekvation genom att göra samma sak i båda leden, alltså både till vänster och till höger om likhetstecknet. Om man tar bort 3 eller delar med 2 i båda leden, är vänsterledet och högerledet fortfarande lika mycket värda. Därför stämmer ekvationen hela tiden.',
    'ja': '{方程式|ほうていしき}は、{両辺|りょうへん}つまり{等号|とうごう}の{左右|さゆう}で{同|おな}じことをして{解|と}きます。{両辺|りょうへん}から3をひいたり、{両辺|りょうへん}を2で{割|わ}ったりしても、{左辺|さへん}と{右辺|うへん}は{等|ひと}しいままです。だから{方程式|ほうていしき}はずっと{成|な}り{立|た}ちます。'})
# s.lösning.2: utan pröva
fix('s.lösning.2', explanation={
    'sv': 'Lösningen till en ekvation är det tal som gör att ekvationen stämmer. Lösningen till x + 3 = 7 är x = 4, eftersom 4 + 3 = 7. Man kan kontrollera lösningen genom att sätta in den.',
    'ja': '{方程式|ほうていしき}の「lösning（{解|かい}）」は、{方程式|ほうていしき}を{正|ただ}しくする{数|かず}です。4 + 3 = 7なので、x + 3 = 7の{解|かい}はx = 4です。{解|かい}を{代入|だいにゅう}して{確|たし}かめることができます。'})
reading = ('Ekvationer och olikheter', [
 'I en ekvation finns det ett tal som man inte vet. Det kallas den obekanta, och man skriver den oftast som x. Att lösa ekvationen är att ta reda på vad den obekanta är. Målet är att isolera x, alltså få x att stå ensamt på ena sidan av likhetstecknet.',
 'Titta på ekvationen 3x + 4 = 19. Man gör samma sak i båda leden, så att de fortfarande är lika mycket värda. Först tar man bort 4 i båda leden: 3x = 15. Sedan delar man med 3 i båda leden: x = 5. Lösningen är alltså x = 5. Det stämmer, eftersom 3 · 5 + 4 = 19.',
 'Många säger i stället att man ska flytta över 4 till högerledet. Då försvinner 4 från vänsterledet och kommer tillbaka som −4 på den andra sidan: 3x = 19 − 4. Det är samma sak som att ta bort 4 i båda leden.',
 'En olikhet visar att två uttryck inte är lika stora. Man skriver den med ett olikhetstecken, < eller >. Den öppna sidan pekar alltid mot det större talet, som i 9 > 2. En olikhet har oftast många lösningar. Olikheten x > 3 gäller till exempel för 4, 10 och 3,5.',
 'Ibland får talen också vara lika. Då skriver man ≥, som läses större än eller lika med, eller ≤, som läses mindre än eller lika med. En film på bio kan vara för personer som är minst 15 år. Om a är ens ålder, gäller då a ≥ 15. På en gata där man får köra högst 50 kilometer i timmen gäller v ≤ 50, om v är farten.'],
 [ch('q1', 'detail', 'Vad kallas det tal i en ekvation som man inte vet?', ['Den obekanta', 'Lösningen', 'Högerledet', 'Olikheten'],
     'Det kallas den obekanta, och man skriver den oftast som x.', '{方程式|ほうていしき}の{中|なか}のわからない{数|かず}を「den obekanta（{未知数|みちすう}）」と{言|い}います。'),
  ch('q2', 'inference', 'Vad är lösningen till 2x + 1 = 11?', ['x = 5', 'x = 6', 'x = 10', 'x = 4'],
     'Man gör samma sak i båda leden, så att de fortfarande är lika mycket värda.', '{両辺|りょうへん}から1をひくと2x = 10、{両辺|りょうへん}を2で{割|わ}るとx = 5です。'),
  tf('q3', 'detail', 'En olikhet har alltid bara en lösning.', False,
     'En olikhet har oftast många lösningar.', '{不等式|ふとうしき}にはふつう、たくさんの{解|かい}があります。'),
  tf('q4', 'inference', 'En person som är 15 år får se filmen i texten.', True,
     'Om a är ens ålder, gäller då a ≥ 15.', '15は「15{以上|いじょう}」に{入|はい}るので、15{歳|さい}の{人|ひと}も{見|み}られます。'),
  ch('q5', 'usage', 'Vilket tecken passar? ”Man får köra högst 50 kilometer i timmen”, alltså v … 50.', ['≤', '≥', '<', '>'],
     'På en gata där man får köra högst 50 kilometer i timmen gäller v ≤ 50, om v är farten.', '「högst（{最高|さいこう}で）」は「50{以下|いか}」なので、≤を{使|つか}います。')])
conv = ('Ni pratar om regler med gränser i vardagen och hur man skriver dem i matematik.',
 ['Vilka regler i Japan säger att man måste vara minst ett visst antal år?', 'Var ser du skyltar med högst eller minst i vardagen?',
  'Tycker du att det är lättare att lösa en ekvation eller en olikhet? Varför?', 'Hur förklarar du för en vän vad det betyder att isolera x?'])
gk(146, 'ekvationer-och-olikheter', 'Ekvationer och olikheter', '{方程式|ほうていしき}と{不等式|ふとうしき}',
   'Lär dig lösa en ekvation genom att göra samma sak på båda sidor, och skriva och läsa olikheter för gränser som minst och högst.',
   '{両辺|りょうへん}に{同|おな}じ{操作|そうさ}をして{方程式|ほうていしき}を{解|と}く{方法|ほうほう}と、「{以上|いじょう}」や「{以下|いか}」のような{範囲|はんい}を{不等式|ふとうしき}で{書|か}いたり{読|よ}んだりする{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['matematik', 'algebra'])
