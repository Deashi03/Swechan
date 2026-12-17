import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.öre.1', usageNote={
    'sv': 'Man kan inte längre betala med öre i kontanter, men priser skrivs fortfarande med öre, till exempel 14,90 kronor.',
    'ja': '{今|いま}はエーレを{現金|げんきん}で{払|はら}うことはできませんが、{値段|ねだん}は 14,90 kr のように、まだエーレまで{書|か}かれます。'})
# s.decimalkomma.1: utan punkt
fix('s.decimalkomma.1',
    explanation={'sv': 'Decimalkommat skiljer heltalsdelen från decimalerna, som i 24,90. I Sverige skriver man komma, men i Japan och i många andra länder skriver man 24.90. Man läser 2,5 som två komma fem.',
                 'ja': '{小数点|しょうすうてん}は、24,90のように{整数部分|せいすうぶぶん}と{小数部分|しょうすうぶぶん}を{分|わ}けます。スウェーデンではコンマを{使|つか}いますが、{日本|にほん}やほかの{多|おお}くの{国|くに}では24.90と{書|か}きます。2,5は「två komma fem」と{読|よ}みます。'},
    usageNote={'sv': 'I Sverige skriver man 2,5 och inte 2.5. Man läser det två komma fem.',
               'ja': 'スウェーデンでは2.5ではなく2,5と{書|か}きます。「två komma fem」と{読|よ}みます。'})
reading = ('Decimalform', [
 'Ett bråk kan också skrivas i decimalform. Då använder man ett decimalkomma. Bråket 1/2 blir 0,5, och 3/4 blir 0,75. Det är samma tal, men de är skrivna på ett annat sätt. Siffrorna efter kommat kallas decimaler. Talet 0,75 har alltså två decimaler.',
 'Den första decimalen visar tiondelar, den andra hundradelar och den tredje tusendelar. I talet 2,345 är 3 tiondelar, 4 hundradelar och 5 tusendelar. En hundradel skriver man 0,01, och en tusendel skriver man 0,001. Ju fler decimaler ett tal har, desto mer exakt är det.',
 'I Sverige skriver man komma, till exempel 24,90. I Japan och i många andra länder skriver man i stället 24.90. Man läser 2,5 som två komma fem.',
 'Priser står ofta i decimalform. En krona har hundra öre, så ett öre är en hundradel av en krona. Om det står 24,90 på prislappen, kostar varan 24 kronor och 90 öre. Det är knappt 25 kronor.',
 'Med decimaler är det lätt att jämföra priser. En sak som kostar 12,50 kronor kostar hälften så mycket som en sak för 25 kronor. Och 25,10 kronor är drygt 25 kronor, medan 24,90 kronor är knappt 25 kronor.'],
 [ch('q1', 'detail', 'Hur skriver man 3/4 i decimalform?', ['0,75', '0,34', '3,4', '0,25'],
     'Bråket 1/2 blir 0,5, och 3/4 blir 0,75.', '3/4は{小数|しょうすう}で0,75です。'),
  tf('q2', 'detail', 'I Japan skriver man 24.90 i stället för 24,90.', True,
     'I Japan och i många andra länder skriver man i stället 24.90.', '{日本|にほん}ではコンマではなく{点|てん}を{使|つか}って24.90と{書|か}きます。'),
  ch('q3', 'inference', 'Vad visar siffran 7 i talet 0,07?', ['Hundradelar', 'Tiondelar', 'Tusendelar', 'Ental'],
     'Den första decimalen visar tiondelar, den andra hundradelar och den tredje tusendelar.', '7は{小数点|しょうすうてん}から2つ{目|め}の{数字|すうじ}なので、100{分|ぶん}の1の{位|くらい}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Det kostar 49,50 kronor, alltså … 50 kronor.”', ['knappt', 'drygt', 'hälften så', 'öre'],
     'Det är knappt 25 kronor.', '49,50は50より{少|すこ}し{少|すく}ないので、「knappt（〜{弱|じゃく}）」です。'),
  tf('q5', 'inference', '25,10 kronor är lite mer än 25 kronor.', True,
     'Och 25,10 kronor är drygt 25 kronor, medan 24,90 kronor är knappt 25 kronor.', '25,10クローナは25クローナより{少|すこ}し{多|おお}い、つまり「drygt 25 kronor」です。')])
conv = ('Ni pratar om priser och tal med komma i vardagen, i Sverige och i Japan.',
 ['Skriver man tal med komma eller med punkt där du kommer ifrån?', 'Vad kostar något du köper ofta? Läs priset högt med kronor och öre.',
  'När behöver man många decimaler, till exempel i sport eller i naturvetenskap?', 'Är det lättare att räkna med bråk eller med tal i decimalform?'])
gk(90, 'decimalform', 'Decimalform', '{小数|しょうすう}の{形|かたち}',
   'Lär dig skriva och läsa tal med decimalkomma, förklara vad varje decimal betyder och jämföra priser i kronor och öre.',
   '{小数点|しょうすうてん}のある{数|かず}を{書|か}いたり{読|よ}んだりし、{小数点以下|しょうすうてんいか}のそれぞれの{数字|すうじ}の{意味|いみ}を{説明|せつめい}して、クローナとエーレで{値段|ねだん}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['matematik', 'decimaltal'])
