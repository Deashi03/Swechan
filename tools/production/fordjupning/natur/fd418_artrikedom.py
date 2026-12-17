import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Många eller få arter', [
 'När forskare vill veta hur mycket liv det finns på en plats, räknar de ofta arter. Hur många olika arter det finns kallas artrikedom. Man räknar alltså inte hur många djur eller plantor det finns, utan hur många olika sorter. En äng med femtio olika växter har större artrikedom än en åker med bara vete, även om åkern har fler plantor.',
 'Vissa miljöer är mycket artrika. En gammal slåtteräng kan vimla av blommor, humlor, bin och fjärilar en dag i juni. Där kan det växa över trettio arter på en enda kvadratmeter. En tät granskog eller en gräsmatta som klipps varje vecka är däremot artfattig.',
 'En viktig orsak till att arter försvinner är monokultur, alltså att man odlar bara en sorts växt på ett stort område. Det är enkelt och billigt, men få djur och växter kan leva där. Förr fanns det också fler blöta platser i landskapet. När bönderna grävde diken för att ta bort vattnet, blev marken torrare, och många fåglar förlorade sina platser. Tofsvipan, som häckar på fuktiga ängar och åkrar, har blivit ovanligare.',
 'När allt fler arter försvinner från ett landskap talar man om utarmning. Ett sätt att stoppa den är att bevara många olika naturtyper, som ängar, myrar, lövskogar och sjöar. Ju fler naturtyper ett landskap har, desto fler arter kan leva där.',
 'Biologisk mångfald handlar inte bara om antalet arter. Det finns också skillnader inom en art. Om en art består av få djur som är nära släkt med varandra, blir den genetiska variationen liten. Då kan en ny sjukdom eller ett varmare klimat göra att hela arten får problem.'],
 [ch('q1', 'detail', 'Vad räknar man när man mäter artrikedom?', ['Hur många olika arter det finns', 'Hur många djur det finns', 'Hur stora plantorna är', 'Hur många diken det finns'],
     'Man räknar alltså inte hur många djur eller plantor det finns, utan hur många olika sorter.', '{個体|こたい}の{数|かず}ではなく、{何種類|なんしゅるい}いるかを{数|かぞ}えます。'),
  tf('q2', 'detail', 'En gräsmatta som klipps varje vecka är artrik.', False,
     'En tät granskog eller en gräsmatta som klipps varje vecka är däremot artfattig.', '{毎週|まいしゅう}{刈|か}る{芝生|しばふ}は、{種|しゅ}の{少|すく}ない{場所|ばしょ}です。'),
  ch('q3', 'inference', 'Varför har tofsvipan blivit ovanligare?', ['Blöta ängar har blivit torrare', 'Den har inga fiender', 'Det finns för många ängar', 'Den flyttar inte längre'],
     'När bönderna grävde diken för att ta bort vattnet, blev marken torrare, och många fåglar förlorade sina platser.', '{溝|みぞ}を{掘|ほ}って{水|みず}を{抜|ぬ}いたので{土地|とち}が{乾|かわ}き、タゲリのような{鳥|とり}がすむ{場所|ばしょ}を{失|うしな}いました。'),
  ch('q4', 'usage', 'Vad kallas det när man odlar bara en sorts växt på ett stort område?', ['Monokultur', 'Artrikedom', 'Naturtyp', 'Utarmning'],
     'En viktig orsak till att arter försvinner är monokultur, alltså att man odlar bara en sorts växt på ett stort område.', '{広|ひろ}い{土地|とち}で{一種類|いっしゅるい}だけを{育|そだ}てることを「monokultur」と{言|い}います。'),
  tf('q5', 'inference', 'En art med liten genetisk variation kan lättare få problem.', True,
     'Då kan en ny sjukdom eller ett varmare klimat göra att hela arten får problem.', '{遺伝的|いでんてき}な{違|ちが}いが{小|ちい}さいと、{新|あたら}しい{病気|びょうき}や{気候|きこう}の{変化|へんか}で{種|しゅ}{全体|ぜんたい}が{困|こま}ることがあります。')])
conv = ('Ni pratar om natur och biologisk mångfald.',
 ['Vilken plats som du känner till är mest artrik, tror du?', 'Har du sett en äng som vimlar av insekter?',
  'Vad kan man själv göra för att fler arter ska trivas i en trädgård eller en park?', 'Finns det monokulturer där du kommer ifrån, till exempel stora risfält eller skogar?'])
fd(418, 'artrikedom', 'Artrikedom', '{種|しゅ}の{豊|ゆた}かさ',
   'Lär dig förklara varför vissa platser har många arter och andra få, och vad som gör att arter försvinner från ett landskap.',
   'ある{場所|ばしょ}には{多|おお}くの{種|しゅ}がいて、ほかの{場所|ばしょ}には{少|すく}ないのはなぜか、そして{種|しゅ}が{景観|けいかん}から{消|き}える{原因|げんいん}は{何|なに}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'mångfald'])
